"""
Project management utilities for Interlay GUI.
Handles creating, opening, and validating projects.
"""
import re
from pathlib import Path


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
