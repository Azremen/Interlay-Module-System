"""Centralized module lookup/cache for decompilers."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List, Tuple

from src.ir0 import TextEntry, decode_text_value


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

    def parse_strings(self) -> Tuple[int, List[TextEntry]]:
        if self._strings_cache is not None:
            return self._strings_cache

        lines = self.lines("strings.txt")
        if len(lines) < 2:
            raise ValueError("Invalid strings.txt (too short)")

        header_match = _STRINGS_HEADER_RE.match(lines[0].strip())
        if not header_match:
            raise ValueError(f"Invalid strings header: '{lines[0]}'")

        version = int(header_match.group(1))
        expected_count = _parse_count_line(lines[1], "strings.txt")

        entries: List[TextEntry] = []
        for line in lines[2:]:
            sid, sval = _parse_text_line(line, "strings.txt")
            sid = _strip_prefix(sid, "str_")
            entries.append(TextEntry(id=len(entries), localization=sid, value=decode_text_value(sval)))

        if len(entries) != expected_count:
            raise ValueError(
                "strings count mismatch in strings.txt: "
                f"header={expected_count}, parsed={len(entries)}"
            )

        self._strings_cache = (version, entries)
        return self._strings_cache

    def parse_quick_strings(self) -> Tuple[int, List[TextEntry]]:
        if self._quick_strings_cache is not None:
            return self._quick_strings_cache

        lines = self.lines("quick_strings.txt")
        if not lines:
            raise ValueError("Invalid quick_strings.txt (empty)")

        first = lines[0].strip()
        body_start = 1
        version = 1

        header_match = _QSTRINGS_HEADER_RE.match(first)
        if header_match:
            version = int(header_match.group(2))
            if len(lines) < 2:
                raise ValueError("Invalid quick_strings.txt (missing count)")
            expected_count = _parse_count_line(lines[1], "quick_strings.txt")
            body_start = 2
        else:
            expected_count = _parse_count_line(first, "quick_strings.txt")

        entries: List[TextEntry] = []
        for line in lines[body_start:]:
            qid, qval = _parse_text_line(line, "quick_strings.txt")
            qid = _strip_prefix(qid, "qstr_")
            entries.append(TextEntry(id=len(entries), localization=qid,
                                     value=decode_text_value(qval), kind="quick_string"))

        if len(entries) != expected_count:
            raise ValueError(
                "quick strings count mismatch in quick_strings.txt: "
                f"header={expected_count}, parsed={len(entries)}"
            )

        self._quick_strings_cache = (version, entries)
        return self._quick_strings_cache

    def string_ids(self) -> List[str]:
        _, entries = self.parse_strings()
        return [entry.localization for entry in entries]

    def quick_string_ids(self) -> List[str]:
        _, entries = self.parse_quick_strings()
        return [entry.localization for entry in entries]
