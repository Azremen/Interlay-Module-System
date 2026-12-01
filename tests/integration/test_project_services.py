"""Project inventory, GUI routing, publication, and standalone runtime integration."""

import contextlib
from importlib.machinery import ModuleSpec
import io
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import types
import unittest
from unittest.mock import Mock, patch

from src.catalog import IR_FILES, PROJECT_FILES
from src.compiler.source import compile_project
from src.compiler.module import export_module
from src.ir0 import ScriptsDocument
from src.gui.runner import Runner
from src.project.io import publish_documents
from src.project.loading import source_modules
from src.project.symbols import SymbolResolver
from src.project.paths import (
    copy_interlay_runtime, copy_ir_documents, copy_module_inputs,
    create_project_structure, validate_project,
)


REPO = Path(__file__).resolve().parents[2]


class ProjectServicesTests(unittest.TestCase):
    def test_record_map_rejects_non_referenceable_format(self):
        resolver = SymbolResolver()
        with self.assertRaisesRegex(ValueError, 'dialogues.*no reference type'):
            resolver._load_record_map(None, 'dialogues')
        self.assertNotIn(None, resolver.reference_maps())

    def test_source_loader_reports_missing_spec_or_loader_and_restores_state(self):
        for kind in ('variables', 'scripts'):
            for missing in ('spec', 'loader'):
                with self.subTest(kind=kind, missing=missing), tempfile.TemporaryDirectory() as temporary:
                    root = Path(temporary)
                    source_file = root / 'variables.py' if kind == 'variables' else root / 'scripts' / '__init__.py'
                    source_file.parent.mkdir(parents=True, exist_ok=True)
                    source_file.write_text('')
                    previous_path = sys.path[:]
                    previous_module = types.ModuleType(kind)
                    spec = None if missing == 'spec' else ModuleSpec(kind, loader=None)
                    with patch.dict(sys.modules, {kind: previous_module}):
                        with patch('src.project.loading.importlib.util.spec_from_file_location', return_value=spec):
                            with self.assertRaisesRegex(ImportError, kind):
                                with source_modules(root):
                                    self.fail('Invalid module spec must not be loaded')
                        self.assertIs(sys.modules[kind], previous_module)
                        self.assertEqual(sys.path, previous_path)

    def test_runner_reports_missing_output_pipe(self):
        log, callback = Mock(), Mock()
        runner = Runner(log)
        runner.running = True
        process = Mock(stdout=None)
        with patch('src.gui.runner.subprocess.Popen', return_value=process):
            runner._run_command(['command'], str(REPO), callback)
        log.assert_called_with('Error: Subprocess output pipe is unavailable', 'error')
        callback.assert_called_once_with(False)
        self.assertFalse(runner.running)
        self.assertIsNone(runner.process)

    def test_established_commands_accept_custom_script_folder_and_ir_filename(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / 'custom_sources'
            source.mkdir()
            (source / 'unit.py').write_text('from interlay.script import Script\nclass script_unit(Script):\n    pass\n')
            output = root / 'ir0/custom.json'
            for module, args in (
                ('src.compiler.scripts_py', [source, output]),
                ('src.transpiler.scripts', [output, root / 'generated']),
            ):
                result = subprocess.run([sys.executable, '-m', module, *map(str, args)],
                                        cwd=REPO, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(json.loads(output.read_text())['scripts'][0]['id'], 'unit')
            self.assertTrue((root / 'generated/scripts/unit.py').is_file())

    def test_import_copies_all_supported_inputs_and_available_ir_documents(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            module, project = root / 'module', root / 'project'
            module.mkdir()
            for spec in PROJECT_FILES:
                (module / spec.filename).write_text(spec.filename)
            (module / 'game_variables.txt').write_text('Independent game configuration stays outside this import')
            create_project_structure(project)
            copied = copy_module_inputs(module, project)
            self.assertEqual({p.name for p in copied}, {s.filename for s in PROJECT_FILES})
            self.assertFalse((project / 'input/game_variables.txt').exists())
            for path in copied:
                self.assertEqual(path.read_bytes(), (module / path.name).read_bytes())
            original_ir = root / 'original_ir'
            original_ir.mkdir()
            for name in IR_FILES:
                (original_ir / name).write_text('{}')
            (original_ir / 'unknown.json').write_text('{}')
            copied = copy_ir_documents(original_ir / 'troops.json', project)
            self.assertEqual({p.name for p in copied}, set(IR_FILES))
            self.assertFalse((project / 'ir0/unknown.json').exists())
            # Importing from the project itself must not fail with SameFileError.
            self.assertEqual(len(copy_ir_documents(project / 'ir0/troops.json', project)), len(IR_FILES))

    def test_entity_only_project_is_usable_and_preserves_absent_script_sources(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'src/troops').mkdir(parents=True)
            (root / 'src/troops/units.py').write_text('from interlay.troops import Troop\nclass unit(Troop):\n    pass\n')
            self.assertTrue(validate_project(root)['has_src'])
            self.assertFalse(validate_project(root)['has_ir0'])
            with contextlib.redirect_stdout(io.StringIO()):
                compile_project(root)
            self.assertTrue(validate_project(root)['has_ir0'])
            partial = root / 'partial'
            partial.mkdir()
            (partial / 'troops.json').write_bytes((root / 'ir0/troops.json').read_bytes())
            with contextlib.redirect_stdout(io.StringIO()):
                export_module(str(partial), str(root / 'partial_output'))
            self.assertTrue((root / 'partial_output/troops.txt').exists())
            self.assertFalse((root / 'partial_output/scripts.txt').exists())
            original = {'version': 1, 'scripts': [{'id': 'preserved', 'operations': []}]}
            (root / 'ir0/scripts.json').write_text(json.dumps(original))
            with contextlib.redirect_stdout(io.StringIO()):
                compile_project(root)
            self.assertEqual(json.loads((root / 'ir0/scripts.json').read_text()), original)
            # An explicitly empty scripts package clears that table.
            (root / 'src/scripts').mkdir()
            with contextlib.redirect_stdout(io.StringIO()):
                compile_project(root)
            self.assertEqual(json.loads((root / 'ir0/scripts.json').read_text())['scripts'], [])

    def test_canonical_publication_rolls_back_after_io_failure(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            first, second = root / 'first.json', root / 'second.json'
            first.write_text('original')
            replace = Path.replace

            def fail_second(path, destination):
                if destination == second:
                    raise OSError('Simulated publication failure')
                return replace(path, destination)

            with patch.object(Path, 'replace', fail_second), self.assertRaises(OSError):
                publish_documents([(first, ScriptsDocument()), (second, ScriptsDocument())])
            self.assertEqual(first.read_text(), 'original')
            self.assertFalse(second.exists())
            self.assertEqual(list(root.glob('*.tmp')), [])

    def test_copied_runtime_imports_without_the_toolchain(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            copy_interlay_runtime(root, REPO / 'src/interlay')
            result = subprocess.run(
                [sys.executable, '-I', '-c',
                 'import sys; sys.path.insert(0, sys.argv[1]); '
                 'from interlay import Script, Troop, Item, Trigger, String, QuickString, Faction, Skill, Party, Scene, ParticleSystem, Skin, MapGeometry; '
                 'from interlay.ops import assign; from interlay.vars import g', str(root)],
                cwd=root, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_gui_buttons_route_project_directories_and_chain_build_on_success(self):
        gui = runpy.run_path(str(REPO / 'src/gui/app.pyw'))
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'ir0').mkdir()
            (root / 'ir0/troops.json').write_text('{}')
            (root / 'src/troops').mkdir(parents=True)
            (root / 'src/troops/units.py').write_text('pass')
            app = gui['InterlayApp'].__new__(gui['InterlayApp'])
            app.project_path, app.toolchain_root = str(root), REPO
            app.root, app.runner = Mock(), Mock()
            app._log, app._update_button_states = Mock(), Mock()
            for action, command, expected in (
                ('_compile', 'src.compiler.source', [root / 'src', root / 'ir0']),
                ('_transpile', 'src.transpiler.module', [root / 'ir0', root / 'src']),
                ('_build', 'src.compiler.module', [root / 'ir0', root / 'output']),
            ):
                getattr(app, action)()
                args = app.runner.run.call_args.args[0]
                self.assertEqual(args[:3], [sys.executable, '-m', command])
                self.assertEqual([Path(p) for p in args[3:]], expected)
            app.runner.reset_mock()
            app._compile_and_build()
            callback = app.runner.run.call_args.args[2]
            callback(False)
            self.assertEqual(app.runner.run.call_count, 1)
            app.project_path = None
            callback(True)
            self.assertEqual(app.runner.run.call_count, 2)
            build_args = app.runner.run.call_args.args[0]
            self.assertEqual(build_args[2], 'src.compiler.module')
            self.assertEqual([Path(p) for p in build_args[3:]], [root / 'ir0', root / 'output'])

