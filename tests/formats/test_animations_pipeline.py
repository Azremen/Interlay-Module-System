"""Action groups and explicit sequences: ordering, packing, linking, and recovery."""

import ast
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.compiler.animations import AnimationsCompiler
from src.compiler.module import export_module
from src.compiler.source import ProjectCompiler
from src.decompiler.animations import parse_document
from src.decompiler.module import ModuleDecompiler
from src.transpiler.module import transpile_module


SEQUENCE = '1e+0 human 20 -4 1099780063361 4294967295 0 -0.0000 2E-2 .25'
ORIGINAL = (f'4\nz_action {(17 << 24) | (1 << 40) | 0x200400} {0x2000000 | 0xa000 | 12} 3\n'
            + (SEQUENCE + '\n') * 3
            + 'for 0 0 1\n0.500000 human 0 9 2 58726 0.0 0.0 0.0 0.0\n'
            + 'Action 0 0 0\nz_action_sequence_1 0 0 1\n' + SEQUENCE + '\n')


class AnimationTests(unittest.TestCase):
    def build(self, root, ir_name='ir0', output_name='output'):
        with contextlib.redirect_stdout(io.StringIO()):
            ProjectCompiler().compile_directory(root / 'src', root / ir_name)
            export_module(str(root / ir_name), str(root / output_name))

    def test_full_roundtrip_preserves_every_sequence_occurrence_and_numeric_token(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'input').mkdir()
            originals = {
                'actions.txt': ORIGINAL,
                'scripts.txt': f'scriptsfile version 1\n1\nmain -1\n1 1740 2 0 {25 << 56}\n',
                'strings.txt': 'stringsfile version 1\n0\n', 'quick_strings.txt': '0\n',
            }
            for filename, value in originals.items():
                (root / 'input' / filename).write_text(value)
            with contextlib.redirect_stdout(io.StringIO()):
                result = ModuleDecompiler(str(root / 'input')).decompile(str(root / 'ir0'))
                transpile_module(root / 'ir0', root / 'src')
            self.assertEqual(result.record_counts['animations'], 4)
            sources = '\n'.join(p.read_text() for p in (root / 'src/animations').glob('animations_*.py'))
            self.assertEqual(sources.count('(Animation):'), 5)
            self.assertEqual(sources.count('(Action):'), 4)
            self.assertIn('acf_anim_length(17)', sources)
            self.assertIn('amf_rider_rot_shield', sources)
            self.assertIn('arf_blend_in_128', sources)
            self.assertIn("duration = '1e+0'", sources)
            self.assertIn("displacement = ('0', '-0.0000', '2E-2')", sources)
            self.assertIn("animation['z_action']", (root / 'src/scripts/main.py').read_text())
            self.assertNotIn('module_animations', sources)
            self.assertEqual((root / 'src/animations/__init__.py').read_text(), '')
            self.build(root)
            self.build(root, 'fresh_ir', 'fresh_output')
            for directory in ('output', 'fresh_output'):
                for filename, value in originals.items():
                    self.assertEqual((root / directory / filename).read_text().split(), value.split(), filename)

    def test_authored_groups_share_explicit_classes_without_merging_rows(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'src/animations').mkdir(parents=True)
            (root / 'src/scripts').mkdir()
            for module, start in [('first', 0), ('second', 20)]:
                (root / 'src/animations' / (module + '.py')).write_text(
                    'from interlay.animations import Animation\n'
                    'from interlay.header_animations import arf_cyclic, pack2f\n'
                    'class defaults(Animation):\n    flags = arf_cyclic\n'
                    'class clip(defaults):\n    duration = 2\n    resource = "human"\n'
                    f'    start_frame = {start}\n    end_frame = {start + 10}\n'
                    '    flags = arf_cyclic\n    sound_timing = pack2f(0.4, 0.9)\n')
            (root / 'src/animations/groups.py').write_text(
                'from interlay.animations import Action\n'
                'from interlay.header_animations import acf_anim_length, amf_play\n'
                'from .first import clip\nfrom .second import clip as other\n'
                'def repeated():\n    return [clip, clip]\n'
                'class z_action(Action):\n    id = 1\n    animations = [other] + repeated()\n'
                '    flags = acf_anim_length(33)\n    master_flags = 4 | amf_play\n'
                'class a_action(Action):\n    animations = [clip]\n')
            (root / 'src/scripts/main.py').write_text(
                'from interlay.script import Script\nfrom interlay.ops import agent_set_animation\n'
                'from animations.groups import z_action\nclass script_main(Script):\n'
                '    def run(self):\n        agent_set_animation(0, z_action)\n')
            self.build(root)
            records = json.loads((root / 'ir0/animations.json').read_text())['records']
            self.assertEqual([(r['name'], r['id']) for r in records], [('a_action', 0), ('z_action', 1)])
            self.assertEqual([r['start_frame'] for r in records[1]['animations']], [20, 0, 0])
            self.assertEqual(records[1]['flags'], 33 << 24)
            self.assertEqual(records[1]['master_flags'], 4 | 0x2000000)
            self.assertEqual(records[1]['animations'][0]['sound_timing'], 58726)
            self.assertIn(str((25 << 56) | 1), (root / 'output/scripts.txt').read_text())

    def test_bad_sequence_and_group_metadata_leave_all_ir_unchanged(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'src/animations').mkdir(parents=True)
            source = root / 'src/animations/definitions.py'
            prefix = ('from interlay.animations import Action, Animation\n'
                      'class clip(Animation):\n    resource = "human"\n')
            suffix = 'class action(Action):\n    animations = [clip]\n'
            source.write_text(prefix + suffix)
            self.build(root)
            previous = {p: p.read_bytes() for p in (root / 'ir0').glob('*.json')}
            cases = [prefix + '    ' + field + '\n' + suffix for field in (
                'duration = float("nan")', 'duration = True', 'ragdoll_delay = "inf"',
                'resource = "bad name"', 'start_frame = 1.0', 'sound_timing = True',
                'displacement = (0, 0)', 'displacement = (0, 0, float("inf"))',
            )]
            cases += [prefix + suffix + '    ' + field + '\n' for field in (
                'id = 3', 'flags = True', 'master_flags = 1.0',
                'animations = ["human"]', 'animations = [Animation()]', 'animations = clip',
            )]
            for case in cases:
                source.write_text(case)
                for cache in (root / 'src/animations/__pycache__').glob('*.pyc'):
                    cache.unlink()
                with self.subTest(case=case), contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                    ProjectCompiler().compile_directory(root / 'src', root / 'ir0')
                self.assertEqual({p: p.read_bytes() for p in (root / 'ir0').glob('*.json')}, previous)

    def test_parser_rejects_counts_duplicates_nonfinite_numbers_truncation_and_trailing_data(self):
        for content in ('', '-1\n', 'actionsfile version 1\n0\n', '1\na 0 0 -1\n',
                        '2\na 0 0 0\na 0 0 0\n', '1\na 0 0 1\n1 human 0\n',
                        ORIGINAL.replace('1e+0', 'nan', 1), ORIGINAL + 'extra\n'):
            with self.subTest(content=content), self.assertRaises(ValueError):
                parse_document(content)
        self.assertEqual(AnimationsCompiler().compile(parse_document('0\n')), '0\n')
        document = parse_document(ORIGINAL)
        document.records[0]['animations'][0]['displacement'] = [0]
        with self.assertRaises(ValueError):
            AnimationsCompiler().compile(document)

    def test_alphabetical_groups_preserve_action_ids_and_repeated_sequences(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'ir0').mkdir()
            names = [f'b_{259 - index:03d}' for index in range(260)]
            content = '260\n' + ''.join(f'{name} 0 0 2\n{SEQUENCE}\n{SEQUENCE}\n' for name in names)
            document = parse_document(content)
            (root / 'ir0/animations.json').write_text(document.to_json())
            with contextlib.redirect_stdout(io.StringIO()):
                transpile_module(root / 'ir0', root / 'src')
            files = sorted((root / 'src/animations').glob('animations_*.py'))
            self.assertEqual([p.name for p in files], ['animations_b_01.py', 'animations_b_02.py'])
            for file in files:
                nodes = ast.parse(file.read_text()).body
                actions = [n.name for n in nodes if isinstance(n, ast.ClassDef) and any(isinstance(b, ast.Name) and b.id == 'Action' for b in n.bases)]
                self.assertEqual(len(actions), 130)
                self.assertEqual(actions, sorted(actions))
            self.build(root, 'fresh_ir')
            self.assertEqual((root / 'output/actions.txt').read_text().split(), content.split())
