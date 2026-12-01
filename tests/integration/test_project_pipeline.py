"""Nonempty, module-independent reconstruction of every supported table and geometry."""

import ast
import copy
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.compiler.module import export_module
from src.compiler.operations import OperationEncoder
from src.compiler.source import ProjectCompiler
from src.catalog import ALL_FORMATS as FORMATS, load_handler
from src.decompiler.module import ModuleDecompiler
from src.decompiler.tokens import skip_operations
import importlib
from src.decompiler.dialogues import DialoguesDecompiler
from src.decompiler.symbols import ModuleLookup
from src.decompiler.troops import TroopsDecompiler
from src.ir0 import ModuleDocument
from src.transpiler.module import transpile_module


REPO = Path(__file__).resolve().parents[2]
OPCODES = REPO / 'src/data/opcodes.json'
INLINE_FORMATS = {kind: FORMATS[kind] for kind in ('items', 'map_icons', 'tableau_materials', 'menus', 'dialogues')}


def ops(*commands):
    return ' '.join([str(len(commands)), *(str(value) for command in commands for value in (command[0], len(command) - 1, *command[1:]))])


def item_record(name, triggers):
    return (f'itm_{name} Display_{name} Plural_{name} 2 mesh_a 0 mesh_b {1 << 60} '
            f'{(1 << 44) | 2} {(1 << 63) | 15} 123 {1 << 42} '
            '0.250000 100 1 2 3 4 5 6 7 8 9 10 11\n2 4 0\n'
            + str(len(triggers)) + '\n' + '\n'.join(triggers) + '\n')


def originals():
    shared = '-50.000000 ' + ops((1, 13 << 56), (2133, 1 << 56, (4 << 56) | 1))
    icon_shared = '-70.000000 ' + ops((2133, 1 << 56, (18 << 56) | 1))
    lines = {
        'strings.txt': 'stringsfile version 1\n1\nstr_notice Message\n',
        'quick_strings.txt': '0\n',
        'scripts.txt': 'scriptsfile version 1\n1\nhelper -1\n' + ops((2133, 1 << 56, (4 << 56) | 1),
            (2133, (1 << 56) | 1, (12 << 56) | 1), (2133, (1 << 56) | 2, (24 << 56) | 1)) + '\n',
        'item_kinds1.txt': 'itemsfile version 3\n2\n' + item_record('z_item', [shared, shared]) + item_record('a_item', [shared]),
        'map_icons.txt': 'map_icons_file version 1\n2\n'
            'z_icon 1099511627777 icon_mesh 1e-1 7 0 -2.500000 3E+0 1\n' + icon_shared + '\n'
            'a_icon 0 other_mesh 1.000000 0 0.000000 0 0 1\n' + icon_shared + '\n',
        'tableau_materials.txt': '2\n'
            'tab_z_tableau 1099511627776 texture 128 256 -10 -20 30 40 ' + ops((1, 13 << 56), (2133, 1 << 56, 4 << 56)) + '\n'
            'tab_a_tableau 0 texture_two 16 16 0 0 0 0 0\n',
        'menus.txt': 'menusfile version 1\n2\n'
            'menu_z_menu 1099511628032 Choose_an_option^Now none ' + ops((2133, 2 << 56, 4 << 56)) + ' 3\n'
            'mno_same ' + ops((31, 1, 1)) + ' First_option ' + ops((1, 13 << 56)) + ' .\n'
            'mno_same 0 Second_option 0 Door_name\n'
            'mno_empty_body ' + ops((1106, 3 << 56)) + ' Third_option 0 .\n'
            'menu_a_menu 0 Empty none 0 0\n',
        'conversation.txt': 'dialogsfile version 2\n3\n'
            'dlga_entry:leave 69631 0 ' + ops((31, 1, 1)) + ' First_line 2 ' + ops((1, 13 << 56)) + ' voice.ogg\n'
            'dlga_entry:leave 4095 0 0 NO_TEXT 2 0 NO_VOICEOVER\n'
            'dlga_leave:entry 2097157 2 ' + ops((1106, 3 << 56)) + ' Last_line 0 0 NO_VOICEOVER\n',
        'dialog_states.txt': 'entry point\nunused state\nleave\n',
    }
    return lines


