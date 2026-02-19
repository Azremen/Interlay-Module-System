"""
Project management utilities for Interlay GUI.
Handles creating, opening, and validating projects.
"""
import os
import shutil
import re
from pathlib import Path


def create_project_structure(project_path: str) -> None:
    """Create the standard project folder structure."""
    folders = ['input', 'ir0', 'src/scripts', 'output', 'interlay']
    for folder in folders:
        Path(project_path, folder).mkdir(parents=True, exist_ok=True)


def copy_interlay_runtime(project_path: str, source_interlay: str) -> None:
    """Copy the interlay runtime to the project folder."""
    dest = Path(project_path) / 'interlay'
    if dest.exists():
        shutil.rmtree(dest)
    
    # Copy all .py files from source interlay
    dest.mkdir(parents=True, exist_ok=True)
    source = Path(source_interlay)
    for py_file in source.glob('*.py'):
        shutil.copy2(py_file, dest / py_file.name)


def validate_project(project_path: str) -> dict:
    """
    Check project state and return info about what exists.
    Returns dict with 'has_ir0', 'has_src', 'ir0_count', 'src_count'.
    """
    path = Path(project_path)
    result = {
        'valid': False,
        'has_ir0': False,
        'has_src': False,
        'ir0_path': None,
        'src_count': 0,
    }
    
    if not path.exists():
        return result
    
    # Check scripts IR
    scripts_ir = path / 'ir0' / 'scripts.json'
    if scripts_ir.exists():
        result['has_ir0'] = True
        result['ir0_path'] = str(scripts_ir)
    
    # Check src
    src_dir = path / 'src' / 'scripts'
    if src_dir.exists():
        py_files = list(src_dir.glob('*.py'))
        result['src_count'] = len(py_files)
        result['has_src'] = result['src_count'] > 0
    
    result['valid'] = result['has_ir0'] or result['has_src']
    return result


def get_project_name(project_path: str) -> str:
    """Get project name from path."""
    return Path(project_path).name


def read_module_name_from_ini(module_root: str) -> str:
    """Read module_name from module.ini and return a safe folder name."""
    ini_path = Path(module_root) / 'module.ini'
    if not ini_path.exists():
        raise FileNotFoundError(f"module.ini not found in {module_root}")

    module_name = None
    with open(ini_path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            stripped = line.strip()
            if not stripped or stripped.startswith('#'):
                continue
            if '=' not in stripped:
                continue
            key, value = stripped.split('=', 1)
            if key.strip().lower() == 'module_name':
                module_name = value.strip()
                break

    if not module_name:
        module_name = Path(module_root).name

    # Keep folder names filesystem-safe and stable.
    safe = re.sub(r'[^a-zA-Z0-9._-]+', '_', module_name).strip('._-')
    return safe or 'module_project'


def find_module_txt_source(module_root: str) -> str | None:
    """Find module txt source folder (module root only)."""
    root = Path(module_root)
    if (root / 'scripts.txt').exists():
        return str(root)
    return None
