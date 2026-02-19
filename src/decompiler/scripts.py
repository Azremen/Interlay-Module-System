"""
Scripts.txt Decompiler

Parses compiled scripts.txt and outputs scripts IR JSON with symbolized ids.
"""

import re
from pathlib import Path
from typing import List, Iterator

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.ir0 import ScriptsFile, Script, Operation, decode_opcode, decode_params
from src.decompiler.symbols import ModuleLookup


def tokenize(content: str) -> Iterator[str]:
    for token in content.split():
        yield token


class ScriptsDecompiler:
    """Decompile scripts.txt to scripts IR using module symbol tables."""

    def __init__(self, lookup: ModuleLookup):
        self.scripts_file = ScriptsFile()
        self.lookup = lookup
        self._string_ids = self.lookup.string_ids()
        self._quick_string_ids = self.lookup.quick_string_ids()

    @staticmethod
    def _raw_param_tag(raw: int) -> int:
        if raw < 0:
            raw = raw & 0xFFFFFFFFFFFFFFFF
        return raw >> 56

    def parse_operations(self, tokens: Iterator[str], script_ids: List[str]) -> List[Operation]:
        operations = []

        total_commands = int(next(tokens))

        for _ in range(total_commands):
            raw_opcode = int(next(tokens))
            param_count = int(next(tokens))
            raw_params = [int(next(tokens)) for _ in range(param_count)]
            typed_params = decode_params(raw_params)

            normalized_params = []
            for raw_param, typed_param in zip(raw_params, typed_params):
                if typed_param.type == "string" and isinstance(typed_param.index, int):
                    tag = self._raw_param_tag(raw_param)
                    if tag == 3 and 0 <= typed_param.index < len(self._string_ids):
                        normalized_params.append({"type": "string", "id": self._string_ids[typed_param.index]})
                        continue
                    if tag == 22 and 0 <= typed_param.index < len(self._quick_string_ids):
                        normalized_params.append({"type": "string", "id": f"!{self._quick_string_ids[typed_param.index]}"})
                        continue

                normalized_params.append(typed_param)

            base_opcode, flags = decode_opcode(raw_opcode)

            # call_script opcode: resolve target index -> script id
            if base_opcode == 1 and normalized_params:
                p0 = normalized_params[0]
                if hasattr(p0, "type") and getattr(p0, "type") == "lit" and isinstance(getattr(p0, "index", None), int):
                    idx = p0.index
                    if 0 <= idx < len(script_ids):
                        normalized_params[0] = {"type": "script", "id": script_ids[idx]}

            operations.append(
                Operation(
                    opcode=base_opcode,
                    flags=flags,
                    params=normalized_params,
                )
            )

        return operations

    def parse(self, content: str) -> ScriptsFile:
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
        with open(input_path, "r", encoding="utf-8") as f:
            content = f.read()

        result = self.parse(content)
        result.save(output_path)
        print(f"Decompiled {len(result.scripts)} scripts to {output_path}")

