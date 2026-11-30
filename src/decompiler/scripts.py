"""
Scripts.txt Decompiler

Parses compiled scripts.txt and outputs scripts IR JSON with symbolized ids.
"""

import re
from typing import List, Iterator

from src.project.text import read_module_text

from src.ir0 import ScriptsFile, Script
from src.decompiler.symbols import ModuleLookup
from src.decompiler.operations import OperationDecompiler


def tokenize(content: str) -> Iterator[str]:
    for token in content.split():
        yield token


class ScriptsDecompiler(OperationDecompiler):
    """Decompile scripts.txt to scripts IR using module symbol tables."""

    def __init__(self, lookup: ModuleLookup):
        self.scripts_file = ScriptsFile()
        super().__init__(lookup)

    def parse(self, content: str) -> ScriptsFile:
        self.scripts_file = ScriptsFile()
        lines = content.strip().split("\n")

        header = lines[0].strip()
        match = re.match(r"scriptsfile version (\d+)", header)
        if not match:
            raise ValueError(f"Invalid scripts.txt header: {header}")
        self.scripts_file.version = int(match.group(1))

        num_scripts = int(lines[1].strip())

        # First pass: collect ordered script ids for call_script mapping.
        script_ids: List[str] = []
        name_idx = 2
        for _ in range(num_scripts):
            name_line = lines[name_idx].strip()
            parts = name_line.rsplit(" ", 1)
            script_ids.append(parts[0])
            name_idx += 2

        # Second pass: parse script blocks.
        line_idx = 2
        for _ in range(num_scripts):
            name_line = lines[line_idx].strip()
            script_name = name_line.rsplit(" ", 1)[0]
            line_idx += 1

            ops_line = lines[line_idx].strip()
            operations = self.parse_operations(tokenize(ops_line), script_ids)
            line_idx += 1

            self.scripts_file.scripts.append(
                Script(
                    id=script_name,
                    operations=operations,
                )
            )

        return self.scripts_file

    def decompile_file(self, input_path: str, output_path: str) -> None:
        content = read_module_text(input_path)

        result = self.parse(content)
        result.save(output_path)
        print(f"Decompiled {len(result.scripts)} scripts to {output_path}")