class RecordsPipelineTests(unittest.TestCase):
    def build(self, root, ir_name='ir0', output_name='output'):
        with contextlib.redirect_stdout(io.StringIO()):
            ProjectCompiler(OPCODES).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(root / ir_name / 'scripts.json')).parent, scripts_filename=Path(str(root / ir_name / 'scripts.json')).name)
            export_module(str(root / ir_name), str(root / output_name))

    def test_all_registered_formats_roundtrip_with_cross_format_links(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            expected = originals()
            linked_ops = ops((1, 13 << 56), (2133, 1 << 56, (5 << 56) | 1),
                             (2133, (1 << 56) | 1, (11 << 56) | 1),
                             (2133, (1 << 56) | 2, (21 << 56) | 1),
                             (2133, (1 << 56) | 3, (20 << 56) | 1),
                             (2133, (1 << 56) | 4, (4 << 56) | 1),
                             (2133, (1 << 56) | 5, (16 << 56) | 1),
                             (2133, (1 << 56) | 6, (25 << 56) | 1),
                             (2133, (1 << 56) | 7, (7 << 56) | 1),
                             (2133, (1 << 56) | 8, (8 << 56) | 1),
                             (2133, (1 << 56) | 9, (23 << 56) | 1),
                             (2133, (1 << 56) | 10, (6 << 56) | 1),
                             (2133, (1 << 56) | 11, (19 << 56) | 1),
                             (2133, (1 << 56) | 12, (9 << 56) | 1),
                             (2133, (1 << 56) | 13, (10 << 56) | 1),
                             (2133, (1 << 56) | 14, (14 << 56) | 1))
            full = '-19.000000 0.000000 0.000000 0 ' + linked_ops
            simple = '-60.000000 ' + linked_ops
            expected['mission_templates.txt'] = 'missionsfile version 1\n2\n' + ''.join(
                f'mst_{name} legacy_header 2 -1\nBattle\n1\n0 16 0 16 1 1 1\n1\n{full}\n'
                for name in ('z_mission', 'a_mission'))
            expected['presentations.txt'] = 'presentationsfile version 1\n2\n' + ''.join(
                f'prsnt_{name} 0 -1 1\n{simple}\n' for name in ('z_panel', 'a_panel'))
            expected['scene_props.txt'] = 'scene_propsfile version 1\n2\n' + ''.join(
                f'spr_{name} 0 5000 mesh physics 1\n{simple}\n' for name in ('z_prop', 'a_prop'))
            inventory = '0 7 ' + '-1 0 ' * 63
            expected['troops.txt'] = 'troopsfile version 2\n2\n' + ''.join(
                f'trp_{name} Unit Units 0 16 0 0 0 1 0\n{inventory}\n'
                '10 11 12 13 14\n20 21 22 23 24 25 26\n0 0 0 0 0 0\n0 0 0 0 0 0 0 0\n'
                for name in ('z_unit', 'a_unit'))
            expected['sounds.txt'] = ('soundsfile version 3\n2\nsame.ogg 16\nsame.ogg 17\n2\n'
                                      'snd_z_sound 1 2 0 0 1 5\nsnd_a_sound 0 0\n')
            expected['actions.txt'] = ('2\nz_action 0 0 2\n1e0 human 20 10 268435458 58726 0 -0.0 0 0.25\n'
                                       '1e0 human 20 10 268435458 58726 0 -0.0 0 0.25\na_action 0 0 0\n')
            expected['quests.txt'] = 'questsfile version 1\n2\nqst_z_quest First 3 First_text\nqst_a_quest Second 0 Second_text\n'
            expected['info_pages.txt'] = 'infopagesfile version 1\n2\nip_z_page First First_text\nip_a_page Second Second_text\n'
            expected['meshes.txt'] = ('2\nmesh_z_mesh 1 resource_a 0 0 0 0 0 0 1 1 1\n'
                                       'mesh_a_mesh 0 resource_b 1e0 0 0 0 0 0 1 1 1\n')
            expected['postfx.txt'] = ('postfx_paramsfile version 1\n2\npfx_z_fx 1 3 ' + '1 2 3 4 ' * 3
                                      + '\npfx_a_fx 0 0 ' + '0 0 0 0 ' * 3 + '\n')
            expected['party_templates.txt'] = ('partytemplatesfile version 1\n2\n'
                'pt_z_template First 257 1 0 7 1 2 4 1 -1 0 1 1 0 -1 -1 -1\n'
                'pt_a_template Second 0 0 -1 0 -1 -1 -1 -1 -1 -1\n')
            expected['music.txt'] = '2\nsame.ogg 512 1536\nsame.ogg 4096 0\n'
            expected['factions.txt'] = ('factionsfile version 1\n2\nfac_z_faction First 1 123\n1e0 -0.0\n1 First_rank\n'
                                        'fac_a_faction Second 0 0\n0.25 0.000000\n0\n')
            expected['skills.txt'] = '2\nskl_z_skill First 17 10 First_text\nskl_a_skill Second 2 15 Second_text\n'
            expected['parties.txt'] = ('partiesfile version 1\n2 2\n' + ''.join(
                f'1 {i} {i} p_{name} Party 257 1 1 1 7 8 1 1 1 1e0 -0.0 2 3 4 5 0.0 1 1 4 2 1\n-0.000000\n'
                for i, name in enumerate(('z_party', 'a_party'))))
            expected['scenes.txt'] = ('scenesfile version 1\n2\n' + ''.join(
                f'scn_{name} Scene 256 none none 0 0 100 100 -1e0 0x123\n3 0 100000 1\n1 1\nouter_mesh\n'
                for name in ('z_scene', 'a_scene')))
            expected['particle_systems.txt'] = ('particle_systemsfile version 1\n2\n' + ''.join(
                f'psys_{name} 258 particle_mesh 2 ' + '1e0 ' * 5 + '0 0 1 1 ' * 5 + '0 0 0 1 2 3 0 -0.0 1\n'
                for name in ('z_particle', 'a_particle')))
            expected['skins.txt'] = ('skins_file version 1\n2\n' + ''.join(
                f'{name} 1 body calf hand head 1 skinkey_face 10 0 -0.0 1e0 Face_key '
                '1 hair 1 beard 1 hair_tex 1 beard_tex 1 face_tex 123 1 1 hair_tex 321 '
                '2 0 snd_z_sound 1 snd_unknown skel 1e0 0 1 1 -0.0 -1 2 1e0 0 -1e0 1\n'
                for name in ('z_skin', 'a_skin')))
            expected['map.txt'] = '4\n0 0 0\n1e0 0 0\n1 1 -0.0\n0 1 0\n1\n15 1 4 0 1 2 3\n'
            for filename, content in expected.items():
                (module / filename).write_text(content)
            with contextlib.redirect_stdout(io.StringIO()):
                result = ModuleDecompiler(str(module)).decompile(str(root / 'ir0'))
                transpile_module(Path(str(root / 'ir0/scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
            self.assertEqual(result.record_counts, {kind: (3 if kind == 'dialogues' else 1 if kind == 'map' else 2) for kind in FORMATS})
            troops = json.loads((root / 'ir0/troops.json').read_text())['records']
            self.assertEqual(troops[0]['inventory'][0]['item'], {'type': 'item', 'id': 'z_item'})
            self.assertEqual(troops[0]['upgrade_troops'][0], {'type': 'troop', 'id': 'a_unit'})
            for kind in ('mission_templates', 'presentations', 'scene_props'):
                self.assertTrue((root / 'src' / kind / 'common_triggers.py').is_file())
            self.build(root)
            self.build(root, 'fresh_ir', 'fresh_output')
            for directory in ('output', 'fresh_output'):
                for filename, content in expected.items():
                    self.assertEqual((root / directory / filename).read_text().split(), content.split(), (directory, filename))
            # The common exporter also works directly, with maps supplied independently
            # of the operation encoder's own loaded tables.
            document = ModuleDocument.from_dict(json.loads((root / 'ir0/troops.json').read_text()))
            encoded = load_handler(FORMATS['troops'].compiler)(OperationEncoder(),
                {'item': {'z_item': 0, 'a_item': 1}, 'faction': {'z_faction': 0, 'a_faction': 1}}).compile(document)
            self.assertEqual(encoded.split(), expected['troops.txt'].split())

    def test_registered_adapters_preserve_absent_packages_and_clear_empty_packages(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'src/scripts').mkdir(parents=True)
            (root / 'src/scripts/main.py').write_text(
                'from interlay.script import Script\nclass script_main(Script):\n    pass\n')
            adapters = {kind: spec for kind, spec in FORMATS.items() if kind not in INLINE_FORMATS}
            for kind, spec in adapters.items():
                directory = root / 'src' / kind
                directory.mkdir()
                body = {'presentations': 'background_mesh = 0', 'meshes': 'resource = "mesh"',
                        'music': 'filename = "track.ogg"'}.get(kind, 'pass')
                (directory / 'definitions.py').write_text(
                    f'from interlay.{kind} import {spec.class_name}\nclass unit({spec.class_name}):\n    {body}\n')
            self.build(root)
            previous = {kind: (root / 'ir0' / f'{kind}.json').read_bytes() for kind in adapters}
            for kind in adapters:
                (root / 'src' / kind).rename(root / (kind + '_sources'))
            self.build(root)
            for kind, content in previous.items():
                self.assertEqual((root / 'ir0' / f'{kind}.json').read_bytes(), content)
                (root / 'src' / kind).mkdir()
            self.build(root)
            for kind, spec in adapters.items():
                self.assertEqual(json.loads((root / 'ir0' / f'{kind}.json').read_text())['records'], [])
                self.assertEqual((root / 'output' / spec.filename).read_text().split(),
                                 {'troops': 'troopsfile version 2 0', 'mission_templates': 'missionsfile version 1 0', 'presentations': 'presentationsfile version 1 0', 'scene_props': 'scene_propsfile version 1 0', 'sounds': 'soundsfile version 3 0 0', 'animations': '0', 'quests': 'questsfile version 1 0', 'info_pages': 'infopagesfile version 1 0', 'meshes': '0', 'postfx': 'postfx_paramsfile version 1 0', 'party_templates': 'partytemplatesfile version 1 0', 'music': '0', 'factions': 'factionsfile version 1 0', 'skills': '0', 'parties': 'partiesfile version 1 0 0', 'scenes': 'scenesfile version 1 0', 'particle_systems': 'particle_systemsfile version 1 0', 'skins': 'skins_file version 1 0', 'map': '0 0'}[kind].split())

    def test_full_nonempty_five_format_roundtrip_and_fresh_source_build(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            expected = originals()
            for filename, content in expected.items():
                (module / filename).write_text(content)
            with contextlib.redirect_stdout(io.StringIO()):
                result = ModuleDecompiler(str(module)).decompile(str(root / 'ir0'))
                transpile_module(Path(str(root / 'ir0/scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
            self.assertEqual(result.record_counts, {'items': 2, 'map_icons': 2, 'tableau_materials': 2, 'menus': 2, 'dialogues': 3})
            self.assertIn('class common_trigger_1(SimpleTrigger)', (root / 'src/items/common_triggers.py').read_text())
            self.assertIn('class common_trigger_1(SimpleTrigger)', (root / 'src/map_icons/common_triggers.py').read_text())
            menu_source = '\n'.join(p.read_text() for p in (root / 'src/menus').glob('menus_*.py'))
            self.assertEqual(menu_source.count('(MenuOption):'), 3)
            self.assertIn('def conditions(self):', menu_source)
            self.assertIn('def run(self):', menu_source)
            dialogue_source = '\n'.join(p.read_text() for p in (root / 'src/dialogues').glob('dialogues_*.py'))
            self.assertIn("input_state = 'entry point'", dialogue_source)
            self.assertIn("localization = 'entry:leave'", dialogue_source)
            self.assertEqual(dialogue_source.count("localization = 'entry:leave'"), 2)
            for kind in INLINE_FORMATS:
                self.assertEqual((root / 'src' / kind / '__init__.py').read_text(), '')
                for file in sorted((root / 'src' / kind).glob(f'{kind}_*.py')):
                    labels = []
                    for node in ast.parse(file.read_text()).body:
                        if isinstance(node, ast.ClassDef) and any(isinstance(base, ast.Name) and base.id == FORMATS[kind].class_name for base in node.bases):
                            name_value = next((assign.value for assign in node.body if isinstance(assign, ast.Assign)
                                               and isinstance(assign.targets[0], ast.Name) and assign.targets[0].id == 'name'), None)
                            if name_value is None:
                                name = node.name
                            else:
                                assert isinstance(name_value, ast.Constant) and isinstance(name_value.value, str)
                                name = name_value.value
                            labels.append(name)
                    self.assertEqual(labels, sorted(labels, key=str.casefold))
            self.build(root)
            self.build(root, 'fresh_ir', 'fresh_output')
            for directory in ('output', 'fresh_output'):
                for filename, content in expected.items():
                    self.assertEqual((root / directory / filename).read_text().split(), content.split(), (directory, filename))
            item_ir = json.loads((root / 'ir0/items.json').read_text())['records']
            self.assertEqual([r['name'] for r in item_ir], ['z_item', 'a_item'])
            self.assertEqual([r['id'] for r in item_ir], [0, 1])
            self.assertEqual(len(item_ir[0]['triggers']), 2)

    def test_dialogue_state_names_are_optional_and_raw_states_are_preserved(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            expected = originals()
            del expected['dialog_states.txt']
            expected['conversation.txt'] = 'dialogsfile version 2\n1\ndlga_unknown 4095 923 0 NO_TEXT 1100 0 NO_VOICEOVER\n'
            for filename, content in expected.items():
                (module / filename).write_text(content)
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(module)).decompile(str(root / 'ir0'))
                transpile_module(Path(str(root / 'ir0/scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
            self.build(root)
            self.assertFalse((root / 'output/dialog_states.txt').exists())
            for filename, content in expected.items():
                self.assertEqual((root / 'output' / filename).read_text().split(), content.split())

    def test_authored_sdk_helpers_callbacks_classes_and_cross_format_links(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for package in ('scripts', 'items', 'map_icons', 'tableau_materials', 'menus', 'dialogues', 'troops', 'mission_templates'):
                (root / 'src' / package).mkdir(parents=True)
            sources = {
                'items/weapons.py': '''from interlay.items import Item, ItemMesh, ItemStats
from interlay.header_items import itp_type_one_handed_wpn, itc_longsword, weight, head_armor, abundance
from interlay.triggers import SimpleTrigger, ti_on_init_item
from interlay.ops import assign
from interlay.vars import reg
from interlay.refs import faction
def initialize():
    assign(reg.r0, 99)
class zeta(Item):
    id = 1
    flags = itp_type_one_handed_wpn
    capabilities = itc_longsword
    meshes = [ItemMesh('sword_mesh')]
    stats = weight(1.25) | head_armor(5) | abundance(75)
    factions = [faction[4]]
    triggers = [SimpleTrigger(check=ti_on_init_item, run=initialize)]
class alpha(Item):
    stats = ItemStats(weight='2.500000', abundance=0)
''',
                'troops/units.py': '''from interlay.troops import Troop
from items.weapons import zeta
class first(Troop):
    inventory = [zeta]
class second(Troop):
    pass
''',
                'mission_templates/battle.py': '''from interlay.mission_templates import MissionTemplate, SpawnRecord
from items.weapons import zeta
class battle(MissionTemplate):
    spawn_records = [SpawnRecord(0, items=[zeta])]
''',
                'map_icons/icons.py': '''from interlay.map_icons import MapIcon
from interlay.header_map_icons import mcn_no_shadow
class village(MapIcon):
    flags = mcn_no_shadow
    mesh = 'village_mesh'
    scale = 0.25
    sound = 7
    offset = (1.5, -2, 3)
''',
                'menus/choices.py': '''from interlay.menus import Menu, MenuOption
from interlay.header_game_menus import mnf_enable_hot_keys, menu_text_color
from interlay.ops import display_message, assign, eq
from interlay.vars import reg, l
from map_icons.icons import village
def body():
    for value in range(2):
        assign(l.value, value)
    display_message('Inline option text')
def check():
    eq(reg.r0, 1)
choice = MenuOption(conditions=check, run=body)
choice.name = 'choose'
choice.text = 'Choose this'
class choices(Menu):
    flags = mnf_enable_hot_keys | menu_text_color(0xffddaa)
    text = 'Menu display text'
    options = [choice, choice]
    def run(self):
        assign(reg.r0, village)
''',
                'tableau_materials/drawing.py': '''from interlay.tableau_materials import Tableau
from interlay.ops import assign
from interlay.vars import reg
from menus.choices import choices
class drawing(Tableau):
    material = 'texture'
    width = 128
    height = 128
    def run(self):
        assign(reg.r1, choices)
''',
                'dialogues/lines.py': '''from interlay.dialogues import Dialogue, DialogueState, Speaker
from interlay.header_dialogs import plyr
from interlay.ops import assign, eq
from interlay.vars import reg
from tableau_materials.drawing import drawing
from troops.units import first, second
entry = DialogueState('entry', id=0)
leave = DialogueState('leave', id=1)
class line(Dialogue):
    speaker = Speaker(first, flags=plyr, other_troop=second)
    input_state = 'entry'
    output_state = 'leave'
    text = 'Dialogue display text'
    def conditions(self):
        eq(1, 1)
    def run(self):
        assign(reg.r2, drawing)
''',
            }
            for name, source in sources.items():
                (root / 'src' / name).write_text(source)
            self.build(root)
            items = json.loads((root / 'ir0/items.json').read_text())['records']
            self.assertEqual([(r['id'], r['name']) for r in items], [(0, 'alpha'), (1, 'zeta')])
            self.assertEqual(float(items[1]['stats']['weight']), 1.25)
            self.assertEqual(items[1]['stats']['head_armor'], 5)
            self.assertEqual(items[1]['stats']['abundance'], 75)
            self.assertEqual(items[0]['stats']['abundance'], 0)
            menu = json.loads((root / 'ir0/menus.json').read_text())['records'][0]
            self.assertEqual(len(menu['options']), 2)
            self.assertEqual(menu['options'][0], menu['options'][1])
            self.assertEqual(menu['operations'][0]['params'][1], {'type': 'map_icon', 'id': 'village'})
            dialogue = json.loads((root / 'ir0/dialogues.json').read_text())['records'][0]
            self.assertEqual(dialogue['speaker'], (1 << 20) | (1 << 16))
            self.assertEqual(dialogue['consequences'][0]['params'][1], {'type': 'tableau', 'id': 'drawing'})
            self.assertEqual(dialogue['input_state'], 0)
            troop = json.loads((root / 'ir0/troops.json').read_text())['records'][0]
            self.assertEqual(troop['inventory'][0]['item'], {'type': 'item', 'id': 'zeta'})
            rebuilt_troops = TroopsDecompiler().parse((root / 'output/troops.txt').read_text()).records
            self.assertEqual(rebuilt_troops[0]['inventory'][0]['item'], {'type': 'item', 'index': 1})
            texts = json.loads((root / 'ir0/texts.json').read_text())['entries']
            self.assertEqual([r['value'] for r in texts], ['Inline option text'])

    def test_bad_metadata_or_operation_reference_preserves_every_ir_document(self):
        variants = [
            ('items', 'from interlay.items import Item, ItemStats\nclass bad(Item):\n    stats = ItemStats(weight="nan")\n'),
            ('items', 'from interlay.items import Item\nfrom interlay.triggers import Trigger\nclass bad(Item):\n    triggers = [Trigger(check=1)]\n'),
            ('map_icons', 'from interlay.map_icons import MapIcon\nclass bad(MapIcon):\n    offset = (1, 2)\n'),
            ('tableau_materials', 'from interlay.tableau_materials import Tableau\nclass bad(Tableau):\n    width = True\n'),
            ('menus', 'from interlay.menus import Menu\nclass bad(Menu):\n    options = [42]\n'),
            ('dialogues', 'from interlay.dialogues import Dialogue\nclass bad(Dialogue):\n    input_state = "missing"\n'),
            ('tableau_materials', 'from interlay.tableau_materials import Tableau\nfrom interlay.ops import assign\nfrom interlay.refs import item\nfrom interlay.vars import reg\nclass bad(Tableau):\n    def run(self):\n        assign(reg.r0, item["missing"])\n'),
            ('troops', 'from interlay.troops import Troop\nfrom interlay.refs import item\nclass bad(Troop):\n    inventory = [item["missing"]]\n'),
        ]
        for kind, source in variants:
            with self.subTest(kind=kind, source=source[:80]), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                (root / 'src/scripts').mkdir(parents=True)
                (root / 'src' / kind).mkdir()
                (root / 'src/scripts/empty.py').write_text('from interlay.script import Script\nclass script_empty(Script):\n    pass\n')
                self.build(root)
                previous = {p: p.read_bytes() for p in (root / 'ir0').glob('*.json')}
                (root / 'src' / kind / 'bad.py').write_text(source)
                with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                    ProjectCompiler(OPCODES).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(root / 'ir0/scripts.json')).parent, scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
                for path, content in previous.items():
                    self.assertEqual(path.read_bytes(), content)

    def test_parsers_reject_headers_truncation_negative_counts_and_trailing_data(self):
        valid = originals()
        for kind, spec in INLINE_FORMATS.items():
            content = valid[spec.filename]
            header = content.splitlines()[0].split(' version ')[0] if ' version ' in content.splitlines()[0] else None
            cases = [content + '\nextra\n', content.rsplit(' ', 2)[0] if ' ' in content else '',
                     (f'{header} version {spec.version}\n-1\n' if header else '-1\n')]
            if header:
                cases.append(content.replace(f'version {spec.version}', 'version 999', 1))
            for bad in cases:
                with self.subTest(kind=kind, bad=bad[:80]), self.assertRaises(ValueError):
                    importlib.import_module(FORMATS[kind].decompiler.split(':')[0]).parse_document(bad, skip_operations)

    def test_all_five_source_formats_split_large_letters_and_preserve_ids(self):
        for kind, spec in INLINE_FORMATS.items():
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                (root / 'ir0').mkdir()
                (root / 'src/scripts').mkdir(parents=True)
                (root / 'ir0/scripts.json').write_text('{"version":1,"scripts":[]}')
                template = importlib.import_module(spec.decompiler.split(':')[0]).parse_document(originals()[spec.filename], skip_operations).records[0]
                if 'triggers' in template:
                    template['triggers'] = []
                if 'options' in template:
                    template['options'] = []
                records = []
                for index in range(260):
                    record = copy.deepcopy(template)
                    record.update(name=f'b_{259-index:03d}', id=index)
                    records.append(record)
                document = ModuleDocument(kind, spec.filename, spec.version, '', records)
                path = root / 'ir0' / f'{kind}.json'
                path.write_text(document.to_json())
                expected = load_handler(spec.compiler)(OperationEncoder()).compile(document)
                with contextlib.redirect_stdout(io.StringIO()):
                    load_handler(spec.transpiler)(str(root / 'src')).transpile_document(path)
                files = sorted((root / 'src' / kind).glob(f'{kind}_*.py'))
                self.assertEqual([file.name for file in files], [f'{kind}_b_01.py', f'{kind}_b_02.py'])
                for file in files:
                    classes = [node.name for node in ast.parse(file.read_text()).body if isinstance(node, ast.ClassDef)]
                    self.assertEqual(len(classes), 130)
                    self.assertEqual(classes, sorted(classes))
                self.build(root)
                self.assertEqual((root / 'output' / spec.filename).read_text().split(), expected.split())

    def test_state_sidecar_does_not_skip_blank_positions_or_merge_names(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'strings.txt').write_text('stringsfile version 1\n0\n')
            (root / 'quick_strings.txt').write_text('0\n')
            for names in ('entry\n\nleave\n', 'entry\nentry\n'):
                (root / 'dialog_states.txt').write_text(names)
                with self.subTest(names=names), self.assertRaises(ValueError):
                    DialoguesDecompiler(ModuleLookup(str(root))).parse('dialogsfile version 2\n0\n', [])


if __name__ == '__main__':
    unittest.main()
