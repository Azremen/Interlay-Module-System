"""Centralized module lookup/cache for decompilers."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List, Tuple

from src.ir0 import TextEntry, decode_text_value
from src.ir0.variables import GlobalVariablesTable


_STRINGS_HEADER_RE = re.compile(r"^stringsfile version (\d+)$")
_QSTRINGS_HEADER_RE = re.compile(r"^(qstrsfile|quick_stringsfile) version (\d+)$")


def _strip_prefix(value: str, prefix: str) -> str:
    if value.startswith(prefix):
        return value[len(prefix):]
    return value


def _parse_count_line(line: str, source: str) -> int:
    try:
        return int(line.strip())
    except ValueError as exc:
        raise ValueError(f"Invalid record count in {source}: '{line}'") from exc


def _parse_text_line(line: str, source: str) -> Tuple[str, str]:
    parts = line.rstrip("\n").split(" ", 1)
    if len(parts) != 2:
        raise ValueError(f"Invalid text entry in {source}: '{line}'")
    return parts[0], parts[1]


class ModuleLookup:
    """Shared read/parse cache for a module txt folder."""

    def __init__(self, module_root: str):
        self.module_root = Path(module_root)
        self._lines_cache: Dict[str, List[str]] = {}
        self._strings_cache: Tuple[int, List[TextEntry]] | None = None
        self._quick_strings_cache: Tuple[int, List[TextEntry]] | None = None
        self._globals_cache = None
        self._operation_entity_ids = None

    def operation_entity_ids(self):
        if self._operation_entity_ids is None:
            from src.catalog import ENTITY_FORMATS
            self._operation_entity_ids = {
                spec.reference_type: spec.scan_ids(self.path(spec.filename).read_text(encoding='utf-8'))
                for spec in ENTITY_FORMATS.values()
                if spec.reference_type is not None and self.path(spec.filename).exists()
            }
        return self._operation_entity_ids

    def global_variables(self):
        if self._globals_cache is None:
            from src.decompiler.variables import read_names
            self._globals_cache = read_names(self.path('variables.txt'))
        return self._globals_cache

    def path(self, filename: str) -> Path:
        return self.module_root / filename

    def require_files(self, names: List[str]) -> None:
        missing = [name for name in names if not self.path(name).exists()]
        if missing:
            raise FileNotFoundError(
                f"Missing required module files in {self.module_root}: {', '.join(missing)}"
            )

    def lines(self, filename: str) -> List[str]:
        if filename in self._lines_cache:
            return self._lines_cache[filename]

        p = self.path(filename)
        if not p.exists():
            raise FileNotFoundError(f"Missing required file: {p}")

        with open(p, "r", encoding="utf-8") as f:
            lines = [ln.rstrip("\n") for ln in f if ln.strip()]
        self._lines_cache[filename] = lines
        return lines

    def parse_strings(self):
        from src.decompiler.strings import parse
        if self._strings_cache is None:
            self._strings_cache = parse(self.path('strings.txt').read_text(encoding='utf-8'))
        return self._strings_cache

    def parse_quick_strings(self):
        from src.decompiler.quick_strings import parse
        if self._quick_strings_cache is None:
            self._quick_strings_cache = parse(self.path('quick_strings.txt').read_text(encoding='utf-8'))
        return self._quick_strings_cache

    def string_ids(self) -> List[str]:
        _, entries = self.parse_strings()
        return [entry.localization for entry in entries]

    def quick_string_ids(self) -> List[str]:
        _, entries = self.parse_quick_strings()
        return [entry.localization for entry in entries]

    def mission_template_ids(self):
        return self.operation_entity_ids().get('mission_tpl', [])

    def presentation_ids(self):
        return self.operation_entity_ids().get('presentation', [])

    def scene_prop_ids(self):
        return self.operation_entity_ids().get('scene_prop', [])

    def troop_ids(self):
        return self.operation_entity_ids().get('troop', [])
