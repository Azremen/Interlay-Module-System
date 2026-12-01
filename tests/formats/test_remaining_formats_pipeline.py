"""Authored and malformed parties, scenes, particles, skins, and map geometry."""

import ast
import contextlib
import importlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.catalog import ALL_FORMATS, load_handler
from src.compiler.module import export_module
from src.compiler.source import ProjectCompiler
from src.decompiler.module import ModuleDecompiler
from src.transpiler.module import transpile_module


KINDS = ('parties', 'scenes', 'particle_systems', 'skins', 'map')


class RemainingFormatTests(unittest.TestCase):
    def build(self, root, ir='ir0', output='output'):
        with contextlib.redirect_stdout(io.StringIO()):
            ProjectCompiler().compile_directory(root / 'src', root / ir)
            export_module(str(root / ir), str(root / output))

    def test_authored_nested_records_macros_and_named_links(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            declarations = {
                'factions': 'from interlay.factions import Faction\nclass blue(Faction):\n    pass\n',
                'troops': 'from interlay.troops import Troop\nclass unit(Troop):\n    pass\n',
                'sounds': 'from interlay.sounds import Sound\nclass voice(Sound):\n    pass\n',
                'particle_systems': 'from interlay.particle_systems import ParticleSystem\n'
                    'from interlay.header_particle_systems import psf_billboard_drop\nclass dust(ParticleSystem):\n'
                    '    flags = psf_billboard_drop\n    mesh = "dust_mesh"\n    number = 3\n'
                    '    alpha = ((0, 0), (1, 0.5))\n    emit_velocity = (0, 0, -1)\n',
                'parties': 'from interlay.parties import Party, PartyStack\nfrom interlay.refs import party\n'
                    'from factions.definitions import blue\nfrom troops.definitions import unit\n'
                    'class patrol(Party):\n    faction = blue\n    position = (1, 2)\n'
                    '    current_position = (3, 4)\n    current_personality = 7\n'
                    '    ai_target = party["patrol"]\n    direction = 90\n'
                    '    stacks = [PartyStack(unit, count=4, wounded=1)]\n',
                'scenes': 'from interlay.scenes import Scene\nfrom troops.definitions import unit\n'
                    'class second(Scene):\n    id = 1\n'
                    'class first(Scene):\n    passages = ["", "exit", second]\n    chest_troops = [unit, unit]\n',
                'skins': 'from interlay.skins import Skin, FaceKey, FaceTexture, SkinVoice, FaceConstraint\n'
                    'from interlay.header_skins import voice_die\nfrom sounds.definitions import voice\n'
                    'from particle_systems.definitions import dust\nclass human(Skin):\n'
                    '    face_keys = [FaceKey(20, text="Chin Size", min_value=-0.5)]\n'
                    '    hair_meshes = ["hair", "hair"]\n'
                    '    face_textures = [FaceTexture("face", 0xffaa00, ("hair",), (0x123456, 0xabcdef))]\n'
                    '    voices = [SkinVoice(voice_die, voice), SkinVoice(99, "snd_unknown")]\n'
                    '    blood_1 = dust\n    blood_2 = dust\n'
                    '    constraints = [FaceConstraint(1, -1, ((1, 0), (-1, 1)))]\n',
                'map': 'from interlay.map import MapGeometry, MapFace\nclass world(MapGeometry):\n'
                    '    vertices = [(x, y, 0) for y in range(2) for x in range(2)]\n'
                    '    faces = [MapFace(15, 7, (0, 1, 3, 2))]\n',
                'scripts': 'from interlay.script import Script\nfrom interlay.ops import assign\nfrom interlay.vars import reg\n'
                    'from parties.definitions import patrol\nfrom scenes.definitions import second\n'
                    'from particle_systems.definitions import dust\nclass script_main(Script):\n'
                    '    def run(self):\n        for entity in (patrol, second, dust):\n            assign(reg.r0, entity)\n',
            }
            for kind, code in declarations.items():
                (root / 'src' / kind).mkdir(parents=True)
                (root / 'src' / kind / 'definitions.py').write_text(code)
            self.build(root)
            party = json.loads((root / 'ir0/parties.json').read_text())['records'][0]
            self.assertEqual(party['direction_radians'], '1.570796')
            self.assertEqual(party['current_position'], ['3.000000', '4.000000'])
            self.assertEqual(party['current_personality'], 7)
            skin = json.loads((root / 'ir0/skins.json').read_text())['records'][0]
            self.assertEqual(skin['face_keys'][0]['localization'], 'chin_size')
            self.assertEqual(skin['voices'][0]['sound'], {'type': 'sound', 'id': 'voice'})
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(root / 'output')).decompile(str(root / 'imported'))
                transpile_module(root / 'imported', root / 'generated')
                ProjectCompiler().compile_directory(root / 'generated', root / 'fresh')
                export_module(str(root / 'fresh'), str(root / 'fresh_output'))
            for path in (root / 'output').glob('*.txt'):
                self.assertEqual(path.read_text().split(), (root / 'fresh_output' / path.name).read_text().split(), path.name)
            scene_source = '\n'.join(p.read_text() for p in (root / 'generated/scenes').glob('*.py'))
            self.assertIn("passages = ['', 'exit', scene['second']]", scene_source)
            for kind in KINDS:
                for path in (root / 'generated' / kind).glob('*.py'):
                    imports = [(node.level, node.module) for node in ast.parse(path.read_text()).body if isinstance(node, ast.ImportFrom)]
                    self.assertEqual(len(imports), len(set(imports)), path)

    def test_failed_source_keeps_every_canonical_document_unchanged(self):
        invalid = {
            'parties': ['flags = 1', 'icon = 256', 'stacks = [PartyStack(0, count=1, wounded=2)]',
                        'stacks = [PartyStack(troop["missing"])]', 'position = (1,)', 'direction = True'],
            'scenes': ['passages = [scene["missing"]]', 'chest_troops = [troop["missing"]]',
                       'min_pos = (0, 0, 0)', 'terrain_code = ""', 'flags = True'],
            'particle_systems': ['alpha = [(0, 1)]', 'emit_box = (0, 0)', 'number = -1',
                                 'life = "nan"', 'number = True', 'scale = [(0, 0), (1, True)]'],
            'skins': ['face_keys = [FaceKey(0, localization="")]', 'hair_meshes = [""]',
                      'face_textures = [FaceTexture("face", hair_colors=(True,))]',
                      'voices = [SkinVoice(0, sound[99])]', 'blood_1 = particle["missing"]',
                      'constraints = [FaceConstraint(1, -1, ((1,),))]'],
            'map': ['vertices = [(0, 0)]', 'vertices = [(0, 0, "inf")]',
                    'faces = [MapFace(0, 0, (0, 1, 2))]', 'faces = [MapFace(0, 0, None)]',
                    'vertices = [(0, 0, 0)]\n    faces = [MapFace(0, False, (0, 0, 0))]'],
        }
        extra_imports = {'parties': ', PartyStack', 'skins': ', FaceKey, FaceTexture, SkinVoice, FaceConstraint', 'map': ', MapFace'}
        for kind, cases in invalid.items():
            with tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                path = root / 'src' / kind / 'definitions.py'
                path.parent.mkdir(parents=True)
                base = (f'from interlay.{kind} import {ALL_FORMATS[kind].class_name}{extra_imports.get(kind, "")}\n'
                        'from interlay.refs import scene, troop, sound, particle\n'
                        f'class unit({ALL_FORMATS[kind].class_name}):\n    pass\n')
                path.write_text(base)
                self.build(root)
                before = {p.name: p.read_bytes() for p in (root / 'ir0').glob('*.json')}
                for case in cases:
                    path.write_text(base + '    ' + case + '\n')
                    for cache in path.parent.glob('__pycache__/*.pyc'):
                        cache.unlink()
                    with self.subTest(kind=kind, case=case), contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                        ProjectCompiler().compile_directory(root / 'src', root / 'ir0')
                    self.assertEqual({p.name: p.read_bytes() for p in (root / 'ir0').glob('*.json')}, before)

    def test_parsers_reject_bad_counts_truncation_and_trailing_data(self):
        # Build minimal valid tables through each codec, then corrupt their streams.
        for kind in KINDS:
            with tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                path = root / 'src' / kind / 'definitions.py'
                path.parent.mkdir(parents=True)
                cls = ALL_FORMATS[kind].class_name
                path.write_text(f'from interlay.{kind} import {cls}\nclass unit({cls}):\n    pass\n')
                self.build(root)
                text = (root / 'output' / ALL_FORMATS[kind].filename).read_text()
                parser = load_handler(ALL_FORMATS[kind].decompiler)()
                lines = text.splitlines()
                count_index = 0 if kind == 'map' else 1
                negative = lines[:]
                negative[count_index] = '-1'
                cases = [text + 'extra', '\n'.join(negative), ' '.join(text.split()[:-1])]
                if kind != 'map':
                    cases.append(text.replace('version 1', 'version 999', 1))
                for bad in cases:
                    with self.subTest(kind=kind, bad=bad[:30]), self.assertRaises(ValueError):
                        parser.parse(bad)
        from src.decompiler.map import MapDecompiler
        for bad in ('1\n0 0 0\n1\n0 0 2 0 0\n', '1\n0 0 0\n1\n0 0 3 0 0 1\n'):
            with self.assertRaises(ValueError):
                MapDecompiler().parse(bad)

    def test_wse2_extended_skins_roundtrip(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            directory = root / 'src' / 'skins'
            directory.mkdir(parents=True)
            (directory / 'definitions.py').write_text('from interlay.skins import Skin\n' + ''.join(
                f'class skin_{i}(Skin):\n    id = {i}\n' for i in range(17)))
            self.build(root)
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(root / 'output')).decompile(str(root / 'imported'))
                transpile_module(root / 'imported', root / 'generated')
                ProjectCompiler().compile_directory(root / 'generated', root / 'fresh')
                export_module(str(root / 'fresh'), str(root / 'fresh_output'))
            expected = (root / 'output/skins.txt').read_text().split()
            self.assertEqual(expected[3], '17')
            self.assertEqual(expected, (root / 'fresh_output/skins.txt').read_text().split())

    def test_geometry_slot_limit_fails_before_publication(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            directory = root / 'src' / 'map'
            directory.mkdir(parents=True)
            cls = ALL_FORMATS['map'].class_name
            (directory / 'definitions.py').write_text(f'from interlay.map import {cls}\n' + ''.join(
                f'class entry_{i}({cls}):\n    pass\n' for i in range(2)))
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                ProjectCompiler().compile_directory(root / 'src', root / 'ir0')
            self.assertFalse((root / 'ir0').exists())
