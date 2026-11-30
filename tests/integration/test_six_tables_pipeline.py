"""Complete coverage of the six small-table additions, including empty PK tables."""

import ast
import contextlib
import importlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.catalog import ENTITY_FORMATS, load_handler
from src.compiler.module import export_module
from src.compiler.source import ProjectCompiler
from src.decompiler.module import ModuleDecompiler
from src.decompiler.symbols import ModuleLookup
from src.transpiler.module import transpile_module


KINDS = ('quests', 'info_pages', 'meshes', 'postfx', 'party_templates', 'music')
TABLES = {
    'quests.txt': 'questsfile version 1\n2\nqst_z_quest First_title 1099511627779 First_line^Next_line\nqst_Quest Second 0 .\n',
    'info_pages.txt': 'infopagesfile version 1\n2\nip_z_page First_title First_line^Next_line\nip_InfoPage Second .\n',
    'meshes.txt': '2\nmesh_z_mesh 1099511627777 res_name 1e0 -0.0000 0 1E+1 0 0 1 2 3\nmesh_Mesh 0 other_mesh 0 0 0 0 0 0 1 1 1\n',
    'postfx.txt': 'postfx_paramsfile version 1\n2\npfx_z_fx 1099511627777 99 1e0 -0.0 3 4 5 6 7 8 9 10 11 12\npfx_PostFX 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n',
    'party_templates.txt': 'partytemplatesfile version 1\n2\npt_z_party First 1152921504606847233 1 -1 263 1 2 4 1 -1 0 1 1 0 -1 1 0 0 1099511627776 -1\npt_PartyTemplate Second 0 0 0 0 -1 -1 -1 -1 -1 -1\n',
    'music.txt': '2\nsame.ogg 512 1536\nsame.ogg 4096 0\n',
}


