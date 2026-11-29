"""Shared script/trigger recording and standalone trigger round-trip checks."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.compiler.operations import OperationRecorder
from src.compiler.scripts_py import PythonToIR0Compiler
from src.compiler.module import export_module
from src.compiler.triggers import compile_trigger, compile_trigger_table
from src.decompiler.module import ModuleDecompiler
from src.decompiler.symbols import ModuleLookup
from src.decompiler.triggers import TriggersDecompiler
from src.ir0 import TextResourcesDocument
from src.transpiler import ScriptTranspiler
from interlay.context import CompilerContext, get_current_context, set_current_context
from interlay.logic import n, try_begin
from interlay.ops import assign, eq, display_message
from interlay.script import OperationBlock, Script
from interlay.triggers import SimpleTrigger, Trigger, ti_on_agent_spawn
from interlay.vars import l


REPO = Path(__file__).resolve().parents[1]
OPCODES = REPO / 'src/data/opcodes.json'


class TriggerPipelineTests(unittest.TestCase):
    def test_repeated_attachments_remain_ordered_and_invalid_shapes_fail(self):
        class trigger_reusable(SimpleTrigger):
            check = 2.0

            def run(self):
                assign(l.local_0, 7)

        recorder = OperationRecorder(OPCODES)
        document = compile_trigger_table(
            [trigger_reusable, trigger_reusable], 'simple_triggers', recorder, TextResourcesDocument(),
        )
        self.assertEqual(len(document.records), 2)
        self.assertEqual(document.records[0], document.records[1])
        for fields in ({'check': True}, {'check': float('inf')},
                       {'check': 1.0, 'delay': 0.0}, {'check': 1.0, 'conditions': lambda self: None}):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                compile_trigger(type('trigger_bad', (SimpleTrigger,), fields), recorder, TextResourcesDocument())
        with self.assertRaisesRegex(ValueError, 'requires the full'):
            compile_trigger_table([trigger_reusable], 'triggers', recorder, TextResourcesDocument())

    def test_scripts_and_triggers_share_the_same_source_base_and_recorder(self):
        self.assertTrue(issubclass(Script, OperationBlock))
        self.assertTrue(issubclass(Trigger, OperationBlock))
        self.assertFalse(issubclass(Trigger, Script))

        def run(self):
            for value in range(3):
                with try_begin():
                    n.eq(l.local_0, value)
                    assign(l.local_0, value)

        script = type('script_shared', (Script,), {'run': run})
        trigger = type('trigger_shared', (SimpleTrigger,), {'check': 1.0, 'run': run})
        recorder = OperationRecorder(OPCODES)
        script_ops = recorder.record(script().run, 'script_shared')
        trigger_ops = compile_trigger(trigger, recorder, TextResourcesDocument()).operations
        self.assertEqual([op.to_dict() for op in script_ops], [op.to_dict() for op in trigger_ops])

    def test_conditions_and_body_are_independent_blocks_not_python_predicates(self):
        class trigger_example(Trigger):
            check = ti_on_agent_spawn
            delay = 0.5
            rearm = 5.0

            def conditions(self):
                assign(l.condition_value, 1)
                n.eq(l.condition_value, 0)
                return False

            def run(self):
                assign(l.consequence_value, 2)
                display_message('Body is still compiled')

        texts = TextResourcesDocument()
        definition = compile_trigger(trigger_example, OperationRecorder(OPCODES), texts)
        self.assertEqual(len(definition.conditions), 2)
        self.assertEqual(len(definition.consequences), 2)
        self.assertEqual(definition.conditions[0].params[0].index, 0)
        self.assertEqual(definition.consequences[0].params[0].index, 0)
        self.assertEqual(definition.conditions[1].flags, ['neg'])
        self.assertEqual(definition.consequences[0].flags, [])
        self.assertEqual(len(texts.entries), 1)
        self.assertIsNone(get_current_context())

    def test_recorder_restores_parent_context_and_locals_after_failure(self):
        previous = CompilerContext('parent')
        old = l._next_index
        set_current_context(previous)

        def broken():
            assign(l.temporary, 1)
            raise RuntimeError('broken')

        try:
            with self.assertRaisesRegex(ValueError, 'owner.conditions.*broken'):
                OperationRecorder(OPCODES).record(broken, 'owner.conditions')
            self.assertIs(get_current_context(), previous)
            self.assertEqual(l._next_index, old)
            self.assertEqual(previous.operations, [])
        finally:
            set_current_context(None)

    def test_nonempty_tables_roundtrip_with_repeated_events_and_script_references(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / 'input'
            source.mkdir()
            regular = 3 << 56
            script = 13 << 56
            originals = {
                'strings.txt': 'stringsfile version 1\n1\nstr_message Message\n',
                'quick_strings.txt': '0\n',
                'scripts.txt': 'scriptsfile version 1\n1\nhelper -1\n0\n',
                'simple_triggers.txt': f'simple_triggers_file version 1\n2\n1.000000 1 1106 1 {regular}\n-999.000000 1 1 1 {script}\n',
                'triggers.txt': f'triggersfile version 1\n3\n-25.000000 0.000000 0.000000 0 1 1 1 {script}\n'
                                f'-25.000000 0.500000 100000000.000000 1 1106 1 {regular} 0\n'
                                '0.100000 0.000000 0.000000 0 0\n',
            }
            for filename, content in originals.items():
                (source / filename).write_text(content)
            ir = root / 'ir0'
            with contextlib.redirect_stdout(io.StringIO()):
                result = ModuleDecompiler(str(source)).decompile(str(ir))
                ScriptTranspiler(str(root / 'src')).transpile_file(str(ir / 'scripts.json'))
                compiler = PythonToIR0Compiler(str(OPCODES))
                compiler.compile_dir(str(root / 'src/scripts'), str(ir / 'scripts.json'))
                export_module(str(ir), str(root / 'output'))
            self.assertEqual(result.trigger_counts, {'simple_triggers': 2, 'triggers': 3})
            generated = (root / 'src/triggers/triggers.py').read_text()
            self.assertIn('class trigger_0000(Trigger)', generated)
            self.assertIn('def conditions(self):', generated)
            self.assertIn('from scripts.helper import script_helper', generated)
            self.assertIn('check = ti_on_agent_spawn', generated)
            data = json.loads((ir / 'scripts.json').read_text())
            self.assertEqual([script['id'] for script in data['scripts']], ['helper'])
            for filename, content in originals.items():
                self.assertEqual((root / 'output' / filename).read_text().split(), content.split())

    def test_bad_trigger_input_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'strings.txt').write_text('stringsfile version 1\n0\n')
            (root / 'quick_strings.txt').write_text('0\n')
            parser = TriggersDecompiler(ModuleLookup(str(root)))
            for content in (
                'bad version 1\n0\n',
                'simple_triggers_file version 1\n-1\n',
                'simple_triggers_file version 1\n1\n1.0 1 2133 2 0\n',
                'simple_triggers_file version 1\n0\n123\n',
                'simple_triggers_file version 1\n1\nnan 0\n',
            ):
                with self.subTest(content=content), self.assertRaises(ValueError):
                    parser.parse(content, 'simple_triggers', [])

    def test_bad_trigger_source_preserves_all_canonical_documents(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            scripts = root / 'src/scripts'
            triggers = root / 'src/triggers'
            scripts.mkdir(parents=True)
            triggers.mkdir()
            (scripts / '__init__.py').write_text('')
            (triggers / '__init__.py').write_text(
                'from interlay.triggers import Trigger\n'
                'class trigger_broken(Trigger):\n'
                '    check = 1.0\n'
                '    def run(self):\n'
                '        raise RuntimeError("broken body")\n'
                'triggers = [trigger_broken]\n'
                'simple_triggers = []\n'
            )
            ir = root / 'ir0'
            ir.mkdir()
            originals = {
                'scripts.json': '{"version": 1, "scripts": []}',
                'texts.json': '{"entries": []}',
                'simple_triggers.json': '{"kind": "simple_triggers", "source_file": "simple_triggers.txt", "version": 1, "header": "simple_triggers_file version 1", "records": []}',
                'triggers.json': '{"kind": "triggers", "source_file": "triggers.txt", "version": 1, "header": "triggersfile version 1", "records": []}',
            }
            for name, content in originals.items():
                (ir / name).write_text(content)
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaisesRegex(ValueError, 'broken body'):
                PythonToIR0Compiler(str(OPCODES)).compile_dir(str(scripts), str(ir / 'scripts.json'))
            for name, content in originals.items():
                self.assertEqual((ir / name).read_text(), content)


if __name__ == '__main__':
    unittest.main()
