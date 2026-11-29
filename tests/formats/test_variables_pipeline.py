"""Optional global names, stable slots, source aliases, and isolated builds."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.compiler.module import export_module
from src.compiler.source import ProjectCompiler
from src.decompiler.module import ModuleDecompiler
from src.decompiler.symbols import ModuleLookup
from src.ir0 import ModuleDocument
from src.ir0.variables import GlobalVariablesTable, valid_alias
from src.transpiler.module import transpile_module


REPO = Path(__file__).resolve().parents[2]
OPCODES = REPO / 'src/data/opcodes.json'


class VariableTests(unittest.TestCase):
    def build(self, scripts, ir, output):
        with contextlib.redirect_stdout(io.StringIO()):
            ProjectCompiler(str(OPCODES)).compile_directory(Path(str(scripts)).parent, Path(str(ir / 'scripts.json')).parent, scripts_filename=Path(str(ir / 'scripts.json')).name)
            export_module(str(ir), str(output))

    def test_full_pipeline_uses_names_in_all_owners_and_preserves_unused_names(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            def assign(index, value):
                return f'1 2133 2 {(2 << 56) | index} {value}'
            originals = {
                'strings.txt': 'stringsfile version 1\n0\n', 'quick_strings.txt': '0\n',
                'variables.txt': 'g_game_type\ng_initial_stockpile_multiplier\nunused_reservation\n',
                'scripts.txt': 'scriptsfile version 1\n1\nhelper -1\n' + assign(0, 0) + '\n',
                'simple_triggers.txt': 'simple_triggers_file version 1\n1\n1.000000 ' + assign(1, 1) + '\n',
                'triggers.txt': 'triggersfile version 1\n1\n1.000000 0.000000 0.000000 0 ' + assign(0, 2) + '\n',
                'mission_templates.txt': 'missionsfile version 1\n1\nmst_battle battle 0 -1\nBattle\n0\n1\n'
                    '1.000000 0.000000 0.000000 0 ' + assign(0, 3) + '\n',
                'presentations.txt': 'presentationsfile version 1\n1\nprsnt_menu 0 0 1\n-60.000000 ' + assign(1, 4) + '\n',
            }
            for name, content in originals.items():
                (module / name).write_text(content)
            ir = root / 'ir0'
            with contextlib.redirect_stdout(io.StringIO()):
                result = ModuleDecompiler(str(module)).decompile(str(ir))
                transpile_module(Path(str(ir / 'scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(ir / 'scripts.json')).name)
            self.assertEqual(result.global_variables_count, 3)
            self.assertIn('assign(g.game_type, 0)', (root / 'src/scripts/helper.py').read_text())
            self.assertIn('g.initial_stockpile_multiplier', (root / 'src/presentations/menu.py').read_text())
            self.assertIn('g.game_type', (root / 'src/mission_templates/battle.py').read_text())
            param = json.loads((ir / 'scripts.json').read_text())['scripts'][0]['operations'][0]['params'][0]
            self.assertEqual(param, {'type': 'global', 'id': 'g_game_type'})
            self.build(root / 'src/scripts', ir, root / 'output')
            for name, expected in originals.items():
                self.assertEqual((root / 'output' / name).read_text().split(), expected.split(), name)
            # Generated metadata is sufficient to rebuild without any existing IR.
            self.build(root / 'src/scripts', root / 'fresh_ir', root / 'fresh_output')
            for name, expected in originals.items():
                self.assertEqual((root / 'fresh_output' / name).read_text().split(), expected.split(), name)

    def test_missing_or_partial_names_keep_numeric_fallback_and_append_after_unknown_slot(self):
        for names in (None, 'g_known\n'):
            with self.subTest(names=names), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                module = root / 'input'
                module.mkdir()
                originals = {
                    'strings.txt': 'stringsfile version 1\n0\n', 'quick_strings.txt': '0\n',
                    'scripts.txt': f'scriptsfile version 1\n1\nhelper -1\n2 2133 2 {2 << 56} 0 2133 2 {(2 << 56) | 21} 1\n',
                }
                if names is not None:
                    originals['variables.txt'] = names
                for name, content in originals.items():
                    (module / name).write_text(content)
                ir = root / 'ir0'
                with contextlib.redirect_stdout(io.StringIO()):
                    ModuleDecompiler(str(module)).decompile(str(ir))
                    transpile_module(Path(str(ir / 'scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(ir / 'scripts.json')).name)
                source = root / 'src/scripts/helper.py'
                content = source.read_text()
                self.assertIn('g.global_21', content)
                self.assertIn('g.global_0' if names is None else 'g.known', content)
                self.build(root / 'src/scripts', ir, root / 'output')
                self.assertEqual((root / 'output/scripts.txt').read_text().split(), originals['scripts.txt'].split())
                source.write_text(content + '\n        assign(g.new_variable, 2)\n')
                self.build(root / 'src/scripts', ir, root / 'output')
                records = json.loads((ir / 'variables.json').read_text())['records']
                self.assertEqual(next(r['id'] for r in records if r['name'] == 'new_variable'), 22)
                self.assertIn(str((2 << 56) | 22), (root / 'output/scripts.txt').read_text())

    def test_aliases_are_valid_unique_and_original_names_roundtrip(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            names = ['g_game_type', 'game_type', 'g_for', 'g_reset', 'g_global_21', 'g_1x', 'g_a-b', 'g_a_b', '__private']
            (root / 'strings.txt').write_text('stringsfile version 1\n0\n')
            (root / 'quick_strings.txt').write_text('0\n')
            (root / 'variables.txt').write_text('\n'.join(names) + '\n')
            table = GlobalVariablesTable(ModuleLookup(str(root)).global_variables())
            aliases = [r['alias'] for r in table.records]
            self.assertEqual(aliases[:2], ['game_type', 'game_type_2'])
            self.assertEqual(len(set(aliases)), len(aliases))
            self.assertTrue(all(valid_alias(a) for a in aliases))
            self.assertEqual(table.export_names().splitlines(), names)
            # Alias changes preserve the original identity and its pinned slot.
            table.declare(id=0, name='g_game_type', alias='mode')
            self.assertEqual(table.use_alias('mode'), 'g_game_type')
            self.assertEqual(table.to_document().records[0]['id'], 0)

    def test_new_names_are_deterministic_and_project_state_does_not_leak(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for project, slot in [('one', 9), ('two', 3), ('one_again', 9)]:
                scripts = root / project / 'src/scripts'
                scripts.mkdir(parents=True)
                (scripts.parent / 'variables.py').write_text(
                    'from interlay.vars import GlobalVariable, g\n'
                    f'global_variables = [GlobalVariable(id={slot}, name="g_game_type", alias="game_type")]\n'
                    'cached = g.game_type\n'
                )
                (scripts / 'main.py').write_text(
                    'from interlay.script import Script\nfrom interlay.ops import assign\n'
                    'from interlay.vars import g\nfrom variables import cached\n'
                    'class script_main(Script):\n    def run(self):\n'
                    '        assign(cached, 0)\n        assign(g.z_new, 1)\n        assign(g.a_new, 2)\n'
                )
                self.build(scripts, root / project / 'ir0', root / project / 'output')
                records = json.loads((root / project / 'ir0/variables.json').read_text())['records']
                self.assertEqual([(r['id'], r['name']) for r in records],
                                 [(slot, 'g_game_type'), (slot + 1, 'a_new'), (slot + 2, 'z_new')])
                self.assertIn(str((2 << 56) | slot), (root / project / 'output/scripts.txt').read_text())

    def test_failure_preserves_all_canonical_files_and_releases_global_scope(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            scripts = root / 'src/scripts'
            scripts.mkdir(parents=True)
            source = scripts / 'main.py'
            valid = ('from interlay.script import Script\nfrom interlay.ops import assign\n'
                     'from interlay.vars import g\nclass script_main(Script):\n'
                     '    def run(self):\n        assign(g.existing, 0)\n')
            source.write_text(valid)
            self.build(scripts, root / 'ir0', root / 'output')
            previous = {p: p.read_bytes() for p in (root / 'ir0').glob('*.json')}
            source.write_text(valid + '        assign(g.failed_new, 1)\n        raise RuntimeError("failure")\n')
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                ProjectCompiler(str(OPCODES)).compile_directory(Path(str(scripts)).parent, Path(str(root / 'ir0/scripts.json')).parent, scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
            for path, content in previous.items():
                self.assertEqual(path.read_bytes(), content)
            from interlay.vars import g
            self.assertIsNone(g._table)
            source.write_text(valid + '        assign(g.success, 1)\n')
            self.build(scripts, root / 'ir0', root / 'output')
            names = [r['name'] for r in json.loads((root / 'ir0/variables.json').read_text())['records']]
            self.assertEqual(names, ['existing', 'success'])

    def test_duplicate_names_slots_and_invalid_aliases_are_rejected(self):
        for records in (
            [{'id': 0, 'name': 'a'}, {'id': 0, 'name': 'b'}],
            [{'id': 0, 'name': 'a'}, {'id': 1, 'name': 'a'}],
            [{'id': 0, 'name': 'a', 'alias': 'reset'}],
            [{'id': 0, 'name': 'a', 'alias': 'global_21'}],
            [{'id': True, 'name': 'a'}],
        ):
            with self.subTest(records=records), self.assertRaises(ValueError):
                GlobalVariablesTable(ModuleDocument('variables', 'variables.txt', 1, '', records))
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'variables.txt').write_text('g_same\ng_same\n')
            with self.assertRaises(ValueError):
                ModuleLookup(str(root)).global_variables()

    def test_original_name_cannot_silently_rebind_an_existing_source_alias(self):
        table = GlobalVariablesTable()
        table.declare(id=0, name='original_name', alias='short_name')
        self.assertEqual(table.use_alias('short_name'), 'original_name')
        with self.assertRaises(ValueError):
            table.use_alias('original_name')
        self.assertEqual(table.use_alias('short_name'), 'original_name')
        self.assertEqual(len(table.records), 1)

    def test_numeric_slots_in_preserved_standalone_ir_are_reserved(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            scripts = root / 'src/scripts'
            scripts.mkdir(parents=True)
            (scripts / 'main.py').write_text(
                'from interlay.script import Script\nfrom interlay.ops import assign\n'
                'from interlay.vars import g\nclass script_main(Script):\n'
                '    def run(self):\n        assign(g.new_variable, 1)\n'
            )
            ir = root / 'ir0'
            ir.mkdir()
            preserved = ModuleDocument('simple_triggers', 'simple_triggers.txt', 1,
                'simple_triggers_file version 1', [{'shape': 'simple', 'check': 1,
                'operations': [{'opcode': 2133, 'flags': [],
                'params': [{'type': 'global', 'index': 99}, {'type': 'lit', 'index': 0}]}]}]).to_json()
            (ir / 'simple_triggers.json').write_text(preserved)
            self.build(scripts, ir, root / 'output')
            records = json.loads((ir / 'variables.json').read_text())['records']
            self.assertEqual([(r['id'], r['name']) for r in records], [(99, None), (100, 'new_variable')])
            self.assertEqual((ir / 'simple_triggers.json').read_text(), preserved)


if __name__ == '__main__':
    unittest.main()
