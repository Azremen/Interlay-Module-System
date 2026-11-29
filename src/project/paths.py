"""Project inventory, input import, and standalone runtime installation."""

import json
import shutil
from pathlib import Path

from src.catalog import IR_FILES, PROJECT_FILES, SOURCE_PACKAGES


def create_project_structure(project_path):
    root = Path(project_path)
    for folder in ('input', 'ir0', 'src/scripts', 'output', 'interlay'):
        (root / folder).mkdir(parents=True, exist_ok=True)


def copy_interlay_runtime(project_path, source_interlay):
    destination = Path(project_path) / 'interlay'
    destination.mkdir(parents=True, exist_ok=True)
    for source in Path(source_interlay).glob('*.py'):
        target = destination / source.name
        if source.resolve() != target.resolve():
            shutil.copy2(source, target)


def copy_module_inputs(module_root, project_path):
    destination = Path(project_path) / 'input'
    destination.mkdir(parents=True, exist_ok=True)
    copied = []
    for spec in PROJECT_FILES:
        source = Path(module_root) / spec.filename
        if source.is_file():
            target = destination / spec.filename
            if source.resolve() != target.resolve():
                shutil.copy2(source, target)
            copied.append(target)
    return copied


def copy_ir_documents(selected_ir, project_path):
    source = Path(selected_ir)
    name = source.name
    if name not in IR_FILES:
        data = json.loads(source.read_text(encoding='utf-8'))
        name = 'scripts.json' if 'scripts' in data else data.get('kind', '') + '.json'
        if name not in IR_FILES:
            raise ValueError(f'Unrecognized project IR document: {source}')
    sources = {p.name: p for p in source.parent.iterdir() if p.name in IR_FILES and p.is_file()}
    sources[name] = source
    destination = Path(project_path) / 'ir0'
    destination.mkdir(parents=True, exist_ok=True)
    copied = []
    for filename, path in sources.items():
        target = destination / filename
        if path.resolve() != target.resolve():
            shutil.copy2(path, target)
        copied.append(target)
    return copied


def validate_project(project_path):
    root = Path(project_path)
    documents = [root / 'ir0' / name for name in IR_FILES if (root / 'ir0' / name).is_file()]
    sources = [p for package in SOURCE_PACKAGES for p in (root / 'src' / package).rglob('*.py')
               if p.name != '__init__.py']
    variables = root / 'src' / 'variables.py'
    if variables.is_file():
        sources.append(variables)
    return {
        'valid': bool(documents or sources),
        'has_ir0': bool(documents),
        'has_src': bool(sources),
        'ir0_path': str(documents[0]) if documents else None,
        'ir0_count': len(documents),
        'src_count': len(sources),
        'ir0_files': [str(p) for p in documents],
        'source_files': [str(p) for p in sources],
    }
