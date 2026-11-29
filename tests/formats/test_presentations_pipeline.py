"""Presentation ownership, shared handlers, reference linking, and round trips."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.compiler.module import export_module
from src.compiler.source import ProjectCompiler
from src.decompiler.module import ModuleDecompiler
from src.decompiler.presentations import PresentationsDecompiler
from src.decompiler.symbols import ModuleLookup
from src.transpiler.module import transpile_module


REPO = Path(__file__).resolve().parents[2]
OPCODES = REPO / 'src/data/opcodes.json'


class PresentationTests(unittest.TestCase):
    def test_full_roundtrip_preserves_shared_local_and_repeated_handlers(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            shared = f'-60.000000 2 1 1 {13 << 56} 900 1 {(21 << 56) | 1}'
            local = '-61.000000 1 902 1 42'
            other = '-61.000000 1 902 1 43'
            originals = {
                'strings.txt': 'stringsfile version 1\n0\n', 'quick_strings.txt': '0\n',
                'scripts.txt': f'scriptsfile version 1\n1\nhelper -1\n1 900 1 {(21 << 56) | 2}\n',
                'presentations.txt': 'presentationsfile version 1\n3\n'
                    'prsnt_z_last 2147483648 2 3\n' + shared + '\n' + local + '\n' + shared + '\n'
                    'prsnt_for 1 -1 1\n' + shared + '\n'
                    'prsnt_common 0 0 2\n' + other + '\n' + shared + '\n',
            }
            for name, value in originals.items():
                (module / name).write_text(value)
            ir = root / 'ir0'
            with contextlib.redirect_stdout(io.StringIO()):
                result = ModuleDecompiler(str(module)).decompile(str(ir))
                transpile_module(Path(str(ir / 'scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(ir / 'scripts.json')).name)
            self.assertEqual(result.presentations_count, 3)
            common = (root / 'src/presentations/common_triggers.py').read_text()
            owner = (root / 'src/presentations/z_last.py').read_text()
            reserved = (root / 'src/presentations/common.py').read_text()
            self.assertEqual(common.count('class common_trigger_'), 1)
            self.assertIn('class z_last_trigger_2(SimpleTrigger)', owner)
            self.assertIn('class common_trigger_1_local(SimpleTrigger)', reserved)
            self.assertEqual(owner.count('        common_trigger_1,'), 2)
            self.assertFalse((root / 'src/triggers').exists())
            with contextlib.redirect_stdout(io.StringIO()):
                ProjectCompiler(str(OPCODES)).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(ir / 'scripts.json')).parent, scripts_filename=Path(str(ir / 'scripts.json')).name)
                export_module(str(ir), str(root / 'output'))
            for name, expected in originals.items():
                self.assertEqual((root / 'output' / name).read_text().split(), expected.split())
            data = json.loads((ir / 'presentations.json').read_text())
            self.assertEqual([(r['id'], r['name']) for r in data['records']], [(0, 'z_last'), (1, 'for'), (2, 'common')])
            self.assertEqual(data['records'][1]['background_mesh'], {'type': 'mesh', 'index': -1})

    def test_authored_multiple_owners_callbacks_and_cross_format_class_references(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            scripts = root / 'src/scripts'
            presentations = root / 'src/presentations'
            missions = root / 'src/mission_templates'
            for directory in (scripts, presentations, missions):
                directory.mkdir(parents=True)
            (presentations / 'owners.py').write_text(
                'from interlay.presentations import Presentation\n'
                'from interlay.triggers import SimpleTrigger\n'
                'from interlay.refs import mesh\n'
                'from interlay.ops import display_message\n'
                'def notice():\n    display_message("Shared text")\n'
                'handler = SimpleTrigger(check=-60, run=notice)\n'
                'class z_last(Presentation):\n'
                '    id = 1\n    background_mesh = mesh[7]\n    triggers = [handler, handler]\n'
                'class a_first(Presentation):\n    background_mesh = -1\n    triggers = [handler]\n'
            )
            (scripts / 'use_owner.py').write_text(
                'from interlay.script import Script\nfrom interlay.ops import start_presentation\n'
                'from presentations.owners import z_last\n'
                'class script_use_owner(Script):\n    def run(self):\n        start_presentation(z_last)\n'
            )
            (missions / 'owner.py').write_text(
                'from interlay.mission_templates import MissionTemplate\n'
                'from interlay.triggers import Trigger\nfrom interlay.ops import start_presentation\n'
                'from presentations.owners import a_first\n'
                'class handler(Trigger):\n    check = 0\n    def run(self):\n        start_presentation(a_first)\n'
                'class battle(MissionTemplate):\n    triggers = [handler]\n'
            )
            output = root / 'ir0/scripts.json'
            with contextlib.redirect_stdout(io.StringIO()):
                ProjectCompiler(str(OPCODES)).compile_directory(Path(str(scripts)).parent, Path(str(output)).parent, scripts_filename=Path(str(output)).name)
                export_module(str(output.parent), str(root / 'output'))
            data = json.loads((output.parent / 'presentations.json').read_text())
            self.assertEqual([(r['name'], r['id']) for r in data['records']], [('a_first', 0), ('z_last', 1)])
            self.assertEqual(len(data['records'][1]['triggers']), 2)
            self.assertEqual(json.loads(output.read_text())['scripts'][0]['operations'][0]['params'],
                             [{'type': 'presentation', 'id': 'z_last'}])
            self.assertIn(str((21 << 56) | 1), (root / 'output/scripts.txt').read_text())
            self.assertIn(str(21 << 56), (root / 'output/mission_templates.txt').read_text())
            self.assertIn('prsnt_z_last 0 7 2', (root / 'output/presentations.txt').read_text())
            self.assertEqual(len(json.loads((output.parent / 'texts.json').read_text())['entries']), 1)

    def test_invalid_metadata_shape_and_symbols_leave_canonical_ir_unchanged(self):
        variants = [
            '    flags = True\n    background_mesh = 0\n',
            '    background_mesh = mesh["unknown"]\n',
            '    background_mesh = item[2]\n',
            '    background_mesh = False\n',
            '',
            '    background_mesh = 0\n    triggers = [Trigger(check=1)]\n',
            '    background_mesh = 0\n    triggers = [SimpleTrigger(check=-60, run=unknown)]\n',
        ]
        for fields in variants:
            with self.subTest(fields=fields), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                scripts = root / 'src/scripts'
                presentations = root / 'src/presentations'
                scripts.mkdir(parents=True)
                presentations.mkdir()
                (presentations / 'bad.py').write_text(
                    'from interlay.presentations import Presentation\n'
                    'from interlay.triggers import SimpleTrigger, Trigger\n'
                    'from interlay.refs import mesh, item, presentation\n'
                    'from interlay.ops import start_presentation\n'
                    'def unknown():\n    start_presentation(presentation["missing"])\n'
                    'class bad(Presentation):\n    pass\n' + fields
                )
                ir = root / 'ir0'
                ir.mkdir()
                original = {
                    'scripts.json': '{"version":1,"scripts":[]}',
                    'texts.json': '{"entries":[]}',
                    'presentations.json': '{"kind":"presentations","source_file":"presentations.txt","version":1,"header":"presentationsfile version 1","records":[]}',
                }
                for name, content in original.items():
                    (ir / name).write_text(content)
                with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                    ProjectCompiler(str(OPCODES)).compile_directory(Path(str(scripts)).parent, Path(str(ir / 'scripts.json')).parent, scripts_filename=Path(str(ir / 'scripts.json')).name)
                for name, content in original.items():
                    self.assertEqual((ir / name).read_text(), content)

    def test_parser_rejects_counts_truncation_duplicate_names_and_trailing_data(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'strings.txt').write_text('stringsfile version 1\n0\n')
            (root / 'quick_strings.txt').write_text('0\n')
            parser = PresentationsDecompiler(ModuleLookup(str(root)))
            for content in (
                'bad version 1\n0\n', 'presentationsfile version 1\n-1\n',
                'presentationsfile version 1\n1\n',
                'presentationsfile version 1\n1\nprsnt_a 0\n',
                'presentationsfile version 1\n1\nprsnt_a 0 2 -1\n',
                'presentationsfile version 1\n1\nprsnt_a 0 2 1\n-60 1 902\n',
                'presentationsfile version 1\n2\nprsnt_a 0 2 0\nprsnt_a 1 2 0\n',
                'presentationsfile version 1\n1\nprsnt_a 0 2 0\n123\n',
            ):
                with self.subTest(content=content), self.assertRaises(ValueError):
                    parser.parse(content, [])


if __name__ == '__main__':
    unittest.main()
