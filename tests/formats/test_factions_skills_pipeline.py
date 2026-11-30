"""Faction matrices, skill slots, named troop metadata, and fresh project builds."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.compiler.source import ProjectCompiler
from src.compiler.module import export_module
from src.decompiler.module import ModuleDecompiler
from src.decompiler.factions import FactionsDecompiler
from src.decompiler.skills import SkillsDecompiler
from src.transpiler.module import transpile_module


class FactionSkillTests(unittest.TestCase):
    def build(self, root, ir='ir0', output='output'):
        with contextlib.redirect_stdout(io.StringIO()):
            ProjectCompiler().compile_directory(root / 'src', root / ir)
            export_module(str(root / ir), str(root / output))

    def test_authored_symmetric_relations_raw_rows_and_named_troop_skills(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            declarations = {
                'factions': 'from interlay.factions import Faction\nfrom interlay.refs import faction\n'
                    'from interlay.header_factions import max_player_rating\n'
                    'class blue(Faction):\n    id = 1\n    coherence = 1\n'
                    '    relations = {faction["red"]: -0.5}\n    flags = max_player_rating(75)\n'
                    '    ranks = ["First rank", "Second\\nrank"]\n'
                    'class red(Faction):\n    coherence = "1e0"\n'
                    '    relation_row = {blue: "-0.00000"}\n',
                'skills': 'from interlay.skills import Skill\nfrom interlay.header_skills import sf_base_att_cha\n'
                    'class training(Skill):\n    id = 1\n    flags = sf_base_att_cha\n'
                    'class ability(Skill):\n    pass\n',
                'troops': 'from interlay.troops import Troop\nfrom interlay.refs import skill\n'
                    'from skills.definitions import training\nfrom factions.definitions import blue\n'
                    'class recruit(Troop):\n    faction = blue\n    skills = {training: 10, skill[47]: 15}\n',
                'scripts': 'from interlay.script import Script\nfrom interlay.ops import assign\nfrom interlay.vars import reg\n'
                    'from skills.definitions import training\nfrom factions.definitions import blue\n'
                    'class script_main(Script):\n    def run(self):\n        assign(reg.r0, training)\n        assign(reg.r1, blue)\n',
            }
            for kind, code in declarations.items():
                (root / 'src' / kind).mkdir(parents=True)
                (root / 'src' / kind / 'definitions.py').write_text(code)
            self.build(root)
            factions = json.loads((root / 'ir0/factions.json').read_text())['records']
            self.assertEqual([r['name'] for r in factions], ['red', 'blue'])
            self.assertEqual([r['relations'] for r in factions], [['1e0', '-0.00000'], ['-0.500000', '1.000000']])
            self.assertEqual(factions[1]['flags'], 25 << 8)
            troop = json.loads((root / 'ir0/troops.json').read_text())['records'][0]
            self.assertEqual(troop['faction'], {'type': 'faction', 'id': 'blue'})
            self.assertEqual(troop['skills'], [10 << 4, 0, 0, 0, 0, 15 << 28])
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(root / 'output')).decompile(str(root / 'imported'))
                transpile_module(root / 'imported', root / 'generated')
            generated = next((root / 'generated/troops').glob('troops_*.py')).read_text()
            self.assertIn("faction = faction['blue']", generated)
            self.assertIn("skill['training']: 10", generated)
            self.assertIn('skill[47]: 15', generated)
            # Rebuild independently of imported IR and compare every emitted table.
            with contextlib.redirect_stdout(io.StringIO()):
                ProjectCompiler().compile_directory(root / 'generated', root / 'fresh')
                export_module(str(root / 'fresh'), str(root / 'fresh_output'))
            for path in (root / 'output').glob('*.txt'):
                self.assertEqual(path.read_text().split(), (root / 'fresh_output' / path.name).read_text().split(), path.name)

    def test_invalid_links_and_fields_preserve_canonical_ir(self):
        cases = {
            'factions': ['coherence = True', 'coherence = "nan"', 'ranks = [""]',
                         'relation_row = [(0, 1), (0, 0)]', 'relations = {faction[2]: 1}',
                         'relations = {faction["missing"]: 1}', 'color = False'],
            'skills': ['max_level = -1', 'max_level = True', 'flags = False', 'description = ""'],
            'troops': ['skills = {skill["missing"]: 1}', 'skills = {skill["unit"]: 16}',
                       'skills = {skill["unit"]: 1, 0: 2}', 'faction = faction["missing"]'],
        }
        for kind, fields in cases.items():
            with tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                for package, base in [('factions', 'Faction'), ('skills', 'Skill'), ('troops', 'Troop')]:
                    (root / 'src' / package).mkdir(parents=True)
                    (root / 'src' / package / 'definitions.py').write_text(
                        f'from interlay.{package} import {base}\nfrom interlay.refs import faction, skill\nclass unit({base}):\n    pass\n')
                self.build(root)
                before = {p.name: p.read_bytes() for p in (root / 'ir0').glob('*.json')}
                path = root / 'src' / kind / 'definitions.py'
                base = path.read_text()
                for field in fields:
                    path.write_text(base + '    ' + field + '\n')
                    for cache in path.parent.glob('__pycache__/*.pyc'):
                        cache.unlink()
                    with self.subTest(kind=kind, field=field), contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                        ProjectCompiler().compile_directory(root / 'src', root / 'ir0')
                    self.assertEqual({p.name: p.read_bytes() for p in (root / 'ir0').glob('*.json')}, before)

    def test_malformed_tables_and_non_square_preserved_ir(self):
        faction = 'factionsfile version 1\n1\nfac_a A 0 1\n-0.0\n0\n'
        skill = '1\nskl_a A 0 10 Description\n'
        for parser, good in [(FactionsDecompiler(), faction), (SkillsDecompiler(), skill)]:
            for bad in [good + 'extra', good.rsplit(' ', 2)[0], good.replace('fac_a', 'bad', 1).replace('skl_a', 'bad', 1)]:
                with self.subTest(bad=bad), self.assertRaises(ValueError):
                    parser.parse(bad)
        for bad in [faction.replace('version 1', 'version 2'), faction.replace('\n0\n', '\n-1\n')]:
            with self.assertRaises(ValueError):
                FactionsDecompiler().parse(bad)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'src').mkdir()
            (root / 'ir0').mkdir()
            document = FactionsDecompiler().parse(faction)
            document.records[0]['relations'] = []
            path = root / 'ir0/factions.json'
            path.write_text(document.to_json())
            before = path.read_bytes()
            with self.assertRaises(ValueError):
                self.build(root)
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual(list((root / 'ir0').glob('*.json')), [path])
