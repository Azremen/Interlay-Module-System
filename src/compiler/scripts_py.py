"""Compile locally defined Script subclasses into the project's scripts IR."""

from contextlib import contextmanager
import importlib
import importlib.util
import inspect
import json
from pathlib import Path
import sys
import tempfile
import types


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SRC_PATH = str(PROJECT_ROOT / 'src')
if SRC_PATH not in sys.path:
    sys.path.insert(0, SRC_PATH)

from interlay.script import Script as RuntimeScript
from interlay.text import TextDefinition
from src.compiler.operations import OperationRecorder
from src.compiler.triggers import compile_trigger_table, TRIGGER_TABLES
from src.ir0 import ScriptsFile, Script, TextResourcesDocument, allocate_slots, ModuleDocument, TriggerDefinition


@contextmanager
def script_modules(source):
    """Load one project's package once, including modules imported by peers."""
    previous_path = sys.path[:]
    previous_modules = {
        name: module for name, module in sys.modules.items()
        if name in ('scripts', 'texts', 'triggers') or name.startswith(('scripts.', 'texts.', 'triggers.'))
    }
    try:
        for name in previous_modules:
            del sys.modules[name]
        sys.path.insert(0, str(source.parent))
        importlib.invalidate_caches()
        modules = []
        packages = []
        for package_name, directory in [('texts', source.parent / 'texts'), ('scripts', source),
                                        ('triggers', source.parent / 'triggers')]:
            if not directory.is_dir():
                continue
            init = directory / '__init__.py'
            if init.exists():
                spec = importlib.util.spec_from_file_location(
                    package_name, init, submodule_search_locations=[str(directory)],
                )
                package = importlib.util.module_from_spec(spec)
                sys.modules[package_name] = package
            else:
                package = types.ModuleType(package_name)
                package.__path__ = [str(directory)]
                sys.modules[package_name] = package
            modules.append(package)
            packages.append((package_name, directory, package, spec if init.exists() else None))
        # Establish every root before any initializer imports another package.
        for _, _, package, spec in packages:
            if spec is not None:
                spec.loader.exec_module(package)
        for package_name, directory, _, _ in packages:
            for path in sorted(directory.rglob('*.py')):
                if '__pycache__' in path.parts:
                    continue
                parts = list(path.relative_to(directory).with_suffix('').parts)
                if parts[-1] == '__init__':
                    parts.pop()
                if parts:
                    modules.append(importlib.import_module(package_name + '.' + '.'.join(parts)))
        yield modules
    finally:
        for name in list(sys.modules):
            if name in ('scripts', 'texts', 'triggers') or name.startswith(('scripts.', 'texts.', 'triggers.')):
                del sys.modules[name]
        sys.modules.update(previous_modules)
        sys.path[:] = previous_path