class SixTableTests(unittest.TestCase):
    def build(self, root, ir_name='ir0', output_name='output'):
        with contextlib.redirect_stdout(io.StringIO()):
            ProjectCompiler().compile_directory(root / 'src', root / ir_name)
            export_module(str(root / ir_name), str(root / output_name))

    def test_nonempty_batch_full_roundtrip_and_fresh_source_build(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'input').mkdir()
            expected = {**TABLES, 'strings.txt': 'stringsfile version 1\n0\n', 'quick_strings.txt': '0\n',
                        'scripts.txt': 'scriptsfile version 1\n1\nmain -1\n4 '
                        + ' '.join(f'2133 2 {(1 << 56) | i} {(tag << 56) | 1}' for i, tag in enumerate((7, 8, 20, 23))) + '\n'}
            for filename, value in expected.items():
                (root / 'input' / filename).write_text(value, encoding='utf-8')
            with contextlib.redirect_stdout(io.StringIO()):
                result = ModuleDecompiler(str(root / 'input')).decompile(str(root / 'ir0'))
                transpile_module(root / 'ir0', root / 'src')
            self.assertEqual(result.record_counts, {kind: 2 for kind in KINDS})
            for kind in KINDS:
                self.assertEqual((root / 'src' / kind / '__init__.py').read_text(), '')
            party_source = '\n'.join(p.read_text() for p in (root / 'src/party_templates').glob('*.py'))
            self.assertIn('TroopStack(', party_source)
            self.assertIn('None,', party_source)
            music_source = '\n'.join(p.read_text() for p in (root / 'src/music').glob('*.py'))
            self.assertIn('continuation_mask = 0', music_source)
            self.build(root)
            self.build(root, 'fresh_ir', 'fresh_output')
            for output in ('output', 'fresh_output'):
                for filename, value in expected.items():
                    self.assertEqual((root / output / filename).read_text(encoding='utf-8').split(), value.split(), filename)
            self.assertEqual(json.loads((root / 'fresh_ir/texts.json').read_text())['entries'], [])

    def test_authored_sdk_fields_and_named_cross_format_metadata(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / 'src'
            for kind in (*KINDS, 'scripts', 'troops', 'map_icons', 'menus', 'presentations'):
                (source / kind).mkdir(parents=True)
            declarations = {
                'meshes': 'from interlay.meshes import Mesh\nclass surface(Mesh):\n    resource = "res_name"\n    scale = (1, 2, 3)\n',
                'quests': 'from interlay.quests import Quest\nfrom interlay.header_quests import qf_show_progression\nclass task(Quest):\n    flags = qf_show_progression\n    description = "A quest"\n',
                'info_pages': 'from interlay.info_pages import InfoPage\nclass page(InfoPage):\n    text = "Some information"\n',
                'postfx': 'from interlay.postfx import PostFX\nfrom interlay.header_postfx import fxf_highhdr\nclass effect(PostFX):\n    flags = fxf_highhdr\n    params1 = (1, 2, 3, 4)\n',
                'music': 'from interlay.music import Track\nfrom interlay.header_music import mtf_sit_town, mtf_sit_travel\nclass song(Track):\n    filename = "song.ogg"\n    flags = mtf_sit_town\n    continue_flags = mtf_sit_travel\n',
                'troops': 'from interlay.troops import Troop\nclass recruit(Troop):\n    pass\n',
                'map_icons': 'from interlay.map_icons import MapIcon\nclass marker(MapIcon):\n    mesh = "icon_mesh"\n',
                'menus': 'from interlay.menus import Menu\nclass encounter(Menu):\n    pass\n',
                'party_templates': 'from interlay.party_templates import PartyTemplate, TroopStack\n'
                    'from interlay.header_parties import pf_disabled, carries_gold, pmf_is_prisoner, merchant_personality\n'
                    'from troops.definitions import recruit\nfrom map_icons.definitions import marker\nfrom menus.definitions import encounter\n'
                    'class patrol(PartyTemplate):\n    icon = marker\n    flags = pf_disabled | carries_gold(1400)\n'
                    '    menu = encounter\n    faction = -1\n    personality = merchant_personality\n'
                    '    stacks = [TroopStack(recruit, 2, 4, pmf_is_prisoner), None, TroopStack(recruit)]\n',
                'presentations': 'from interlay.presentations import Presentation\nfrom meshes.definitions import surface\nclass view(Presentation):\n    background_mesh = surface\n',
                'scripts': 'from interlay.script import Script\nfrom interlay.ops import assign\nfrom interlay.vars import reg\n'
                    'from quests.definitions import task\nfrom meshes.definitions import surface\nfrom music.definitions import song\n'
                    'from party_templates.definitions import patrol\nclass script_main(Script):\n    def run(self):\n'
                    '        for value in (task, surface, song, patrol):\n            assign(reg.r0, value)\n',
            }
            for kind, value in declarations.items():
                (source / kind / 'definitions.py').write_text(value)
            self.build(root)
            music = (root / 'output/music.txt').read_text().split()
            self.assertEqual(music, ['1', 'song.ogg', '8192', str(8192 | 65536)])
            party = json.loads((root / 'ir0/party_templates.json').read_text())['records'][0]
            self.assertEqual(party['icon'], {'type': 'map_icon', 'id': 'marker'})
            self.assertEqual(party['menu'], {'type': 'menu', 'id': 'encounter'})
            self.assertEqual(party['stacks'][0]['troop'], {'type': 'troop', 'id': 'recruit'})
            self.assertEqual(len(party['stacks']), 6)
            self.assertIsNone(party['stacks'][1])
            self.assertEqual(party['flags'], 256 | (70 << 56))
            presentation = json.loads((root / 'ir0/presentations.json').read_text())['records'][0]
            self.assertEqual(presentation['background_mesh'], {'type': 'mesh', 'id': 'surface'})
            # Re-import linked metadata and regenerate complete source for a fresh build.
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(root / 'output')).decompile(str(root / 'reimported'))
                transpile_module(root / 'reimported', root / 'regenerated')
                ProjectCompiler().compile_directory(root / 'regenerated', root / 'fresh_ir')
                export_module(str(root / 'fresh_ir'), str(root / 'fresh_output'))
            for file in (root / 'output').glob('*.txt'):
                self.assertEqual(file.read_text().split(), (root / 'fresh_output' / file.name).read_text().split(), file.name)

    def test_invalid_authored_fields_never_publish_partial_ir(self):
        invalid = {
            'quests': ['flags = True', 'description = ""'],
            'info_pages': ['text = 1', 'title = ""'],
            'meshes': ['translation = (0, 0)', 'scale = (1, 1, float("nan"))', 'flags = True'],
            'postfx': ['params2 = (0, 0)', 'tonemap_operator = 1.5'],
            'music': ['filename = "bad name.ogg"', 'continue_flags = True', 'continue_flags = 1; continuation_mask = 2'],
            'party_templates': ['flags = 1', 'icon = 256', 'menu = menu["missing"]', 'stacks = [None] * 7',
                'stacks = [TroopStack(troop[0], 5, 2)]', 'stacks = [TroopStack(troop["missing"])]'],
        }
        for kind in KINDS:
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                (root / 'src' / kind).mkdir(parents=True)
                source = root / 'src' / kind / 'definitions.py'
                extra = ', TroopStack' if kind == 'party_templates' else ''
                defaults = {'meshes': 'resource = "mesh"', 'music': 'filename = "song.ogg"'}.get(kind, 'pass')
                base = f'from interlay.{kind} import {ENTITY_FORMATS[kind].class_name}{extra}\nfrom interlay.refs import menu, troop\nclass unit({ENTITY_FORMATS[kind].class_name}):\n    {defaults}\n'
                source.write_text(base)
                self.build(root)
                previous = {p: p.read_bytes() for p in (root / 'ir0').glob('*.json')}
                for value in invalid[kind]:
                    source.write_text(base + '    ' + value + '\n')
                    for cache in (root / 'src' / kind / '__pycache__').glob('*.pyc'):
                        cache.unlink()
                    with self.subTest(value=value), contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                        ProjectCompiler().compile_directory(root / 'src', root / 'ir0')
                    self.assertEqual({p: p.read_bytes() for p in (root / 'ir0').glob('*.json')}, previous)

    def test_parsers_reject_bad_versions_counts_duplicates_truncation_and_trailing_tokens(self):
        for kind in KINDS:
            spec = ENTITY_FORMATS[kind]
            parse = importlib.import_module(spec.decompiler.split(':')[0]).parse_document
            content = TABLES[spec.filename]
            lines = content.splitlines()
            has_header = ' version ' in lines[0]
            count_index = 1 if has_header else 0
            negative = list(lines)
            negative[count_index] = '-1'
            cases = [content + 'extra\n', '\n'.join(negative), content.rsplit(' ', 2)[0]]
            if has_header:
                cases.append(content.replace('version 1', 'version 999', 1))
            for bad in cases:
                with self.subTest(kind=kind, bad=bad[:45]), self.assertRaises(ValueError):
                    parse(bad)
            document = parse(content)
            document.records[1]['id'] = 0
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                load_handler(spec.compiler)().compile(document)

    def test_all_six_tables_group_alphabetically_without_reordering_numeric_ids(self):
        for kind in KINDS:
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                spec = ENTITY_FORMATS[kind]
                parse = importlib.import_module(spec.decompiler.split(':')[0]).parse_document
                # Simple JSON copies avoid sharing nested vector/slot lists among records.
                template = parse(TABLES[spec.filename]).records[0]
                records = [{**json.loads(json.dumps(template)), 'id': i, 'name': f'b_{259-i:03d}'} for i in range(260)]
                document = parse('0\n' if kind in ('meshes', 'music') else TABLES[spec.filename].splitlines()[0] + '\n0\n')
                document.records = records
                (root / 'ir0').mkdir()
                path = root / 'ir0' / spec.ir_file
                path.write_text(document.to_json())
                expected = load_handler(spec.compiler)().compile(document)
                with contextlib.redirect_stdout(io.StringIO()):
                    transpile_module(root / 'ir0', root / 'src')
                files = sorted((root / 'src' / kind).glob(kind + '_*.py'))
                self.assertEqual([p.name for p in files], [kind + '_b_01.py', kind + '_b_02.py'])
                for file in files:
                    nodes = ast.parse(file.read_text()).body
                    classes = [n.name for n in nodes if isinstance(n, ast.ClassDef)]
                    self.assertEqual(len(classes), 130)
                    self.assertEqual(classes, sorted(classes))
                    imports = [n for n in nodes if isinstance(n, ast.ImportFrom)]
                    self.assertEqual(len({(n.level, n.module) for n in imports}), len(imports))
                    self.assertTrue(all(isinstance(n, ast.ImportFrom) for n in nodes[:len(imports)]))
                self.build(root, 'fresh_ir')
                self.assertEqual((root / 'output' / spec.filename).read_text().split(), expected.split())
