"""Mission metadata, source ownership, exact sharing, and full round trips."""

import ast
import contextlib
import copy
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.compiler.module import export_module
from src.compiler.source import ProjectCompiler
from src.decompiler.module import ModuleDecompiler
from src.decompiler.mission_templates import MissionTemplatesDecompiler
from src.decompiler.symbols import ModuleLookup
from src.ir0 import TriggerDefinition, Operation, Param
from src.transpiler.module import transpile_module
from src.transpiler.owners import plan_trigger_sharing


REPO = Path(__file__).resolve().parents[2]
OPCODES = REPO / 'src/data/opcodes.json'


class MissionTemplateTests(unittest.TestCase):
    def test_full_roundtrip_shared_local_repeated_triggers_and_empty_description(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            shared = f'-19.000000 0.000000 0.000000 0 1 1 1 {13 << 56}'
            local = '10.000000 0.000000 30.000000 1 31 2 1 1 1 2133 2 72057594037927936 5'
            other = '11.000000 0.000000 30.000000 0 1 2133 2 72057594037927936 6'
            originals = {
                'strings.txt': 'stringsfile version 1\n0\n', 'quick_strings.txt': '0\n',
                'scripts.txt': f'scriptsfile version 1\n1\nhelper -1\n1 2133 2 {1 << 56} {(11 << 56) | 1}\n',
                'mission_templates.txt':
                    'missionsfile version 1\n3\n'
                    'mst_z_last z_last 2 -1\nBattle_description\n1 0 16 0 16 1 2 3 4\n3\n'
                    + shared + '\n' + local + '\n' + shared + '\n'
                    'mst_for legacy_header 2147483648 -1\n\n0\n1\n' + shared + '\n'
                    'mst_common common 0 -1\nCommon\n0\n2\n' + other + '\n' + shared + '\n',
            }
            for name, value in originals.items():
                (module / name).write_text(value)
            ir = root / 'ir0'
            with contextlib.redirect_stdout(io.StringIO()):
                result = ModuleDecompiler(str(module)).decompile(str(ir))
                transpile_module(Path(str(ir / 'scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(ir / 'scripts.json')).name)
            self.assertEqual(result.mission_templates_count, 3)
            common = (root / 'src/mission_templates/common_triggers.py').read_text()
            z_last = (root / 'src/mission_templates/z_last.py').read_text()
            reserved = (root / 'src/mission_templates/common.py').read_text()
            self.assertEqual(common.count('class common_trigger_'), 1)
            self.assertEqual(z_last.count('        common_trigger_1,'), 2)
            self.assertIn('class z_last_trigger_2(Trigger)', z_last)
            self.assertIn('class common_trigger_1_local(Trigger)', reserved)
            self.assertFalse((root / 'src/triggers').exists())
            self.assertFalse(any(isinstance(node, (ast.For, ast.ListComp)) for node in ast.walk(ast.parse(z_last))))
            with contextlib.redirect_stdout(io.StringIO()):
                ProjectCompiler(str(OPCODES)).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(ir / 'scripts.json')).parent, scripts_filename=Path(str(ir / 'scripts.json')).name)
                export_module(str(ir), str(root / 'output'))
            for name, expected in originals.items():
                self.assertEqual((root / 'output' / name).read_text().split(), expected.split())
            data = json.loads((ir / 'mission_templates.json').read_text())
            self.assertEqual([(r['id'], r['name']) for r in data['records']], [(0, 'z_last'), (1, 'for'), (2, 'common')])
            self.assertEqual(data['records'][1]['description'], '')
            self.assertEqual(data['records'][1]['header_name'], 'legacy_header')

    def test_authored_owner_classes_link_and_fill_slots_before_recording(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            scripts = root / 'src/scripts'
            missions = root / 'src/mission_templates'
            scripts.mkdir(parents=True)
            missions.mkdir()
            (missions / 'common_triggers.py').write_text(
                'from interlay.triggers import Trigger\n'
                'from interlay.ops import display_message\n'
                'class common_notice(Trigger):\n'
                '    check = 1.0\n'
                '    def run(self):\n'
                '        display_message("Shared text")\n'
            )
            (missions / 'owners.py').write_text(
                'from interlay.mission_templates import MissionTemplate, SpawnRecord\n'
                'from .common_triggers import common_notice\n'
                'class z_last(MissionTemplate):\n'
                '    id = 1\n'
                '    triggers = [common_notice, common_notice]\n'
                '    spawn_records = [SpawnRecord(entry_point=i) for i in range(2)]\n'
                'class a_first(MissionTemplate):\n'
                '    triggers = [common_notice]\n'
            )
            (scripts / 'use_owner.py').write_text(
                'from interlay.script import Script\n'
                'from interlay.ops import assign\n'
                'from interlay.vars import reg\n'
                'from mission_templates.owners import z_last\n'
                'class script_use_owner(Script):\n'
                '    def run(self):\n'
                '        assign(reg.r0, z_last)\n'
            )
            output = root / 'ir0/scripts.json'
            with contextlib.redirect_stdout(io.StringIO()):
                ProjectCompiler(str(OPCODES)).compile_directory(Path(str(scripts)).parent, Path(str(output)).parent, scripts_filename=Path(str(output)).name)
                export_module(str(output.parent), str(root / 'output'))
            document = json.loads((output.parent / 'mission_templates.json').read_text())
            self.assertEqual([(r['name'], r['id']) for r in document['records']], [('a_first', 0), ('z_last', 1)])
            self.assertEqual(len(document['records'][1]['triggers']), 2)
            self.assertEqual(len(document['records'][1]['spawn_records']), 2)
            params = json.loads(output.read_text())['scripts'][0]['operations'][0]['params']
            self.assertEqual(params[1], {'type': 'mission_tpl', 'id': 'z_last'})
            self.assertIn(str((11 << 56) | 1), (root / 'output/scripts.txt').read_text())
            self.assertEqual(len(json.loads((output.parent / 'texts.json').read_text())['entries']), 1)

    def test_sharing_is_exact_and_ignores_only_source_names_and_flag_order(self):
        record = TriggerDefinition(check=1.0, shape='full', name='first', consequences=[
            Operation(31, ['neg', 'this_or_next'], [Param('local', 0), Param('lit', 1)])
        ]).to_dict()
        equivalent = copy.deepcopy(record)
        equivalent['name'] = 'second'
        equivalent['consequences'][0]['flags'].reverse()
        different = copy.deepcopy(record)
        different['consequences'][0]['params'][1]['index'] = 2
        _, attachments, shared = plan_trigger_sharing([
            {'triggers': [record, different, record]}, {'triggers': [equivalent]},
        ])
        self.assertEqual(len(shared), 1)
        self.assertEqual(attachments[0][0], attachments[0][2])
        self.assertNotEqual(attachments[0][0], attachments[0][1])

    def test_invalid_metadata_or_trigger_shape_preserves_project_ir(self):
        variants = [
            '    flags = True\n',
            '    spawn_records = [SpawnRecord(0, items=list(range(9)))]\n',
            '    triggers = [SimpleTrigger(check=1.0)]\n',
        ]
        for fields in variants:
            with self.subTest(fields=fields), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                scripts = root / 'src/scripts'
                missions = root / 'src/mission_templates'
                scripts.mkdir(parents=True)
                missions.mkdir()
                (missions / 'bad.py').write_text(
                    'from interlay.mission_templates import MissionTemplate, SpawnRecord\n'
                    'from interlay.triggers import SimpleTrigger\nclass bad(MissionTemplate):\n' + fields
                )
                ir = root / 'ir0'
                ir.mkdir()
                original = {
                    'scripts.json': '{"version":1,"scripts":[]}',
                    'texts.json': '{"entries":[]}',
                    'mission_templates.json': '{"kind":"mission_templates","source_file":"mission_templates.txt","version":1,"header":"missionsfile version 1","records":[]}',
                }
                for name, content in original.items():
                    (ir / name).write_text(content)
                with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                    ProjectCompiler(str(OPCODES)).compile_directory(Path(str(scripts)).parent, Path(str(ir / 'scripts.json')).parent, scripts_filename=Path(str(ir / 'scripts.json')).name)
                for name, content in original.items():
                    self.assertEqual((ir / name).read_text(), content)

    def test_parser_rejects_counts_truncation_and_trailing_data(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'strings.txt').write_text('stringsfile version 1\n0\n')
            (root / 'quick_strings.txt').write_text('0\n')
            parser = MissionTemplatesDecompiler(ModuleLookup(str(root)))
            for content in (
                'bad version 1\n0\n', 'missionsfile version 1\n-1\n',
                'missionsfile version 1\n1\n',
                'missionsfile version 1\n1\nmst_a a 0 -1\nDescription\n1 0 0 0\n',
                'missionsfile version 1\n1\nmst_a a 0 -1\nDescription\n0 0 123\n',
            ):
                with self.subTest(content=content), self.assertRaises(ValueError):
                    parser.parse(content, [])


if __name__ == '__main__':
    unittest.main()
