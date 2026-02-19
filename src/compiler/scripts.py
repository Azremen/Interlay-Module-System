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
import json
from pathlib import Path

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.ir0 import ScriptsFile, encode_opcode, encode_param, Param


class ScriptsCompiler:
    """Compile IR0 to scripts.txt format."""
    
    def __init__(self):
        self._string_to_index = {}
        self._qstring_to_index = {}
        self._script_to_index = {}

    def load_text_maps(self, texts_json_path: str | None):
        self._string_to_index = {}
        self._qstring_to_index = {}
        if not texts_json_path:
            return
        p = Path(texts_json_path)
        if not p.exists():
            return
        with open(p, 'r', encoding='utf-8') as f:
            data = json.load(f)
        entries = data.get('entries', [])
        s_idx = 0
        q_idx = 0
        for entry in entries:
            rid = entry.get('id')
            if not isinstance(rid, str):
                continue
            if rid.startswith('!'):
                key = rid[1:]
                if key not in self._qstring_to_index:
                    self._qstring_to_index[key] = q_idx
                    q_idx += 1
            else:
                if rid not in self._string_to_index:
                    self._string_to_index[rid] = s_idx
                    s_idx += 1

    def load_script_map(self, scripts_file: ScriptsFile):
        self._script_to_index = {}
        for idx, script in enumerate(scripts_file.scripts):
            self._script_to_index[script.id] = idx

    def _encode_param_with_text_ids(self, param):
        if isinstance(param, Param):
            if param.type == 'script' and isinstance(param.index, str):
                if param.index not in self._script_to_index:
                    raise ValueError(f"Unknown script id: {param.index}")
                return self._script_to_index[param.index]
            if param.type == 'string' and isinstance(param.index, str):
                rid = param.index
                if rid.startswith('!'):
                    key = rid[1:]
                    if key not in self._qstring_to_index:
                        raise ValueError(f"Unknown quick string id: {rid}")
                    return (22 << 56) | self._qstring_to_index[key]
                if rid not in self._string_to_index:
                    raise ValueError(f"Unknown string id: {rid}")
                return (3 << 56) | self._string_to_index[rid]
            return encode_param(param)
        if hasattr(param, 'type'):
            ptype = getattr(param, 'type')
            pindex = getattr(param, 'index', None)
            if ptype == 'script' and isinstance(pindex, str):
                if pindex not in self._script_to_index:
                    raise ValueError(f"Unknown script id: {pindex}")
                return self._script_to_index[pindex]
            if ptype == 'string' and isinstance(pindex, str):
                if pindex.startswith('!'):
                    key = pindex[1:]
                    if key not in self._qstring_to_index:
                        raise ValueError(f"Unknown quick string id: {pindex}")
                    return (22 << 56) | self._qstring_to_index[key]
                if pindex not in self._string_to_index:
                    raise ValueError(f"Unknown string id: {pindex}")
                return (3 << 56) | self._string_to_index[pindex]
            return encode_param(param)
        if isinstance(param, dict) and 'type' in param and 'id' in param:
            ptype = param['type']
            rid = param['id']
            if ptype == 'script':
                if rid not in self._script_to_index:
                    raise ValueError(f"Unknown script id: {rid}")
                return self._script_to_index[rid]
            if ptype == 'string':
                if rid.startswith('!'):
                    key = rid[1:]
                    if key not in self._qstring_to_index:
                        raise ValueError(f"Unknown quick string id: {rid}")
                    return (22 << 56) | self._qstring_to_index[key]
                if rid not in self._string_to_index:
                    raise ValueError(f"Unknown string id: {rid}")
                return (3 << 56) | self._string_to_index[rid]
        return param

    def compile_operations(self, operations: list) -> str:
        """Compile operations list to space-separated integer string."""
        parts = [str(len(operations))]
        
        for op in operations:
            raw_opcode = encode_opcode(op.opcode, op.flags)
            parts.append(str(raw_opcode))
            parts.append(str(len(op.params)))
            for param in op.params:
                # Handle both Param objects and raw ints
                raw_param = self._encode_param_with_text_ids(param)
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
    
    def compile_file(self, input_path: str, output_path: str, texts_json_path: str | None = None) -> None:
        """Compile IR0 JSON file to scripts.txt."""
        self.load_text_maps(texts_json_path)
        scripts_file = ScriptsFile.load(input_path)
        self.load_script_map(scripts_file)
        result = self.compile(scripts_file)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(result)
        
        print(f"Compiled {len(scripts_file.scripts)} scripts to {output_path}")


def main():
    if len(sys.argv) < 3:
        print("Usage: python -m src.compiler.scripts <input.json> <output.txt> [texts.json]")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    texts_path = sys.argv[3] if len(sys.argv) >= 4 else None
    
    compiler = ScriptsCompiler()
    compiler.compile_file(input_path, output_path, texts_json_path=texts_path)


if __name__ == "__main__":
    main()
