"""
Scripts.txt Compiler

Compiles IR0 JSON back to scripts.txt format.

Output format:
    scriptsfile version 1
    <num_scripts>
    <script_name> -1
     <total_commands> <opcode> <param_count> <params...> ...
    ...
"""

import sys
from pathlib import Path

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.ir0 import ScriptsFile, encode_opcode, encode_param, Param


class ScriptsCompiler:
    """Compile IR0 to scripts.txt format."""
    
    def compile_operations(self, operations: list) -> str:
        """Compile operations list to space-separated integer string."""
        parts = [str(len(operations))]
        
        for op in operations:
            raw_opcode = encode_opcode(op.opcode, op.flags)
            parts.append(str(raw_opcode))
            parts.append(str(len(op.params)))
            for param in op.params:
                # Handle both Param objects and raw ints
                if isinstance(param, Param):
                    raw_param = encode_param(param)
                elif hasattr(param, 'type'):  # Duck typing for Param-like
                    raw_param = encode_param(param)
                else:
                    raw_param = param
                parts.append(str(raw_param))
        
        return ' '.join(parts)
    
    def compile(self, scripts_file: ScriptsFile) -> str:
        """Compile ScriptsFile IR0 to scripts.txt format."""
        lines = []
        
        # Header
        lines.append(f"scriptsfile version {scripts_file.version}")
        lines.append(str(len(scripts_file.scripts)))
        
        # Scripts
        for script in scripts_file.scripts:
            lines.append(f"{script.id} -1")
            ops_str = self.compile_operations(script.operations)
            lines.append(f" {ops_str} ")
        
        return '\n'.join(lines)
    
    def compile_file(self, input_path: str, output_path: str) -> None:
        """Compile IR0 JSON file to scripts.txt."""
        scripts_file = ScriptsFile.load(input_path)
        result = self.compile(scripts_file)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(result)
        
        print(f"Compiled {len(scripts_file.scripts)} scripts to {output_path}")


def main():
    if len(sys.argv) < 3:
        print("Usage: python -m src.compiler.scripts <input.json> <output.txt>")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    
    compiler = ScriptsCompiler()
    compiler.compile_file(input_path, output_path)


if __name__ == "__main__":
    main()
