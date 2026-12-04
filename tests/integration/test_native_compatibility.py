"""Small module-independent regressions for cases exposed by stock Native data."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.compiler.module import export_module
from src.compiler.source import ProjectCompiler
from src.decompiler.module import ModuleDecompiler
from src.transpiler.module import transpile_module


def item(name):
    return (f'itm_{name} Item Items 0 0 0 10 0 0.000000 100 '.encode()
            + b'0 ' * 11 + b'\n0\n0\n')


class NativeCompatibilityTests(unittest.TestCase):
    def test_legacy_bytes_repeated_text_and_item_ids_survive_a_fresh_source_build(self):
        tables = {
            'scripts.txt': (b'scriptsfile version 1\n1\nmain -1\n8 '
                + b' '.join(f'1106 1 {(tag << 56) | index}'.encode() for tag in (3, 22) for index in (0, 1))
                + b' ' + b' '.join(f'2133 2 {(1 << 56) | index} {(4 << 56) | index}'.encode() for index in range(3))
                + b' ' + f'1910 2 {10 << 56} 0\n'.encode()),
            'strings.txt': b'stringsfile version 1\n2\nstr_same First_\x97\x81\xe9_\xe2\x80\x94\nstr_same Second\n',
            'quick_strings.txt': b'2\nqstr_same First_\x96\nqstr_same Second\n',
            'item_kinds1.txt': b'itemsfile version 3\n3\n' + item('same') * 2 + item('same_record'),
            'quests.txt': b'questsfile version 1\n1\nqst_one Quest_\x97 0 Description_\x85\n',
            'variables.txt': b'legacy_\x97\n',
            'conversation.txt': b'dialogsfile version 2\n0\n',
            'dialog_states.txt': b'legacy \x97 state\nsecond\n',
        }
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'input').mkdir()
            for name, content in tables.items():
                (root / 'input' / name).write_bytes(content)
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(root / 'input')).decompile(str(root / 'imported'))
                export_module(str(root / 'imported'), str(root / 'direct'))
                transpile_module(root / 'imported', root / 'src')
                ProjectCompiler().compile_directory(root / 'src', root / 'fresh')
                export_module(str(root / 'fresh'), str(root / 'output'))
            for directory in ('direct', 'output'):
                for name, expected in tables.items():
                    self.assertEqual((root / directory / name).read_bytes().split(), expected.split(), (directory, name))
            records = json.loads((root / 'fresh/items.json').read_text())['records']
            self.assertEqual([r['name'] for r in records], ['same', 'same_record', 'same_record_record'])
            self.assertEqual(records[1]['identifier'], 'same')
            self.assertEqual(records[2]['identifier'], 'same_record')
            script = (root / 'src/scripts/main.py').read_text()
            self.assertIn('jump_to_scene(', script)
            self.assertNotIn('op_1910', script)
            self.assertIn('string[0]', script)
            texts = json.loads((root / 'fresh/texts.json').read_text())['entries']
            self.assertEqual([(e['kind'], e['id'], e['localization']) for e in texts],
                             [('string', 0, 'same'), ('string', 1, 'same'),
                              ('quick_string', 0, 'same'), ('quick_string', 1, 'same')])

    def test_repeated_scene_identifiers_roundtrip_with_passage_references(self):
        def scene(name, passages=()):
            return (f'scn_{name} Scene_{name} 256 none none 0.000000 0.000000 100.000000 100.000000 '
                    f'-100.000000 0x0\n{len(passages)} {" ".join(passages)}\n0\nouter_terrain_plain\n')
        tables = {
            'scripts.txt': b'scriptsfile version 1\n0\n',
            'strings.txt': b'stringsfile version 1\n0\n',
            'quick_strings.txt': b'0\n',
            'scenes.txt': ('scenesfile version 1\n4\n' + scene('same') + scene('same', ('1', '100000'))
                           + scene('same_record') + scene('other', ('2',))).encode(),
        }
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'input').mkdir()
            for name, content in tables.items():
                (root / 'input' / name).write_bytes(content)
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(root / 'input')).decompile(str(root / 'imported'))
                export_module(str(root / 'imported'), str(root / 'direct'))
                transpile_module(root / 'imported', root / 'src')
                ProjectCompiler().compile_directory(root / 'src', root / 'fresh')
                export_module(str(root / 'fresh'), str(root / 'output'))
            for directory in ('direct', 'output'):
                self.assertEqual((root / directory / 'scenes.txt').read_bytes().split(),
                                 tables['scenes.txt'].split(), directory)
            records = json.loads((root / 'fresh/scenes.json').read_text())['records']
            self.assertEqual([r['name'] for r in records],
                             ['same', 'same_record', 'same_record_record', 'other'])
            self.assertEqual(records[1]['identifier'], 'same')
            self.assertEqual(records[2]['identifier'], 'same_record')
            self.assertNotIn('identifier', records[0])
            self.assertEqual(records[1]['passages'][0], {'type': 'scene', 'id': 'same_record'})
            self.assertEqual(records[3]['passages'][0], {'type': 'scene', 'id': 'same_record_record'})

    def test_uncataloged_opcodes_roundtrip_by_numeric_name(self):
        tables = {
            'scripts.txt': b'scriptsfile version 1\n1\nmain -1\n2 6000 1 0 6001 2 1 2\n',
            'strings.txt': b'stringsfile version 1\n0\n',
            'quick_strings.txt': b'0\n',
        }
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'input').mkdir()
            for name, content in tables.items():
                (root / 'input' / name).write_bytes(content)
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(root / 'input')).decompile(str(root / 'imported'))
                transpile_module(root / 'imported', root / 'src')
                ProjectCompiler().compile_directory(root / 'src', root / 'fresh')
                export_module(str(root / 'fresh'), str(root / 'output'))
            script = (root / 'src/scripts/main.py').read_text()
            self.assertIn('op_6000(', script)
            self.assertIn('op_6001(', script)
            self.assertEqual((root / 'output/scripts.txt').read_bytes().split(),
                             tables['scripts.txt'].split())

    def test_pinned_text_declarations_reference_their_own_numeric_slots(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for package in ('texts', 'scripts'):
                (root / 'src' / package).mkdir(parents=True)
            (root / 'src/texts/definitions.py').write_text(
                'from interlay.text import String, QuickString\n'
                'first = String("First", id=0, localization="same")\n'
                'second = String("Second", id=1, localization="same")\n'
                'quick_first = QuickString("First", id=0, localization="same")\n'
                'quick_second = QuickString("Second", id=1, localization="same")\n')
            path = root / 'src/scripts/main.py'
            path.write_text('from interlay.script import Script\nfrom interlay.ops import display_message\n'
                'from texts.definitions import first, second, quick_first, quick_second\n'
                'class script_main(Script):\n    def run(self):\n'
                '        for text in (first, second, quick_first, quick_second):\n            display_message(text)\n')
            with contextlib.redirect_stdout(io.StringIO()):
                ProjectCompiler().compile_directory(root / 'src', root / 'ir0')
                export_module(str(root / 'ir0'), str(root / 'output'))
            operations = json.loads((root / 'ir0/scripts.json').read_text())['scripts'][0]['operations']
            self.assertEqual([op['params'][0] for op in operations],
                             [{'type': kind, 'index': i} for kind in ('string', 'qstr') for i in (0, 1)])
            before = {p.name: p.read_bytes() for p in (root / 'ir0').glob('*.json')}
            path.write_text('from interlay.script import Script\nfrom interlay.ops import display_message\n'
                'from interlay.refs import string\nclass script_main(Script):\n'
                '    def run(self):\n        display_message(string["same"])\n')
            for cache in path.parent.glob('__pycache__/*.pyc'):
                cache.unlink()
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaisesRegex(ValueError, 'Ambiguous text localization'):
                ProjectCompiler().compile_directory(root / 'src', root / 'ir0')
            self.assertEqual({p.name: p.read_bytes() for p in (root / 'ir0').glob('*.json')}, before)
