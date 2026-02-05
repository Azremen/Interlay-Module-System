"""
Project management utilities for Interlay GUI.
Handles creating, opening, and validating projects.
"""
import os
import shutil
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
    
    # Check IR0
    ir0_file = path / 'ir0' / 'ir0.json'
    compiled_ir0 = path / 'ir0' / 'compiled_ir0.json'
    if ir0_file.exists():
        result['has_ir0'] = True
        result['ir0_path'] = str(ir0_file)
    elif compiled_ir0.exists():
        result['has_ir0'] = True
        result['ir0_path'] = str(compiled_ir0)
    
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
