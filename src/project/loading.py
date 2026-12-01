"""Load one project's source modules once and restore interpreter state afterward."""
from contextlib import contextmanager
from pathlib import Path
import importlib, importlib.util, sys, types
from src.catalog import SOURCE_PACKAGES
PROJECT_PACKAGES = SOURCE_PACKAGES

def project_module(name):
    return (name == 'variables' or name.startswith('variables.')
            or any(name == root or name.startswith(root + '.') for root in PROJECT_PACKAGES))

@contextmanager
def source_modules(source, scripts_source=None):
    """Load one project's package once, including modules imported by peers."""
    previous_path = sys.path[:]
    previous_modules = {
        name: module for name, module in sys.modules.items()
        if project_module(name)
    }
    try:
        for name in previous_modules:
            del sys.modules[name]
        sys.path.insert(0, str(source))
        importlib.invalidate_caches()
        modules = []
        packages = []
        variables = None
        variables_path = source / 'variables.py'
        if variables_path.exists():
            variables_spec = importlib.util.spec_from_file_location('variables', variables_path)
            if variables_spec is None or variables_spec.loader is None:
                raise ImportError(f"Cannot load variables module from {variables_path}")
            variables_module = importlib.util.module_from_spec(variables_spec)
            variables = (variables_spec.loader, variables_module)
            sys.modules['variables'] = variables_module
            modules.append(variables_module)
        for package_name in SOURCE_PACKAGES:
            directory = Path(scripts_source) if package_name == 'scripts' and scripts_source is not None else source / package_name
            if not directory.is_dir():
                continue
            init = directory / '__init__.py'
            loader = None
            if init.exists():
                spec = importlib.util.spec_from_file_location(
                    package_name, init, submodule_search_locations=[str(directory)],
                )
                if spec is None or spec.loader is None:
                    raise ImportError(f"Cannot load {package_name} package from {init}")
                package = importlib.util.module_from_spec(spec)
                loader = spec.loader
                sys.modules[package_name] = package
            else:
                package = types.ModuleType(package_name)
                package.__path__ = [str(directory)]
                sys.modules[package_name] = package
            modules.append(package)
            packages.append((package_name, directory, package, loader))
        # Establish every root before any initializer imports another package.
        if variables is not None:
            variables_loader, variables_module = variables
            variables_loader.exec_module(variables_module)
        for _, _, package, loader in packages:
            if loader is not None:
                loader.exec_module(package)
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
            if project_module(name):
                del sys.modules[name]
        sys.modules.update(previous_modules)
        sys.path[:] = previous_path