class PythonToIR0Compiler:
    def __init__(self, opcodes_json_path: str):
        self.operations = OperationRecorder(opcodes_json_path)
        self.name_to_id = self.operations.name_to_id

    def _discover_scripts(self, modules, allow_empty=False):
        definitions = {}
        seen_classes = set()
        for module in modules:
            for _, cls in inspect.getmembers(module, inspect.isclass):
                if (cls in seen_classes or cls is RuntimeScript
                        or cls.__module__ != module.__name__
                        or not issubclass(cls, RuntimeScript)
                        or inspect.isabstract(cls)):
                    continue
                seen_classes.add(cls)
                # Accept old generated projects while emitting the new convention.
                if cls.__name__ == 'ScriptImpl':
                    script_id = module.__name__.rsplit('.', 1)[-1]
                else:
                    script_id = cls.__name__.removeprefix('script_')
                if not script_id:
                    raise ValueError(f'Empty script id in {module.__name__}.{cls.__name__}')
                if script_id in definitions:
                    raise ValueError(f'Duplicate script id: {script_id}')
                definitions[script_id] = cls
                cls._interlay_script_id = script_id
        if not definitions and not allow_empty:
            raise ValueError('No concrete Script subclasses found in the source directory')
        return definitions

    @staticmethod
    def _order_scripts(definitions):
        """Preserve requested positions and fill available positions by name."""
        return allocate_slots({script_id: cls.ID for script_id, cls in definitions.items()})

    @staticmethod
    def _register_texts(modules, document):
        declarations = []
        seen = set()

        def collect(value):
            if id(value) in seen:
                return
            seen.add(id(value))
            if isinstance(value, TextDefinition):
                declarations.append(value)
            elif isinstance(value, (list, tuple, dict)):
                for item in (value.values() if isinstance(value, dict) else value):
                    collect(item)

        for module in modules:
            for name, value in sorted(vars(module).items()):
                if not name.startswith('_'):
                    collect(value)
        # Explicit names take precedence over automatically generated candidates.
        for declaration in sorted(declarations, key=lambda item: item.localization is None):
            declaration.register(document)

    @staticmethod
    def _publish(documents):
        """Stage project documents before replacing their canonical files."""
        staged = []
        replaced = []
        previous = {}
        try:
            for path, document in documents:
                path.parent.mkdir(parents=True, exist_ok=True)
                previous[path] = path.read_bytes() if path.exists() else None
                with tempfile.NamedTemporaryFile(dir=path.parent, suffix='.tmp', delete=False) as file:
                    temporary = Path(file.name)
                    staged.append((temporary, path))
                    file.write(document.to_json().encode('utf-8'))
            for temporary, path in staged:
                temporary.replace(path)
                replaced.append(path)
        except Exception:
            for path in reversed(replaced):
                if previous[path] is None:
                    path.unlink(missing_ok=True)
                else:
                    path.write_bytes(previous[path])
            raise
        finally:
            for temporary, _ in staged:
                temporary.unlink(missing_ok=True)

    def compile_dir(self, src_dir: str, output_ir0_path: str):
        source = Path(src_dir).resolve()
        output = Path(output_ir0_path)
        if not source.is_dir():
            raise FileNotFoundError(f'Script source directory not found: {source}')
        # Compilation updates the canonical IR when passed as the output path.
        version = ScriptsFile.load(str(output)).version if output.exists() else 1
        ir0 = ScriptsFile(version=version)
        texts_path = output.parent / 'texts.json'
        texts = TextResourcesDocument.load(str(texts_path)) if texts_path.exists() else TextResourcesDocument()
        if (source.parent / 'texts').is_dir():
            texts.entries = []
            texts.warnings = []
        with script_modules(source) as modules:
            self._register_texts(modules, texts)
            trigger_package = sys.modules.get('triggers')
            definitions = self._discover_scripts(modules, allow_empty=trigger_package is not None)
            order = self._order_scripts(definitions)
            for script_id in order:
                cls = definitions[script_id]
                print(f'Compiling {script_id} ({cls.__module__}.{cls.__name__})...')
                operations = self.operations.record(cls().run, script_id, texts)
                ir0.scripts.append(Script(id=script_id, operations=operations))
            trigger_documents = []
            if trigger_package is not None:
                for kind in TRIGGER_TABLES:
                    target = output.parent / f'{kind}.json'
                    version = (ModuleDocument.from_dict(json.loads(target.read_text(encoding='utf-8'))).version
                               if target.exists() else 1)
                    document = compile_trigger_table(getattr(trigger_package, kind, []), kind,
                                                     self.operations, texts, version)
                    trigger_documents.append((target, document))
        texts.allocate_ids()
        blocks = [(definition.id, definition.operations) for definition in ir0.scripts]
        for _, document in trigger_documents:
            for index, record in enumerate(document.records):
                for role, operations in TriggerDefinition.from_dict(record).blocks():
                    blocks.append((f'{document.kind}[{index}].{role}', operations))
        for name, operations in blocks:
            for operation in operations:
                for param in operation.params:
                    if param.type == 'string' and isinstance(param.index, str):
                        if texts._find_entry(param.index) is None:
                            raise ValueError(f'Unknown text reference {param.index!r} in {name}')
                    if param.type == 'script' and isinstance(param.index, str) and param.index not in definitions:
                        raise ValueError(f'Unknown script reference {param.index!r} in {name}')
        self._publish([(texts_path, texts), (output, ir0), *trigger_documents])
        print(f'Successfully compiled {len(ir0.scripts)} scripts to {output}')
        print(f'Compiled {len(texts.entries)} texts to {texts_path}')
        for target, document in trigger_documents:
            print(f'Compiled {len(document.records)} triggers to {target}')


def main():
    if len(sys.argv) < 3:
        print('Usage: python -m src.compiler.scripts_py <src_dir> <output_scripts.json>')
        sys.exit(1)
    compiler = PythonToIR0Compiler(str(PROJECT_ROOT / 'src/data/opcodes.json'))
    compiler.compile_dir(sys.argv[1], sys.argv[2])


if __name__ == '__main__':
    main()
