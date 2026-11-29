"""
Text resources decompiler.

Parses:
- strings.txt
- quick_strings.txt

And outputs a unified TextResourcesDocument with configurable merge behavior.
"""

from typing import List

from src.decompiler.symbols import ModuleLookup
from src.ir0 import TextEntry, TextResourcesDocument


class TextResourcesDecompiler:
    def __init__(self, lookup: ModuleLookup):
        self.lookup = lookup

    def decompile(self, merge_quick_strings: bool = True) -> TextResourcesDocument:
        lookup = self.lookup
        strings_version, strings_entries = lookup.parse_strings()
        quick_version, quick_entries = lookup.parse_quick_strings()
        first_quick_line = lookup.lines('quick_strings.txt')[0].strip()
        quick_header = first_quick_line.split()[0] if ' version ' in first_quick_line else None

        seen_ids = set()
        merged: List[TextEntry] = []

        for entry in strings_entries:
            if entry.key in seen_ids:
                raise ValueError(f"Duplicate string id in strings.txt: '{entry.localization}'")
            merged.append(entry)
            seen_ids.add(entry.key)

        for entry in quick_entries:
            if entry.key in seen_ids:
                raise ValueError(
                    f"Duplicate id across strings and quick_strings: '{entry.key}'"
                )
            merged.append(entry)
            seen_ids.add(entry.key)

        return TextResourcesDocument(
            strings_version=strings_version,
            quick_strings_version=quick_version,
            quick_strings_header=quick_header,
            merge_quick_strings=merge_quick_strings,
            entries=merged,
        )

    def decompile_module_folder(
        self,
        merge_quick_strings: bool = True,
    ) -> TextResourcesDocument:
        lookup = self.lookup
        lookup.require_files(["strings.txt", "quick_strings.txt"])
        return self.decompile(merge_quick_strings=merge_quick_strings)

