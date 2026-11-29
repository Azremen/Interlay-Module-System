"""Generic troop records, alphabetic source, metadata packing, and slot operations."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from src.compiler.module import export_module
from src.compiler.source import ProjectCompiler
from src.compiler.troops import TroopsCompiler
from src.decompiler.module import ModuleDecompiler
from src.decompiler.troops import TroopsDecompiler
from src.transpiler.module import transpile_module


REPO = Path(__file__).resolve().parents[2]
OPCODES = REPO / 'src/data/opcodes.json'


def troop_record(name, *, upgrades=(0, 0), inventory=None, flags=0, face=None):
    slots = inventory or []
    slots = slots + [(-1, 0)] * (64 - len(slots))
    return '\n'.join([
        f'trp_{name} Display_{name} Plural_{name} portrait_name {flags} 983043 17 4 {upgrades[0]} {upgrades[1]}',
        ' '.join(str(v) for slot in slots for v in slot),
        '15 14 13 12 11', '50 51 52 53 54 55 56',
        '4294967295 0 1 2147483648 305419896 4294967295',
        face or '18446744073709551615 0 42 1 0 18446744073709551615 2 3',
    ]) + '\n'


class TroopTests(unittest.TestCase):
    def build(self, root):
        with contextlib.redirect_stdout(io.StringIO()):
            ProjectCompiler(str(OPCODES)).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(root / 'ir0/scripts.json')).parent, scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
            export_module(str(root / 'ir0'), str(root / 'output'))

    def test_full_roundtrip_preserves_ids_and_slot_script_operations_with_arbitrary_names(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            # Deliberately no PK names, roles, or contiguous alphabetic IDs.
            names = ['z_storage', 'a_unit', 'for', 'Troop']
            originals = {
                'strings.txt': 'stringsfile version 1\n0\n', 'quick_strings.txt': '0\n',
                'scripts.txt': f'scriptsfile version 1\n1\nslots -1\n3 500 3 {5 << 56} 99 42 '
                               f'6 3 {17 << 56} {(5 << 56) | 1} {(5 << 56) | 2} 3 0\n',
                'troops.txt': 'troopsfile version 2\n4\n'
                    + troop_record(names[0], upgrades=(2, 3), inventory=[(3, 7), (-1, 5), (8, 0)], flags=(1 << 45) | 0x10000011)
                    + ''.join(troop_record(name) for name in names[1:]),
            }
            for name, content in originals.items():
                (module / name).write_text(content)
            with contextlib.redirect_stdout(io.StringIO()):
                result = ModuleDecompiler(str(module)).decompile(str(root / 'ir0'))
                transpile_module(Path(str(root / 'ir0/scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
            self.assertEqual(result.troops_count, 4)
            source_files = sorted((root / 'src/troops').glob('troops_*.py'))
            self.assertEqual(len(source_files), 1)
            source = source_files[0].read_text()
            self.assertIn('InventorySlot(item[3], modifier=7)', source)
            self.assertIn('InventorySlot(-1, modifier=5)', source)
            self.assertIn('scene_entry = 983043', source)
            self.assertIn('face_1 = 0xffffffffffffffff0000000000000000000000000000002a0000000000000001', source)
            self.assertNotIn('slots =', source)
            script = (root / 'src/scripts/slots.py').read_text()
            self.assertIn("troop['z_storage']", script)
            self.assertIn("troop['a_unit']", script)
            self.assertIn('99, 42', script)
            self.build(root)
            for name, expected in originals.items():
                self.assertEqual((root / 'output' / name).read_text().split(), expected.split(), name)
            data = json.loads((root / 'ir0/troops.json').read_text())
            self.assertEqual([r['name'] for r in data['records']], names)
            self.assertEqual([r['id'] for r in data['records']], list(range(4)))
            self.assertEqual(data['records'][0]['upgrade_troops'][0], {'type': 'troop', 'id': 'for'})
            self.assertEqual(len(data['records'][0]['inventory']), 64)
            # Generated source carries the complete troop data, not just patches over imported IR.
            with contextlib.redirect_stdout(io.StringIO()):
                ProjectCompiler(str(OPCODES)).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(root / 'fresh_ir/scripts.json')).parent, scripts_filename=Path(str(root / 'fresh_ir/scripts.json')).name)
                export_module(str(root / 'fresh_ir'), str(root / 'fresh_output'))
            for name, expected in originals.items():
                self.assertEqual((root / 'fresh_output' / name).read_text().split(), expected.split(), name)

    def test_authored_classes_link_upgrades_and_operations_and_fill_slots(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'src/scripts').mkdir(parents=True)
            (root / 'src/troops').mkdir()
            (root / 'src/troops/units.py').write_text(
                'from interlay.troops import Troop, Attributes, WeaponProficiencies, InventorySlot, tf_hero, entry\n'
                'from interlay.refs import item, faction, skill\n'
                'class z_storage(Troop):\n    id = 1\n    flags = tf_hero\n'
                '    inventory = [item[2], -1, InventorySlot(item[4], modifier=9)]\n'
                '    attributes = Attributes(strength=12, agility=11, intelligence=10, charisma=9, level=8)\n'
                '    proficiencies = WeaponProficiencies(archery=300)\n'
                '    skills = {skill[47]: 15, 0: 2}\n    scene_entry = 3 | entry(7)\n'
                '    faction = faction[4]\n'
                'class a_unit(Troop):\n    display_name = "A unit"\n    upgrade_troops = [z_storage]\n'
            )
            (root / 'src/scripts/main.py').write_text(
                'from interlay.script import Script\nfrom interlay.ops import troop_set_slot\n'
                'from troops.units import z_storage\nclass script_main(Script):\n'
                '    def run(self):\n        troop_set_slot(z_storage, 17, 99)\n'
            )
            self.build(root)
            records = json.loads((root / 'ir0/troops.json').read_text())['records']
            self.assertEqual([(r['name'], r['id']) for r in records], [('a_unit', 0), ('z_storage', 1)])
            self.assertEqual(records[0]['upgrade_troops'], [{'type': 'troop', 'id': 'z_storage'}, {'type': 'troop', 'index': 0}])
            self.assertEqual(records[1]['skills'], [2, 0, 0, 0, 0, 15 << 28])
            self.assertIn(str((5 << 56) | 1), (root / 'output/scripts.txt').read_text())
            self.assertEqual(json.loads((root / 'ir0/texts.json').read_text())['entries'], [])

    def test_invalid_troop_metadata_or_upgrade_leaves_all_ir_unchanged(self):
        variants = ['flags = True', 'inventory = [0] * 65', 'attributes = Attributes(strength=256)',
                    'proficiencies = WeaponProficiencies(archery=1024)', 'skills = {48: 1}',
                    'face_1 = 1 << 256', 'upgrade_troops = [troop["unknown"]]']
        for fields in variants:
            with self.subTest(fields=fields), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                (root / 'src/scripts').mkdir(parents=True)
                (root / 'src/troops').mkdir()
                source = root / 'src/troops/unit.py'
                base = ('from interlay.troops import Troop, Attributes, WeaponProficiencies\n'
                        'from interlay.refs import troop\nclass unit(Troop):\n    pass\n')
                source.write_text(base)
                self.build(root)
                previous = {p: p.read_bytes() for p in (root / 'ir0').glob('*.json')}
                source.write_text(base + '    ' + fields + '\n')
                with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                    ProjectCompiler(str(OPCODES)).compile_directory(Path(str(root / 'src/scripts')).parent, Path(str(root / 'ir0/scripts.json')).parent, scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
                for path, content in previous.items():
                    self.assertEqual(path.read_bytes(), content)

    def test_parser_rejects_unsupported_version_counts_duplicates_truncation_and_extra_tokens(self):
        parser = TroopsDecompiler()
        for content in ['troopsfile version 1\n0\n', 'troopsfile version 2\n-1\n',
                        'troopsfile version 2\n1\ntrp_a A A 0 0\n',
                        'troopsfile version 2\n2\n' + troop_record('a') * 2,
                        'troopsfile version 2\n1\n' + troop_record('a') + 'extra\n',
                        'troopsfile version 2\n1\n' + troop_record('a', face='18446744073709551616 0 0 0 0 0 0 0')]:
            with self.subTest(content=content[:80]), self.assertRaises(ValueError):
                parser.parse(content)

    def test_export_rejects_noncanonical_packed_ir_fields(self):
        for field in ('attributes', 'proficiencies', 'skills'):
            with self.subTest(field=field):
                document = TroopsDecompiler().parse('troopsfile version 2\n1\n' + troop_record('unit'))
                document.records[0][field] = 0
                with self.assertRaises(ValueError):
                    TroopsCompiler().compile(document)


if __name__ == '__main__':
    unittest.main()
