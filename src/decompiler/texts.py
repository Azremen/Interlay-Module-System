"""
Text resources decompiler.

Parses:
- strings.txt
- quick_strings.txt

And outputs a unified TextResourcesDocument with configurable merge behavior.
"""

import re
import sys
from pathlib import Path
from typing import List, Tuple

from src.ir0 import TextEntry, TextResourcesDocument


_STRINGS_HEADER_RE = re.compile(r"^stringsfile version (\d+)$")
_QSTRINGS_HEADER_RE = re.compile(r"^(qstrsfile|quick_stringsfile) version (\d+)$")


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


def _strip_prefix(value: str, prefix: str) -> str:
    if value.startswith(prefix):
        return value[len(prefix):]
    return value


def parse_strings_txt(path: str) -> Tuple[int, List[TextEntry]]:
    with open(path, "r", encoding="utf-8") as f:
        lines = [ln.rstrip("\n") for ln in f if ln.strip()]

    if len(lines) < 2:
        raise ValueError(f"Invalid strings file (too short): {path}")

    header_match = _STRINGS_HEADER_RE.match(lines[0].strip())
    if not header_match:
        raise ValueError(f"Invalid strings header: '{lines[0]}'")

    version = int(header_match.group(1))
    expected_count = _parse_count_line(lines[1], path)

    entries: List[TextEntry] = []
    for line in lines[2:]:
        sid, sval = _parse_text_line(line, path)
        sid = _strip_prefix(sid, "str_")
        entries.append(
            TextEntry(
                id=sid,
                value=sval,
            )
        )

    if len(entries) != expected_count:
        raise ValueError(
            f"strings count mismatch in {path}: header={expected_count}, parsed={len(entries)}"
        )

    return version, entries


def parse_quick_strings_txt(path: str) -> Tuple[int, List[TextEntry]]:
    with open(path, "r", encoding="utf-8") as f:
        lines = [ln.rstrip("\n") for ln in f if ln.strip()]

    if not lines:
        raise ValueError(f"Invalid quick strings file (empty): {path}")

    first = lines[0].strip()
    body_start = 1
    version = 1

    header_match = _QSTRINGS_HEADER_RE.match(first)
    if header_match:
        version = int(header_match.group(2))
        if len(lines) < 2:
            raise ValueError(f"Invalid quick strings file (missing count): {path}")
        expected_count = _parse_count_line(lines[1], path)
        body_start = 2
    else:
        expected_count = _parse_count_line(first, path)

    entries: List[TextEntry] = []
    for line in lines[body_start:]:
        qid, qval = _parse_text_line(line, path)
        qid = _strip_prefix(qid, "qstr_")
        entries.append(
            TextEntry(
                id=f"!{qid}",
                value=qval,
            )
        )

    if len(entries) != expected_count:
        raise ValueError(
            f"quick strings count mismatch in {path}: header={expected_count}, parsed={len(entries)}"
        )

    return version, entries


class TextResourcesDecompiler:
    def decompile(
        self,
        strings_path: str,
        quick_strings_path: str,
        merge_quick_strings: bool = True,
    ) -> TextResourcesDocument:
        strings_version, strings_entries = parse_strings_txt(strings_path)
        quick_version, quick_entries = parse_quick_strings_txt(quick_strings_path)

        seen_ids = set()
        merged: List[TextEntry] = []

        for entry in strings_entries:
            if entry.id in seen_ids:
                raise ValueError(f"Duplicate string id in strings.txt: '{entry.id}'")
            merged.append(entry)
            seen_ids.add(entry.id)

        for entry in quick_entries:
            if entry.id in seen_ids:
                raise ValueError(
                    f"Duplicate id across strings and quick_strings: '{entry.id}'"
                )
            if merge_quick_strings:
                merged.append(
                    TextEntry(
                        id=entry.id,
                        value=entry.value,
                    )
                )
            else:
                merged.append(entry)
            seen_ids.add(entry.id)

        return TextResourcesDocument(
            strings_version=strings_version,
            quick_strings_version=quick_version,
            merge_quick_strings=merge_quick_strings,
            entries=merged,
        )

    def decompile_module_folder(
        self,
        module_folder: str,
        merge_quick_strings: bool = True,
    ) -> TextResourcesDocument:
        root = Path(module_folder)
        strings_path = root / "strings.txt"
        quick_strings_path = root / "quick_strings.txt"

        if not strings_path.exists():
            raise FileNotFoundError(f"Missing strings.txt in {module_folder}")
        if not quick_strings_path.exists():
            raise FileNotFoundError(f"Missing quick_strings.txt in {module_folder}")

        return self.decompile(
            str(strings_path),
            str(quick_strings_path),
            merge_quick_strings=merge_quick_strings,
        )


def main() -> None:
    if len(sys.argv) < 3:
        print(
            "Usage: python -m src.decompiler.texts <module_folder> <output.json> "
            "[--keep-quick-strings]"
        )
        sys.exit(1)

    module_folder = sys.argv[1]
    output_path = sys.argv[2]
    merge_quick_strings = "--keep-quick-strings" not in sys.argv[3:]

    decompiler = TextResourcesDecompiler()
    doc = decompiler.decompile_module_folder(
        module_folder=module_folder,
        merge_quick_strings=merge_quick_strings,
    )
    doc.save(output_path)

    mode = "merged" if merge_quick_strings else "kept-separate"
    print(f"Decompiled {len(doc.entries)} text entries ({mode}) to {output_path}")


if __name__ == "__main__":
    main()
