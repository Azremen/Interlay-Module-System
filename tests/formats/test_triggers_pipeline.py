"""Shared script/trigger recording and standalone trigger round-trip checks."""

import contextlib
import ast
import io
import json
from pathlib import Path
import tempfile
import unittest
from typing import TYPE_CHECKING

from src.compiler.operations import OperationRecorder
from src.compiler.source import ProjectCompiler
from src.compiler.module import export_module
from src.compiler.trigger_blocks import compile_trigger, compile_trigger_table
from src.compiler.triggers import TriggersCompiler
from src.compiler.simple_triggers import SimpleTriggersCompiler
from src.compiler.operations import OperationEncoder
from src.compiler.owners import compile_owner_triggers
from src.decompiler.module import ModuleDecompiler
from src.decompiler.symbols import ModuleLookup
from src.decompiler.simple_triggers import SimpleTriggersDecompiler
from src.ir0 import TextResourcesDocument, ModuleDocument, TriggerDefinition
from src.transpiler.module import transpile_module
# The recorder uses the top-level runtime; keep its shared context at runtime.
if TYPE_CHECKING:
    from src.interlay.context import CompilerContext, get_current_context, set_current_context
    from src.interlay.logic import n, try_begin
    from src.interlay.ops import assign, eq, display_message
    from src.interlay.script import OperationBlock, Script
    from src.interlay.triggers import SimpleTrigger, Trigger, ti_on_agent_spawn
    from src.interlay.vars import l
else:
    from interlay.context import CompilerContext, get_current_context, set_current_context
    from interlay.logic import n, try_begin
    from interlay.ops import assign, eq, display_message
    from interlay.script import OperationBlock, Script
    from interlay.triggers import SimpleTrigger, Trigger, ti_on_agent_spawn
    from interlay.vars import l


REPO = Path(__file__).resolve().parents[2]
OPCODES = REPO / 'src/data/opcodes.json'


