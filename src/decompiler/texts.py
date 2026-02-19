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
        merge_quick_strings: bool = True,
    ) -> TextResourcesDocument:
        lookup = self.lookup
        lookup.require_files(["strings.txt", "quick_strings.txt"])
        return self.decompile(merge_quick_strings=merge_quick_strings)

