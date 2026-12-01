"""Scene-prop metadata, original flags, macros, linking, and exact round trips."""

import contextlib
import ast
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.compiler.module import export_module
from src.compiler.source import ProjectCompiler
from src.decompiler.module import ModuleDecompiler
from src.decompiler.scene_props import ScenePropsDecompiler
from src.decompiler.symbols import ModuleLookup
from src.interlay.scene_props import get_spr_hit_points, sokf_weapon_knock_back_collision
from src.ir0 import ModuleDocument
from src.transpiler.module import transpile_module
from src.transpiler.scene_props import ScenePropsTranspiler, format_flags


REPO = Path(__file__).resolve().parents[2]
OPCODES = REPO / 'src/data/opcodes.json'


class ScenePropTests(unittest.TestCase):
    def test_wse2_knockback_flag_overlap_does_not_change_use_time_rendering(self):
        flags, imports = format_flags(sokf_weapon_knock_back_collision)
        self.assertEqual(flags, 'spr_use_time(1)')
        self.assertEqual(imports, {'spr_use_time'})

    def build(self, root):
        with contextlib.redirect_stdout(io.StringIO()):
            ProjectCompiler(str(OPCODES)).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(root / 'ir0/scripts.json')).parent, scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
            export_module(str(root / 'ir0'), str(root / 'output'))

    def test_full_roundtrip_shared_repeated_handlers_resources_and_header_override(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            shared = f'-40.000000 2 1 1 {13 << 56} 2133 2 {2 << 56} {(15 << 56) | 1}'
            local = '-44.000000 1 2133 2 72057594037927936 42'
            other = '-44.000000 1 2133 2 72057594037927936 43'
            flags = (1 << 50) | (3 << 28) | (7 << 20) | 0x02008000 | 5
            originals = {
                'strings.txt': 'stringsfile version 1\n0\n', 'quick_strings.txt': '0\n',
                'variables.txt': 'g_prop\n',
                'scripts.txt': f'scriptsfile version 1\n1\nhelper -1\n1 2133 2 {1 << 56} {(15 << 56) | 2}\n',
                'scene_props.txt': f'scene_propsfile version 1\n3\nspr_z_last {flags} {get_spr_hit_points(flags)} door_mesh bo_door 3\n'
                    + shared + '\n' + local + '\n' + shared + '\n'
                    'spr_for 0 99 0 0 1\n' + shared + '\n'
                    'spr_common 0 0 package bobaggage 2\n' + other + '\n' + shared + '\n',
            }
            for name, value in originals.items():
                (module / name).write_text(value)
            ir = root / 'ir0'
            with contextlib.redirect_stdout(io.StringIO()):
                result = ModuleDecompiler(str(module)).decompile(str(ir))
                transpile_module(Path(str(ir / 'scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(ir / 'scripts.json')).name)
            self.assertEqual(result.scene_props_count, 3)
            owner = (root / 'src/scene_props/z_last.py').read_text()
            common = (root / 'src/scene_props/common_triggers.py').read_text()
            self.assertEqual(common.count('class common_trigger_'), 1)
            self.assertIn('g.prop', common)
            self.assertIn("scene_prop['for']", common)
            self.assertEqual(owner.count('        common_trigger_1,'), 2)
            self.assertIn('sokf_static_movement', owner)
            self.assertIn('spr_use_time(3)', owner)
            self.assertIn('0x4000000000000', owner)
            self.assertIn('class z_last_trigger_2(SimpleTrigger)', owner)
            self.assertIn('class common_trigger_1_local(SimpleTrigger)', (root / 'src/scene_props/common.py').read_text())
            self.assertIn('header_hit_points = 99', (root / 'src/scene_props/prop_for.py').read_text())
            self.assertFalse((root / 'src/triggers').exists())
            self.build(root)
            for name, expected in originals.items():
                self.assertEqual((root / 'output' / name).read_text().split(), expected.split(), name)
            data = json.loads((ir / 'scene_props.json').read_text())
            self.assertEqual([(r['id'], r['name']) for r in data['records']], [(0, 'z_last'), (1, 'for'), (2, 'common')])
            self.assertEqual(data['records'][1]['mesh'], '0')
            self.assertEqual(json.loads((ir / 'texts.json').read_text())['entries'], [])

    def test_authored_macro_instances_capture_each_call_and_link_owner_classes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ['scripts', 'scene_props', 'mission_templates', 'presentations']:
                (root / 'src' / name).mkdir(parents=True)
            (root / 'src/scene_props/macros.py').write_text(
                'from interlay.triggers import SimpleTrigger, ti_on_scene_prop_init, ti_on_scene_prop_use\n'
                'from interlay.ops import store_trigger_param_1, store_trigger_param_2, scene_prop_set_hit_points, call_script\n'
                'from interlay.vars import l\nfrom scripts.helper import script_helper\n'
                'def spr_rotate_door_triggers(hit_points=1000, left=0):\n'
                '    def initialize():\n        store_trigger_param_1(l.instance_id)\n'
                '        scene_prop_set_hit_points(l.instance_id, hit_points)\n'
                '    def use():\n        store_trigger_param_1(l.agent_id)\n'
                '        store_trigger_param_2(l.instance_id)\n'
                '        call_script(script_helper, l.agent_id, l.instance_id, left)\n'
                '    return [SimpleTrigger(check=ti_on_scene_prop_init, run=initialize),\n'
                '            SimpleTrigger(check=ti_on_scene_prop_use, run=use)]\n'
            )
            (root / 'src/scene_props/doors.py').write_text(
                'from interlay.scene_props import SceneProp, sokf_static_movement, sokf_destructible, spr_use_time\n'
                'from .macros import spr_rotate_door_triggers\n'
                'class z_last(SceneProp):\n    id = 1\n'
                '    flags = sokf_static_movement | sokf_destructible | spr_use_time(1)\n'
                '    mesh = "pw_door_d"\n    physics = "bo_pw_door_d"\n'
                '    triggers = spr_rotate_door_triggers(hit_points=5000)\n'
                'class a_first(SceneProp):\n    triggers = spr_rotate_door_triggers(hit_points=7000, left=1)\n'
            )
            (root / 'src/scripts/helper.py').write_text('from interlay.script import Script\nclass script_helper(Script):\n    pass\n')
            (root / 'src/scripts/use_prop.py').write_text(
                'from interlay.script import Script\nfrom interlay.ops import assign\nfrom interlay.vars import reg\n'
                'from scene_props.doors import z_last\nclass script_use_prop(Script):\n'
                '    def run(self):\n        assign(reg.r0, z_last)\n'
            )
            for package, base, shape in [('mission_templates', 'MissionTemplate', 'Trigger'), ('presentations', 'Presentation', 'SimpleTrigger')]:
                (root / 'src' / package / 'owner.py').write_text(
                    f'from interlay.{package} import {base}\nfrom interlay.triggers import {shape}\n'
                    'from interlay.ops import assign\nfrom interlay.vars import reg\n'
                    'from scene_props.doors import a_first\n'
                    f'class handler({shape}):\n    check = 0\n'
                    '    def run(self):\n        assign(reg.r0, a_first)\n'
                    f'class owner({base}):\n    background_mesh = 0\n    triggers = [handler]\n'
                )
            self.build(root)
            data = json.loads((root / 'ir0/scene_props.json').read_text())
            self.assertEqual([(r['name'], r['id']) for r in data['records']], [('a_first', 0), ('z_last', 1)])
            for record, expected_hp, expected_left in zip(data['records'], [7000, 5000], [1, 0]):
                initialize, use = record['triggers']
                self.assertEqual(initialize['operations'][1]['params'][1]['index'], expected_hp)
                self.assertEqual(initialize['operations'][0]['params'][0]['index'], 0)
                self.assertEqual(use['operations'][-1]['params'][-1]['index'], expected_left)
                self.assertEqual(use['operations'][-1]['params'][0], {'type': 'script', 'id': 'helper'})
            self.assertIn(str((15 << 56) | 1), (root / 'output/scripts.txt').read_text())
            for kind in ['mission_templates', 'presentations']:
                self.assertIn(str(15 << 56), (root / 'output' / f'{kind}.txt').read_text())
            self.assertEqual(json.loads((root / 'ir0/texts.json').read_text())['entries'], [])

    def test_bad_metadata_trigger_shape_and_reference_leave_canonical_ir_unchanged(self):
        fields = ['flags = True', 'mesh = 0', 'physics = "has spaces"', 'header_hit_points = False',
                  'triggers = [Trigger(check=1)]', 'triggers = [SimpleTrigger(check=1, run=unknown)]']
        for field in fields:
            with self.subTest(field=field), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                (root / 'src/scripts').mkdir(parents=True)
                (root / 'src/scene_props').mkdir()
                source = root / 'src/scene_props/prop.py'
                base = ('from interlay.scene_props import SceneProp\nfrom interlay.triggers import Trigger, SimpleTrigger\n'
                        'from interlay.ops import assign\nfrom interlay.vars import reg\nfrom interlay.refs import scene_prop\n'
                        'def unknown():\n    assign(reg.r0, scene_prop["missing"])\n'
                        'class prop(SceneProp):\n    pass\n')
                source.write_text(base)
                self.build(root)
                previous = {p: p.read_bytes() for p in (root / 'ir0').glob('*.json')}
                source.write_text(base + '    ' + field + '\n')
                with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                    ProjectCompiler(str(OPCODES)).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(root / 'ir0/scripts.json')).parent, scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
                for path, content in previous.items():
                    self.assertEqual(path.read_bytes(), content)

    def test_parser_rejects_invalid_headers_counts_names_and_truncated_blocks(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'strings.txt').write_text('stringsfile version 1\n0\n')
            (root / 'quick_strings.txt').write_text('0\n')
            parser = ScenePropsDecompiler(ModuleLookup(str(root)))
            for content in [
                'bad version 1\n0\n', 'scene_propsfile version 1\n-1\n',
                'scene_propsfile version 1\n1\n', 'scene_propsfile version 1\n1\nspr_a 0\n',
                'scene_propsfile version 1\n1\nspr_a 0 0 mesh physics -1\n',
                'scene_propsfile version 1\n1\nspr_a 0 0 mesh physics 1\n-40 1 2133 2 0\n',
                'scene_propsfile version 1\n2\nspr_a 0 0 0 0 0\nspr_a 0 0 0 0 0\n',
                'scene_propsfile version 1\n1\nspr_a 0 0 0 0 0\nextra\n',
            ]:
                with self.subTest(content=content), self.assertRaises(ValueError):
                    parser.parse(content, [])

    def test_source_names_avoid_import_collisions_and_windows_filename_collisions(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            names = ['assign', 'con', 'common_triggers', 'Alpha', 'alpha']
            (module / 'strings.txt').write_text('stringsfile version 1\n0\n')
            (module / 'quick_strings.txt').write_text('0\n')
            (module / 'scripts.txt').write_text('scriptsfile version 1\n0\n')
            content = 'scene_propsfile version 1\n5\n' + ''.join(
                f'spr_{name} 0 0 0 0 1\n-40.000000 1 2133 2 72057594037927936 {i}\n'
                for i, name in enumerate(names))
            (module / 'scene_props.txt').write_text(content)
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(module)).decompile(str(root / 'ir0'))
                transpile_module(Path(str(root / 'ir0/scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
            self.build(root)
            self.assertEqual((root / 'output/scene_props.txt').read_text().split(), content.split())
            self.assertTrue((root / 'src/scene_props/con_prop.py').exists())
            self.assertTrue((root / 'src/scene_props/alpha_prop.py').exists())

    def test_plain_props_group_alphabetically_near_target_while_ids_preserve_table_order(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            names = [f'{letter}_{i:03d}' for letter, count in [('a', 50), ('b', 300), ('c', 90), ('d', 70)]
                     for i in range(count)][::-1]
            (module / 'strings.txt').write_text('stringsfile version 1\n0\n')
            (module / 'quick_strings.txt').write_text('0\n')
            (module / 'scripts.txt').write_text('scriptsfile version 1\n0\n')
            original = f'scene_propsfile version 1\n{len(names)}\n' + ''.join(
                f'spr_{name} 0 0 0 0 0\n' for name in names)
            (module / 'scene_props.txt').write_text(original)
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(module)).decompile(str(root / 'ir0'))
                transpile_module(Path(str(root / 'ir0/scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
            directory = root / 'src/scene_props'
            files = sorted(directory.glob('props_*.py'))
            self.assertEqual([p.name for p in files], ['props_a.py', 'props_b_01.py', 'props_b_02.py', 'props_c_d.py'])
            sizes = []
            for path in files:
                classes = [node.name for node in ast.parse(path.read_text()).body if isinstance(node, ast.ClassDef)]
                sizes.append(len(classes))
                self.assertEqual(classes, sorted(classes, key=str.casefold))
            self.assertEqual(sizes, [50, 150, 150, 160])
            self.build(root)
            self.assertEqual((root / 'output/scene_props.txt').read_text().split(), original.split())

    def test_regrouping_removes_only_unchanged_generated_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            ir = root / 'scene_props.json'
            record = {'id': 0, 'name': 'apple', 'flags': 0, 'hit_points': 0,
                      'mesh': '0', 'physics': '0', 'triggers': []}
            def write_ir():
                ir.write_text(ModuleDocument('scene_props', 'scene_props.txt', 1,
                                            'scene_propsfile version 1', [record]).to_json())
            write_ir()
            transpiler = ScenePropsTranspiler(str(root / 'src'))
            with contextlib.redirect_stdout(io.StringIO()):
                transpiler.transpile_document(ir)
            directory = root / 'src/scene_props'
            authored = directory / 'macros.py'
            authored.write_text('def helper():\n    return []\n')
            record['triggers'] = [{'shape': 'simple', 'check': -40, 'operations': []}]
            write_ir()
            with contextlib.redirect_stdout(io.StringIO()):
                transpiler.transpile_document(ir)
            self.assertFalse((directory / 'props_a.py').exists())
            self.assertTrue((directory / 'apple.py').exists())
            edited = (directory / 'apple.py').read_text() + '\n# Authored change\n'
            (directory / 'apple.py').write_text(edited)
            record['triggers'] = []
            write_ir()
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaisesRegex(ValueError, 'contains edits'):
                transpiler.transpile_document(ir)
            self.assertEqual((directory / 'apple.py').read_text(), edited)
            self.assertEqual(authored.read_text(), 'def helper():\n    return []\n')


if __name__ == '__main__':
    unittest.main()