class TriggerPipelineTests(unittest.TestCase):
    def test_wse2_trigger_names_and_constants_roundtrip(self):
        from src.interlay.header_common import fp127, sort_m_str_ci_desc
        from src.interlay.header_flora_kinds import fkf_variant
        from src.interlay.header_items import itp_covers_hands
        from src.interlay.header_presentations import tf_scrollable_horizontal
        from src.interlay.scene_props import sokf_weapon_knock_back_collision
        from src.interlay.triggers import (
            TRIGGER_NAMES, acd_module_report, aco_mode, ti_on_cheat_detected,
            ti_on_scene_prop_stepped_on, ti_on_scene_prop_intersect_with_agent,
        )
        self.assertEqual((fp127, sort_m_str_ci_desc), (127, 3))
        self.assertEqual(fkf_variant(127), 127 << 48)
        self.assertEqual((itp_covers_hands, tf_scrollable_horizontal, sokf_weapon_knock_back_collision),
                         (0x1000000000000000, 0x40000, 0x10000000))
        self.assertEqual((acd_module_report, aco_mode), (100, 0))
        self.assertEqual(ti_on_scene_prop_stepped_on, ti_on_scene_prop_intersect_with_agent)
        self.assertEqual(TRIGGER_NAMES[ti_on_cheat_detected], 'ti_on_cheat_detected')
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            originals = {
                'scripts.txt': 'scriptsfile version 1\n0\n',
                'strings.txt': 'stringsfile version 1\n0\n',
                'quick_strings.txt': '0\n',
                'simple_triggers.txt': 'simple_triggers_file version 1\n1\n-114.000000 0\n',
            }
            for name, value in originals.items():
                (module / name).write_text(value)
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(module)).decompile(str(root / 'imported'))
                transpile_module(root / 'imported', root / 'src')
                ProjectCompiler().compile_directory(root / 'src', root / 'fresh')
                export_module(str(root / 'fresh'), str(root / 'output'))
            generated = ''.join(path.read_text() for path in (root / 'src/triggers').glob('*.py'))
            self.assertIn('ti_on_cheat_detected', generated)
            for name, value in originals.items():
                self.assertEqual((root / 'output' / name).read_text().split(), value.split(), name)

    def test_outside_callbacks_are_supported_without_changing_class_defaults(self):
        def server_check():
            eq(1, 1)

        def notice():
            for value in range(2):
                assign(l.local_0, value)

        class trigger_class_defaults(Trigger):
            check = 3.0
            rearm = 30.0

            def run(self):
                assign(l.local_0, 99)

        recorder = OperationRecorder(OPCODES)
        configured = trigger_class_defaults(conditions=server_check, run=notice)
        result = compile_trigger(configured, recorder, TextResourcesDocument())
        self.assertEqual((result.check, result.rearm), (3.0, 30.0))
        self.assertEqual(len(result.conditions), 1)
        self.assertEqual(len(result.consequences), 2)
        original = compile_trigger(trigger_class_defaults, recorder, TextResourcesDocument())
        self.assertEqual(len(original.conditions), 0)
        self.assertEqual(original.consequences[0].params[1].index, 99)
        direct = compile_trigger(Trigger(check=1.0, conditions=server_check, run=notice), recorder, TextResourcesDocument())
        self.assertEqual(len(direct.consequences), 2)
        simple = compile_trigger(SimpleTrigger(check=2.0, run=notice), recorder, TextResourcesDocument())
        self.assertEqual(len(simple.operations), 2)
        with self.assertRaisesRegex(ValueError, 'run callback'):
            SimpleTrigger(check=1.0, run=None)
        with self.assertRaisesRegex(ValueError, 'conditions callback'):
            Trigger(check=1.0, conditions=False)

    def test_repeated_attachments_remain_ordered_and_invalid_shapes_fail(self):
        class trigger_reusable(SimpleTrigger):
            check = 2.0

            def run(self):
                assign(l.local_0, 7)

        recorder = OperationRecorder(OPCODES)
        records = compile_owner_triggers(
            [trigger_reusable, trigger_reusable], 'simple', recorder, TextResourcesDocument(), 'owner',
        )
        self.assertEqual(len(records), 2)
        self.assertEqual(records[0], records[1])
        for fields in ({'check': True}, {'check': float('inf')},
                       {'check': 1.0, 'delay': 0.0}, {'check': 1.0, 'conditions': lambda self: None}):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                compile_trigger(type('trigger_bad', (SimpleTrigger,), fields), recorder, TextResourcesDocument())
        with self.assertRaisesRegex(ValueError, 'requires the full'):
            compile_trigger_table({'trigger_reusable': trigger_reusable}, 'triggers', recorder, TextResourcesDocument())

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
                transpile_module(Path(str(ir / 'scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(ir / 'scripts.json')).name)
                compiler = ProjectCompiler(str(OPCODES))
                compiler.compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(ir / 'scripts.json')).parent, scripts_filename=Path(str(ir / 'scripts.json')).name)
                export_module(str(ir), str(root / 'output'))
            self.assertEqual(result.trigger_counts, {'simple_triggers': 2, 'triggers': 3})
            generated = '\n'.join(p.read_text() for p in sorted((root / 'src/triggers').glob('triggers_*.py')))
            self.assertIn('class trigger_0000(Trigger)', generated)
            self.assertIn('def conditions(self):', generated)
            self.assertIn('from scripts.helper import script_helper', generated)
            self.assertIn('check = ti_on_agent_spawn', generated)
            self.assertIn('id = 0', generated)
            self.assertEqual((root / 'src/triggers/__init__.py').read_text(), '')
            self.assertFalse((root / 'src/triggers/triggers.py').exists())
            self.assertFalse((root / 'src/triggers/simple_triggers.py').exists())
            data = json.loads((ir / 'scripts.json').read_text())
            self.assertEqual([script['id'] for script in data['scripts']], ['helper'])
            for filename, content in originals.items():
                self.assertEqual((root / 'output' / filename).read_text().split(), content.split())

    def test_bad_trigger_input_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'strings.txt').write_text('stringsfile version 1\n0\n')
            (root / 'quick_strings.txt').write_text('0\n')
            parser = SimpleTriggersDecompiler(ModuleLookup(str(root)))
            for content in (
                'bad version 1\n0\n',
                'simple_triggers_file version 1\n-1\n',
                'simple_triggers_file version 1\n1\n1.0 1 2133 2 0\n',
                'simple_triggers_file version 1\n0\n123\n',
                'simple_triggers_file version 1\n1\nnan 0\n',
            ):
                with self.subTest(content=content), self.assertRaises(ValueError):
                    parser.parse(content, [])

    def test_discovery_separates_shapes_and_ignores_imported_aliases_and_owner_handlers(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for package in ('scripts', 'triggers', 'mission_templates'):
                (root / 'src' / package).mkdir(parents=True)
            (root / 'src/triggers/full.py').write_text(
                'from abc import ABC, abstractmethod\nfrom interlay.triggers import Trigger\n'
                'from interlay.ops import eq, display_message\n'
                'def outside_check():\n    eq(1, 1)\n'
                'def body():\n    display_message("Outside callback")\n'
                'class helper(Trigger, ABC):\n    @abstractmethod\n    def run(self):\n        pass\n'
                'class zeta(Trigger):\n    id = 0\n    check = 8\n'
                'class alpha(Trigger):\n    check = 2\n'
                '    conditions = staticmethod(outside_check)\n    run = staticmethod(body)\n'
            )
            (root / 'src/triggers/simple.py').write_text(
                'from interlay.triggers import SimpleTrigger\n'
                'class zeta(SimpleTrigger):\n    id = 1\n    check = 9\n'
                'class beta(SimpleTrigger):\n    check = 3\n'
            )
            (root / 'src/triggers/aliases.py').write_text(
                'from .full import alpha as imported_alpha\nfrom .simple import beta as imported_beta\n'
            )
            (root / 'src/mission_templates/owner.py').write_text(
                'from interlay.mission_templates import MissionTemplate\nfrom interlay.triggers import Trigger\n'
                'class embedded(Trigger):\n    check = 5\n'
                'class mission(MissionTemplate):\n    triggers = [embedded]\n'
            )
            ir = root / 'ir0'
            with contextlib.redirect_stdout(io.StringIO()):
                ProjectCompiler(OPCODES).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(ir / 'scripts.json')).parent, scripts_filename=Path(str(ir / 'scripts.json')).name)
            simple = json.loads((ir / 'simple_triggers.json').read_text())['records']
            full = json.loads((ir / 'triggers.json').read_text())['records']
            self.assertEqual([(r['id'], r['name']) for r in simple], [(0, 'beta'), (1, 'zeta')])
            self.assertEqual([(r['id'], r['name']) for r in full], [(0, 'zeta'), (1, 'alpha')])
            self.assertEqual(len(full[1]['conditions']), 1)
            self.assertEqual(len(full[1]['consequences']), 1)
            missions = json.loads((ir / 'mission_templates.json').read_text())['records']
            self.assertEqual(len(missions[0]['triggers']), 1)
            self.assertNotIn('id', missions[0]['triggers'][0])

    def test_alphabetical_grouping_preserves_nonalpha_ids_independent_table_order_and_duplicates(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            ir = root / 'ir0'
            ir.mkdir()
            (ir / 'scripts.json').write_text('{"version":1,"scripts":[]}')
            records = [TriggerDefinition(check=i + 0.25, shape='full', name=f'b_{299-i:03d}', id=i).to_dict()
                       for i in range(300)]
            full = ModuleDocument('triggers', 'triggers.txt', 1, 'triggersfile version 1', list(reversed(records)))
            # Legacy diagnostic names may repeat; legacy rows have no IDs.
            simple = ModuleDocument('simple_triggers', 'simple_triggers.txt', 1, 'simple_triggers_file version 1', [
                TriggerDefinition(check=7, name='duplicate').to_dict(),
                TriggerDefinition(check=7, name='duplicate').to_dict(),
            ])
            (ir / 'triggers.json').write_text(full.to_json())
            (ir / 'simple_triggers.json').write_text(simple.to_json())
            encoder = TriggersCompiler(OperationEncoder())
            expected = {'triggers.txt': encoder.compile(full), 'simple_triggers.txt': SimpleTriggersCompiler(OperationEncoder()).compile(simple)}
            with contextlib.redirect_stdout(io.StringIO()):
                transpile_module(Path(str(ir / 'scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(ir / 'scripts.json')).name)
            files = sorted((root / 'src/triggers').glob('triggers_*.py'))
            self.assertEqual([p.name for p in files], ['triggers_b_01.py', 'triggers_b_02.py'])
            for file in files:
                nodes = ast.parse(file.read_text()).body
                classes = [node.name for node in nodes if isinstance(node, ast.ClassDef)]
                self.assertEqual(len(classes), 150)
                self.assertEqual(classes, sorted(classes))
                self.assertFalse(any(isinstance(node, ast.Assign) for node in nodes))
            with contextlib.redirect_stdout(io.StringIO()):
                ProjectCompiler(OPCODES).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(ir / 'scripts.json')).parent, scripts_filename=Path(str(ir / 'scripts.json')).name)
                export_module(str(ir), str(root / 'output'))
            for filename, content in expected.items():
                self.assertEqual((root / 'output' / filename).read_text().split(), content.split())
            self.assertEqual(len(json.loads((ir / 'simple_triggers.json').read_text())['records']), 2)

    def test_duplicate_slots_names_and_legacy_attachment_lists_fail_before_publication(self):
        variants = [
            ('class alpha(SimpleTrigger):\n    id = 0\n    check = 1\n'
             'class beta(SimpleTrigger):\n    id = 0\n    check = 2\n'),
            ('class alpha(SimpleTrigger):\n    name = "same"\n    check = 1\n'
             'class beta(SimpleTrigger):\n    name = "same"\n    check = 2\n'),
            'simple_triggers = []\n',
        ]
        for source in variants:
            with self.subTest(source=source), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                (root / 'src/scripts').mkdir(parents=True)
                (root / 'src/triggers').mkdir()
                (root / 'src/triggers/__init__.py').write_text('from interlay.triggers import SimpleTrigger\n' + source)
                ir = root / 'ir0'
                ir.mkdir()
                previous = {'scripts.json': '{"version":1,"scripts":[]}', 'texts.json': '{"entries":[]}'}
                for filename, content in previous.items():
                    (ir / filename).write_text(content)
                with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                    ProjectCompiler(OPCODES).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(ir / 'scripts.json')).parent, scripts_filename=Path(str(ir / 'scripts.json')).name)
                for filename, content in previous.items():
                    self.assertEqual((ir / filename).read_text(), content)
                self.assertFalse((ir / 'triggers.json').exists())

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
                ProjectCompiler(str(OPCODES)).compile_directory(Path(str(scripts)).parent, Path(str(ir / 'scripts.json')).parent, scripts_filename=Path(str(ir / 'scripts.json')).name)
            for name, content in originals.items():
                self.assertEqual((ir / name).read_text(), content)


if __name__ == '__main__':
    unittest.main()
