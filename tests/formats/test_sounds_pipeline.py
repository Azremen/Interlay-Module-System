"""Explicit files/events, independent IDs/flags, linking, and sound reconstruction."""

import ast
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.compiler.module import export_module
from src.compiler.sounds import SoundsCompiler
from src.compiler.source import ProjectCompiler
from src.decompiler.module import ModuleDecompiler
from src.decompiler.sounds import parse_document
from src.transpiler.module import transpile_module


ORIGINAL = (
    'soundsfile version 3\n4\nsame.ogg 913\nsame.ogg 1099511627776\n'
    'unused.ogg 0\npath/clip.wav 7\n3\n'
    'snd_z_event 1937 3 0 0 1 7 0 0\n'
    'snd_a_event 0 1 0 1099511627776\nsnd_Sound 0 0\n'
)


class SoundsTests(unittest.TestCase):
    def build(self, root, ir_name='ir0', output_name='output'):
        with contextlib.redirect_stdout(io.StringIO()):
            ProjectCompiler().compile_directory(root / 'src', root / ir_name)
            export_module(str(root / ir_name), str(root / output_name))

    def test_full_module_roundtrip_preserves_file_identity_sharing_and_unused_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'input').mkdir()
            originals = {
                'sounds.txt': ORIGINAL,
                'scripts.txt': f'scriptsfile version 1\n1\nmain -1\n1 600 1 {16 << 56}\n',
                'strings.txt': 'stringsfile version 1\n0\n', 'quick_strings.txt': '0\n',
            }
            for filename, value in originals.items():
                (root / 'input' / filename).write_text(value)
            with contextlib.redirect_stdout(io.StringIO()):
                result = ModuleDecompiler(str(root / 'input')).decompile(str(root / 'ir0'))
                transpile_module(root / 'ir0', root / 'src')
            self.assertEqual(result.record_counts['sounds'], 3)
            document = json.loads((root / 'ir0/sounds.json').read_text())
            self.assertEqual(len(document['metadata']['files']), 4)
            self.assertEqual([r['filename'] for r in document['metadata']['files']],
                             ['same.ogg', 'same.ogg', 'unused.ogg', 'path/clip.wav'])
            file_source = '\n'.join(p.read_text() for p in (root / 'src/sounds').glob('files_*.py'))
            self.assertEqual(file_source.count('(SoundFile):'), 4)
            event_source = '\n'.join(p.read_text() for p in (root / 'src/sounds').glob('sounds_*.py'))
            self.assertIn('SoundSample(', event_source)
            self.assertIn('from .files_', event_source)
            self.assertIn("sound['z_event']", (root / 'src/scripts/main.py').read_text())
            self.build(root)
            self.build(root, 'fresh_ir', 'fresh_output')
            for directory in ('output', 'fresh_output'):
                for filename, value in originals.items():
                    self.assertEqual((root / directory / filename).read_text().split(), value.split())

    def test_authored_files_are_explicit_and_never_merged_by_filename(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'src/sounds').mkdir(parents=True)
            (root / 'src/scripts').mkdir()
            (root / 'src/sounds/assets.py').write_text(
                'from interlay.sounds import SoundFile\n'
                'class z_file(SoundFile):\n    id = 0\n    filename = "same.ogg"\n    flags = 16\n'
                'class a_file(SoundFile):\n    filename = "same.ogg"\n    flags = 32\n'
                'class unused(SoundFile):\n    filename = "same.ogg"\n    flags = 16\n')
            (root / 'src/sounds/events.py').write_text(
                'from interlay.sounds import Sound, SoundSample\n'
                'from .assets import z_file as alias, a_file\n'
                'class z_event(Sound):\n    id = 1\n    flags = 7\n'
                '    files = [alias, SoundSample(a_file, flags=3), alias]\n'
                'class a_event(Sound):\n    files = [alias]\n')
            (root / 'src/scripts/main.py').write_text(
                'from interlay.script import Script\nfrom interlay.ops import play_sound\n'
                'from sounds.events import z_event\nclass script_main(Script):\n'
                '    def run(self):\n        play_sound(z_event)\n')
            self.build(root)
            expected = ('soundsfile version 3\n3\nsame.ogg 16\nsame.ogg 32\nsame.ogg 16\n'
                        '2\nsnd_a_event 0 1 0 0\nsnd_z_event 7 3 0 0 1 3 0 0\n')
            self.assertEqual((root / 'output/sounds.txt').read_text().split(), expected.split())
            self.assertIn(str((16 << 56) | 1), (root / 'output/scripts.txt').read_text())
            data = json.loads((root / 'ir0/sounds.json').read_text())
            self.assertEqual([r['name'] for r in data['metadata']['files']], ['z_file', 'a_file', 'unused'])
            self.assertEqual(json.loads((root / 'ir0/texts.json').read_text())['entries'], [])

    def test_invalid_source_leaves_every_canonical_document_unchanged(self):
        variants = [
            'filename = "bad filename.ogg"', 'filename = 42', 'flags = True', 'id = 2',
        ]
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'src/sounds').mkdir(parents=True)
            source = root / 'src/sounds/definitions.py'
            prefix = ('from interlay.sounds import Sound, SoundFile, SoundSample\n'
                      'class clip(SoundFile):\n    filename = "clip.ogg"\n')
            suffix = 'class click(Sound):\n    files = [clip]\n'
            source.write_text(prefix + suffix)
            self.build(root)
            previous = {p: p.read_bytes() for p in (root / 'ir0').glob('*.json')}
            cases = [prefix + '    ' + change + '\n' + suffix for change in variants]
            cases += [prefix + 'class click(Sound):\n    files = ' + value + '\n' for value in (
                '["clip.ogg"]', '[SoundFile()]', '[SoundSample(clip, flags=True)]', '"clip.ogg"')]
            for case in cases:
                source.write_text(case)
                # Avoid stale bytecode when similarly sized authored variants change quickly.
                for cache in (root / 'src/sounds/__pycache__').glob('*.pyc'):
                    cache.unlink()
                with self.subTest(case=case), contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                    ProjectCompiler().compile_directory(root / 'src', root / 'ir0')
                self.assertEqual({p: p.read_bytes() for p in (root / 'ir0').glob('*.json')}, previous)

    def test_parser_rejects_bad_counts_versions_names_links_and_trailing_data(self):
        cases = [
            'soundsfile version 2\n0\n0\n', 'soundsfile version 3\n-1\n',
            'soundsfile version 3\n0\n-1\n', 'soundsfile version 3\n1\nclip.ogg\n',
            'soundsfile version 3\n0\n1\nsnd_a 0 1 0 0\n',
            'soundsfile version 3\n1\na.ogg 0\n1\nsnd_a 0 1 -1 0\n',
            'soundsfile version 3\n0\n2\nsnd_a 0 0\nsnd_a 0 0\n',
            'soundsfile version 3\n0\n1\nbad_a 0 0\n',
            'soundsfile version 3\n0\n1\nsnd_a 0 -1\n', ORIGINAL + 'extra\n',
        ]
        for case in cases:
            with self.subTest(case=case), self.assertRaises(ValueError):
                parse_document(case)
        self.assertEqual(SoundsCompiler().compile(parse_document('soundsfile version 3\n0\n0\n')).split(),
                         'soundsfile version 3 0 0'.split())

    def test_ir_rejects_missing_files_and_unknown_file_reference(self):
        document = parse_document(ORIGINAL)
        del document.metadata['files']
        with self.assertRaises(ValueError):
            SoundsCompiler().compile(document)
        document = parse_document(ORIGINAL)
        document.records[0]['files'][0]['file']['id'] = 'missing'
        with self.assertRaises(ValueError):
            SoundsCompiler().compile(document)

    def test_large_file_and_event_groups_preserve_separate_numeric_orders(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'ir0').mkdir()
            names = [f'b_{259 - index:03d}' for index in range(260)]
            content = ('soundsfile version 3\n260\n' + 'same.ogg 0\n' * 260 + '260\n'
                       + ''.join(f'snd_{name} 0 1 {index} 0\n' for index, name in enumerate(names)))
            document = parse_document(content)
            # Use one initial letter for file identities too, to exercise balanced splitting.
            for index, record in enumerate(document.metadata['files']):
                record['name'] = names[index]
            for index, record in enumerate(document.records):
                record['files'][0]['file']['id'] = names[index]
            (root / 'ir0/sounds.json').write_text(document.to_json())
            with contextlib.redirect_stdout(io.StringIO()):
                transpile_module(root / 'ir0', root / 'src')
            for prefix in ('files', 'sounds'):
                files = sorted((root / 'src/sounds').glob(prefix + '_*.py'))
                self.assertEqual([p.name for p in files], [prefix + '_b_01.py', prefix + '_b_02.py'])
                for file in files:
                    classes = [n.name for n in ast.parse(file.read_text()).body if isinstance(n, ast.ClassDef)]
                    self.assertEqual(len(classes), 130)
                    self.assertEqual(classes, sorted(classes))
            self.build(root, 'fresh_ir', 'output')
            self.assertEqual((root / 'output/sounds.txt').read_text().split(), content.split())

