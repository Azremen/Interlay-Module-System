"""Regression checks for the Persistent Kingdoms decompile/build workflow."""

import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from src.compiler.scripts import ScriptsCompiler
from src.compiler.operations import OperationEncoder
from src.decompiler.scripts import ScriptsDecompiler
from src.decompiler.symbols import ModuleLookup
from src.ir0 import Param, ScriptsFile
from src.transpiler.module import transpile_module
from src.transpiler import operations as transpiler_operations


REPO = Path(__file__).resolve().parents[2]


class ScriptsRoundTripTests(unittest.TestCase):
    def test_opcode_database_rejects_non_object_without_caching(self):
        for invalid in (None, []):
            with self.subTest(invalid=invalid), patch.object(transpiler_operations, '_OPCODES', None):
                with patch.object(transpiler_operations.json, 'load', return_value=invalid):
                    with self.assertRaisesRegex(ValueError, 'Opcode database must be a JSON object'):
                        transpiler_operations.get_opcodes()
                self.assertIsNone(transpiler_operations._OPCODES)

    def test_wse2_operations_survive_source_roundtrip(self):
        operations = [
            (2906, (1, 2)), (2907, (1, 2)), (3037, (1,)), (3038, (1,)),
            (3416, ()), (3625, (1,)), (3907, (1, 2)), (3908, (1, 2)),
            (3909, (1, 2)), (4905, (1, 2)),
            (2905, (1, 2)), (2908, (1, 2, 3)), (2909, (1, 2)),
            (3040, ()), (3344, (1, 0)), (3519, (1, 2)),
            (3911, (1, 2)), (4517, (1, 2)), (4518, (1, 2, 3)),
            (4906, (1, 2, 3)), (5114, (1,)), (5202, (1,)),
        ]
        encoded = ' '.join(str(value) for opcode, params in operations
                           for value in (opcode, len(params), *params))
        original = f'scriptsfile version 1\n1\nmain -1\n{len(operations)} {encoded}\n'
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'strings.txt').write_text('stringsfile version 1\n0\n')
            (root / 'quick_strings.txt').write_text('0\n')
            document = ScriptsDecompiler(ModuleLookup(str(root))).parse(original)
            document.save(str(root / 'scripts.json'))
            with contextlib.redirect_stdout(io.StringIO()):
                transpile_module(root, root / 'src')
            generated = (root / 'src/scripts/main.py').read_text()
            self.assertIn('multiplayer_is_campaign', generated)
            self.assertIn('scene_set_region_variant', generated)
            self.assertIn('player_get_anticheat_stat', generated)
            self.assertNotIn('op_3416', generated)
            result = subprocess.run(
                [sys.executable, '-m', 'src.compiler.scripts_py',
                 str(root / 'src/scripts'), str(root / 'compiled.json')],
                cwd=REPO, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(ScriptsCompiler().compile(ScriptsFile.load(str(root / 'compiled.json'))).split(),
                             original.split())

    def test_python_roundtrip_preserves_order_tags_and_loop_else(self):
        # Nonalphabetical IDs, a tagged call, a bare call, an indirect call,
        # nested loop/try branches, and an operation after the loop.
        tagged_script = (13 << 56) | 1
        local = 17 << 56
        original = (
            "scriptsfile version 1\n2\n"
            "z_first -1\n"
            f"14 6 3 {local} 0 2 4 0 31 2 {local} 0 5 0 "
            f"31 2 {local} 1 3 0 5 0 2133 2 {local} -1 3 0 "
            f"1 1 {tagged_script} 1 1 1 1 1 {local} "
            "2133 2 72057594037927936 7 2133 2 72057594037927937 8\n"
            "a_second -1\n0\n"
        )
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'strings.txt').write_text('stringsfile version 1\n0\n')
            (root / 'quick_strings.txt').write_text('0\n')
            document = ScriptsDecompiler(ModuleLookup(str(root))).parse(original)
            source_ir = root / 'scripts.json'
            document.save(str(source_ir))
            with contextlib.redirect_stdout(io.StringIO()):
                transpile_module(Path(str(source_ir)).parent, str(root / 'src'), scripts_filename=Path(str(source_ir)).name)
            generated = (root / 'src/scripts/z_first.py').read_text()
            self.assertIn('class script_z_first(Script):', generated)
            self.assertIn('from .a_second import script_a_second', generated)
            self.assertNotIn('ScriptImpl', generated)
            self.assertNotIn('script_ref_', generated)
            compiled_ir = root / 'compiled.json'
            result = subprocess.run(
                [sys.executable, '-m', 'src.compiler.scripts_py',
                 str(root / 'src/scripts'), str(compiled_ir)],
                cwd=REPO, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            compiled = ScriptsFile.load(str(compiled_ir))
            self.assertEqual([s.id for s in compiled.scripts], ['z_first', 'a_second'])
            compiler = ScriptsCompiler()
            compiler.operations.load_script_map(compiled)
            self.assertEqual(original.split(), compiler.compile(compiled).split())
            # The canonical compiled IR must also support source regeneration.
            with contextlib.redirect_stdout(io.StringIO()):
                transpile_module(Path(str(compiled_ir)).parent, str(root / 'regenerated'), scripts_filename=Path(str(compiled_ir)).name)
            regenerated = (root / 'regenerated/scripts/z_first.py').read_text()
            self.assertIn('call_script(1)', regenerated)
            self.assertNotIn('Script:', regenerated)

    def test_symbolic_script_references_keep_tag(self):
        compiler = OperationEncoder()
        compiler._script_to_index = {'target': 7}
        expected = (13 << 56) | 7
        self.assertEqual(compiler._encode_param_with_text_ids(Param('script', 'target')), expected)
        self.assertEqual(compiler._encode_param_with_text_ids({'type': 'script', 'id': 'target'}), expected)

    def test_bad_script_or_indices_fail_without_writing_ir(self):
        cases = {
            'missing_class': 'pass\n',
            'run_error': 'from interlay.script import Script\nclass script_broken(Script):\n    ID = 0\n    def run(self):\n        raise RuntimeError("broken")\n',
            'invalid_index': 'from interlay.script import Script\nclass script_broken(Script):\n    ID = 2\n    def run(self):\n        pass\n',
        }
        for name, source in cases.items():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                scripts = root / 'scripts'
                scripts.mkdir()
                (scripts / 'broken.py').write_text(source)
                output = root / 'compiled.json'
                result = subprocess.run(
                    [sys.executable, '-m', 'src.compiler.scripts_py', str(scripts), str(output)],
                    cwd=REPO, capture_output=True, text=True,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(output.exists())

    def test_multiple_scripts_imports_macros_and_vacant_id_allocation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            scripts = root / 'scripts'
            scripts.mkdir()
            (scripts / 'grouped.py').write_text(
                'from interlay.script import Script\n'
                'from interlay.ops import assign, call_script\n'
                'from interlay.vars import reg\n'
                'class script_first(Script):\n'
                '    ID = 1\n'
                '    def run(self):\n'
                '        call_script(script_second)\n'
                'class script_second(Script):\n'
                '    def run(self):\n'
                '        for value in range(3):\n'
                '            assign(reg.r0, value)\n'
            )
            (scripts / 'caller.py').write_text(
                'from interlay.script import Script\n'
                'from interlay.ops import call_script\n'
                'from .grouped import script_first\n'
                'alias = script_first\n'
                'class script_caller(Script):\n'
                '    def run(self):\n'
                '        call_script(script_first)\n'
            )
            # Helper files without Script classes must be accepted.
            (scripts / 'helpers.py').write_text('COUNT = 3\n')
            output = root / 'compiled.json'
            result = subprocess.run(
                [sys.executable, '-m', 'src.compiler.scripts_py', str(scripts), str(output)],
                cwd=REPO, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            compiled = ScriptsFile.load(str(output))
            self.assertEqual([s.id for s in compiled.scripts], ['caller', 'first', 'second'])
            self.assertEqual(len(compiled.scripts[2].operations), 3)
            compiler = ScriptsCompiler()
            compiler.operations.load_script_map(compiled)
            self.assertEqual(
                compiler.operations.compile_operations(compiled.scripts[0].operations).split(),
                ['1', '1', '1', str((13 << 56) | 1)],
            )
            self.assertEqual(
                compiler.operations.compile_operations(compiled.scripts[1].operations).split(),
                ['1', '1', '1', str((13 << 56) | 2)],
            )

    def test_duplicate_symbols_and_failed_recording_preserve_existing_ir(self):
        for duplicate in (False, True):
            with self.subTest(duplicate=duplicate), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                scripts = root / 'scripts'
                scripts.mkdir()
                body = ('pass' if duplicate else 'raise RuntimeError("broken")')
                source = ('from interlay.script import Script\n'
                          'class script_same(Script):\n'
                          f'    def run(self):\n        {body}\n')
                (scripts / 'first.py').write_text(source)
                if duplicate:
                    (scripts / 'second.py').write_text(source)
                output = root / 'compiled.json'
                original = json.dumps({'version': 1, 'scripts': []})
                output.write_text(original)
                result = subprocess.run(
                    [sys.executable, '-m', 'src.compiler.scripts_py', str(scripts), str(output)],
                    cwd=REPO, capture_output=True, text=True,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(output.read_text(), original)


if __name__ == '__main__':
    unittest.main()
