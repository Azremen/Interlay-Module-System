"""
Scripts.txt Decompiler

Parses compiled scripts.txt and outputs IR0 JSON.

Format of scripts.txt:
    scriptsfile version 1
    <num_scripts>
    <script_name> -1
     <total_commands> <opcode> <param_count> <params...> ...
    ...
"""

import sys
import re
from pathlib import Path
from typing import List, Iterator

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.ir0 import ScriptsFile, Script, Operation, decode_opcode, decode_params


def tokenize(content: str) -> Iterator[str]:
    """Yield whitespace-separated tokens from content."""
    for token in content.split():
        yield token


class ScriptsDecompiler:
    """Decompile scripts.txt to IR0."""
    
    def __init__(self):
        self.scripts_file = ScriptsFile()
    
    def parse_operations(self, tokens: Iterator[str]) -> List[Operation]:
        """Parse operation block from token stream.
        
        Format: <total_commands> <opcode> <param_count> <params...> ...
        """
        operations = []
        
        total_commands = int(next(tokens))
        
        for _ in range(total_commands):
            raw_opcode = int(next(tokens))
            param_count = int(next(tokens))
            raw_params = [int(next(tokens)) for _ in range(param_count)]
            typed_params = decode_params(raw_params)
            
            base_opcode, flags = decode_opcode(raw_opcode)
            operations.append(Operation(
                opcode=base_opcode,
                flags=flags,
                params=typed_params
            ))
        
        return operations
    
    def parse(self, content: str) -> ScriptsFile:
        """Parse scripts.txt content to ScriptsFile IR0."""
        lines = content.strip().split('\n')
        
        # Parse header
        header = lines[0].strip()
        match = re.match(r'scriptsfile version (\d+)', header)
        if not match:
            raise ValueError(f"Invalid scripts.txt header: {header}")
        self.scripts_file.version = int(match.group(1))
        
        # Parse script count
        num_scripts = int(lines[1].strip())
        
        # Parse scripts (each script is 2 lines: name + operations)
        line_idx = 2
        for _ in range(num_scripts):
            # Script name line: "script_name -1"
            name_line = lines[line_idx].strip()
            parts = name_line.rsplit(' ', 1)
            script_name = parts[0]
            line_idx += 1
            
            # Operations line
            ops_line = lines[line_idx].strip()
            tokens = tokenize(ops_line)
            operations = self.parse_operations(tokens)
            line_idx += 1
            
            self.scripts_file.scripts.append(Script(
                id=script_name,
                operations=operations
            ))
        
        return self.scripts_file
    
    def decompile_file(self, input_path: str, output_path: str) -> None:
        """Decompile scripts.txt file to IR0 JSON."""
        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        result = self.parse(content)
        result.save(output_path)
        print(f"Decompiled {len(result.scripts)} scripts to {output_path}")


def main():
    if len(sys.argv) < 3:
        print("Usage: python -m src.decompiler.scripts <input.txt> <output.json>")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    
    decompiler = ScriptsDecompiler()
    decompiler.decompile_file(input_path, output_path)


if __name__ == "__main__":
    main()
