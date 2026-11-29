"""
Script Transpiler - IR0 to Python

Converts IR0 JSON scripts to Python class files.
Uses imported operations and variable managers for clean output.
Supports logic grouping (this_or_next) and negation (n.op).
Supports symbol resolution for script references.
"""

import json
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

# Load opcode database
_OPCODES: Optional[Dict] = None


def get_opcodes() -> Dict:
    """Load opcode database (lazy loading)."""
    global _OPCODES
    if _OPCODES is None:
        opcodes_path = Path(__file__).parent.parent / 'data' / 'opcodes.json'
        with open(opcodes_path, 'r', encoding='utf-8') as f:
            _OPCODES = json.load(f)
    return _OPCODES


def get_opcode_name(code: int) -> str:
    """Get operation name from opcode number."""
    opcodes = get_opcodes()
    info = opcodes.get(str(code))
    if info:
        return info['name']
    return f'op_{code}'


# Entity type to manager name mapping
ENTITY_MANAGERS = {
    'string': 'string',
    'item': 'item',
    'troop': 'troop',
    'faction': 'faction',
    'quest': 'quest',
    'party_tpl': 'party_template',
    'party': 'party',
    'scene': 'scene',
    'mission_tpl': 'mission_template',
    'menu': 'menu',
    'script': 'script',
    'particle': 'particle',
    'scene_prop': 'scene_prop',
    'sound': 'sound',
    'map_icon': 'map_icon',
    'skill': 'skill',
    'mesh': 'mesh',
    'presentation': 'presentation',
    'qstr': 'quick_string',
    'track': 'track',
    'tableau': 'tableau',
    'animation': 'animation',
}



def format_param(
    param: dict | int,
    script_map: Optional[Dict[int, str]] = None,
    text_map: Optional[Dict[str, Tuple[str, str]]] = None,
) -> Tuple[str, Set[str], Set[str]]:
    """Format a typed parameter for Python output.
    
    Args:
        param: Parameter dictionary from IR0.
        script_map: Optional mapping of script index to script ID.
    
    Returns:
        Tuple of (formatted_string, var_imports, ref_imports)
        
        Script and text imports carry tagged module/symbol descriptions.
    """
    if isinstance(param, int):
        return str(param), set(), set()
    ptype = param.get('type', 'lit')
    index = param.get('index', 0)
    pid = param.get('id')
    
    var_imports = set()
    ref_imports = set()
    
    if ptype == 'lit':
        return str(index), var_imports, ref_imports
    elif ptype == 'local':
        var_imports.add('l')
        return f'l.local_{index}', var_imports, ref_imports
    elif ptype == 'global':
        var_imports.add('g')
        return f'g.global_{index}', var_imports, ref_imports
    elif ptype == 'reg':
        var_imports.add('reg')
        return f'reg.r{index}', var_imports, ref_imports
    elif ptype == 'script' and isinstance(pid, str):
        alias = f'script_{pid}'
        ref_imports.add(f'script::{pid}::{alias}')
        return alias, var_imports, ref_imports
    elif ptype == 'script' and script_map and index in script_map:
        # Resolve script reference by filename-derived alias.
        script_id = script_map[index]
        alias = f'script_{script_id}'
        ref_imports.add(f'script::{script_id}::{alias}')
        return alias, var_imports, ref_imports
    elif ptype == 'string' and isinstance(pid, str):
        if text_map and pid in text_map:
            module, symbol = text_map[pid]
            ref_imports.add(f'text::{module}::{symbol}')
            return symbol, var_imports, ref_imports
        ref_imports.add('string')
        return f"string[{pid!r}]", var_imports, ref_imports
    else:
        # Entity reference - map to manager name
        manager = ENTITY_MANAGERS.get(ptype, ptype)
        ref_imports.add(manager)
        return f'{manager}[{index}]', var_imports, ref_imports


class ScriptTranspiler:
    """Transpile IR0 scripts to Python class files."""
    
    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        # Map of index -> script_id built during transpilation
        self.script_map: Dict[int, str] = {}
        self.text_map: Dict[str, Tuple[str, str]] = {}
        
    # Loop operations that open a block and require end_try (or handled as such)
    LOOP_OPS = {
        'try_for_range', 'try_for_range_backwards', 'try_for_parties', 
        'try_for_agents', 'try_for_prop_instances', 'try_for_players',
        'try_for_dict_keys'
    }

    def analyze_script(self, script: dict) -> Tuple[Set[str], Set[str], Set[str], Set[str]]:
        """Analyze script to collect required imports."""
        operations = script.get('operations', [])
        
        op_names = set()
        var_imports = set()
        ref_imports = set()
        logic_imports = set()
        
        for op in operations:
            opcode = op.get('opcode', 0)
            op_name = get_opcode_name(opcode)
            
            # Move control flow ops to logic imports
            if op_name in ('try_begin', 'else_try'):
                logic_imports.add('try_begin' if op_name == 'try_begin' else 'else_try')
            elif op_name in self.LOOP_OPS:
                logic_imports.add(op_name)
            elif op_name != 'try_end':
                op_names.add(op_name)
            
            flags = op.get('flags', [])
            if 'neg' in flags:
                logic_imports.add('n')
            if 'this_or_next' in flags:
                logic_imports.add('this_or_next')
            
            for param in op.get('params', []):
                _, vi, ri = format_param(param, self.script_map, self.text_map)
                var_imports.update(vi)
                ref_imports.update(ri)
        
        return op_names, var_imports, ref_imports, logic_imports

    def transpile_operation(self, op: dict) -> Tuple[str, Set[str], Set[str]]:
        """Convert a single operation to Python code."""
        opcode = op.get('opcode', 0)
        flags = op.get('flags', [])
        params = op.get('params', [])
        
        op_name = get_opcode_name(opcode)
        
        param_strs = []
        var_imports = set()
        ref_imports = set()
        
        for p in params:
            pstr, vi, ri = format_param(p, self.script_map, self.text_map)
            param_strs.append(pstr)
            var_imports.update(vi)
            ref_imports.update(ri)
        
        params_joined = ', '.join(param_strs)
        
        prefix = ''
        if 'neg' in flags:
            prefix = 'n.'
        
        if params_joined:
            code = f'{prefix}{op_name}({params_joined})'
        else:
            code = f'{prefix}{op_name}()'
        
        return code, var_imports, ref_imports

    def transpile_block(self, operations: list, start_index: int, indentation: str, stop_on_else: bool = False) -> Tuple[List[str], int, int]:
        """Recursively transpile a block of operations.
        Returns: (lines, next_index, exit_reason)
        Exit Reasons: 0=EOF, 1=END_TRY, 2=ELSE_TRY
        """
        lines = []
        i = start_index
        while i < len(operations):
            op = operations[i]
            op_name = get_opcode_name(op.get('opcode', 0))
            
            # Handle control flow
            if op_name == 'try_begin' or op_name in self.LOOP_OPS:
                 code, _, _ = self.transpile_operation(op)
                 lines.append(f'{indentation}with {code}:')
                 # Both try_begin and loops can contain else_try branches.
                 block_lines, next_idx, reason = self.transpile_block(operations, i + 1, indentation + '    ', stop_on_else=True)
                 if not block_lines or all(line.strip().startswith('#') for line in block_lines):
                     lines.append(f'{indentation}    pass')
                 lines.extend(block_lines)
                 i = next_idx
                 
                 # Check for chained else_try blocks that belong to THIS try sequence
                 # We loop as long as the previous block ended with ELSE_TRY (reason == 2)
                 last_reason = reason
                 while last_reason == 2: # 2 = ELSE_TRY
                     # Verify we indeed have an else_try at i
                     if i < len(operations):
                         next_op = operations[i]
                         if get_opcode_name(next_op.get('opcode', 0)) == 'else_try':
                             lines.append(f'{indentation}with else_try():')
                             # Recurse for else block
                             block_lines, next_idx, reason = self.transpile_block(operations, i + 1, indentation + '    ', stop_on_else=True)
                             if not block_lines or all(line.strip().startswith('#') for line in block_lines):
                                 lines.append(f'{indentation}    pass')
                             lines.extend(block_lines)
                             i = next_idx
                             last_reason = reason
                         else:
                             # Mismatch between reason and actual op? Should not happen if logic is correct
                             break
                     else:
                         break
                 
                 continue
            
            elif op_name == 'else_try':
                 if stop_on_else:
                     # This else_try belongs to our parent's try_begin chain. Return control.
                     return lines, i, 2 # Reason 2 = ELSE_TRY
                 else:
                     # Unexpected else_try (orphan). Treat as new block start.
                     lines.append(f'{indentation}with else_try():')
                     block_lines, next_idx, reason = self.transpile_block(operations, i + 1, indentation + '    ', stop_on_else=True)
                     if not block_lines or all(line.strip().startswith('#') for line in block_lines):
                         lines.append(f'{indentation}    pass')
                     lines.extend(block_lines)
                     i = next_idx
                     
                     # If the orphan block ended because of another else_try, let the main loop handle it
                     # because reason=2 will just fall through to the next iteration.
                     continue
                 
            elif op_name == 'try_end':
                 # End of block. Emit comment for debugging and return index + 1
                 lines.append(f'{indentation[:-4]}# end_try')
                 return lines, i + 1, 1 # Reason 1 = END_TRY
            
            # Handle this_or_next logic (locally)
            flags = op.get('flags', [])
            if 'this_or_next' in flags:
                lines.append(f'{indentation}with this_or_next():')
                while i < len(operations):
                    curr_op = operations[i]
                    curr_flags = curr_op.get('flags', [])
                    
                    code, _, _ = self.transpile_operation(curr_op)
                    lines.append(f'{indentation}    {code}')
                    
                    i += 1
                    if 'this_or_next' not in curr_flags:
                        break
            else:
                code, _, _ = self.transpile_operation(op)
                lines.append(f'{indentation}{code}')
                i += 1
            
        return lines, i, 0 # Reason 0 = EOF

    def transpile_script(self, script: dict) -> str:
        """Convert a script to a Python class definition."""
        script_id = script.get('id', 'unknown')
        return self.transpile_class(
            f'script_{script_id}', 'interlay.script', 'Script',
            {'ID': str(script.get('index', -1))}, [('run', script.get('operations', []))],
        )

    def transpile_class(self, class_name, base_module, base_class, attributes, blocks,
                        extra_imports=(), script_package='.'):
        """Render script and trigger classes through one operation-source path."""
        operations = [operation for _, block in blocks for operation in block]
        op_names, var_imports, ref_imports, logic_imports = self.analyze_script({'operations': operations})
        
        lines = []
        
        if op_names:
            sorted_ops = sorted(op_names)
            if len(sorted_ops) <= 6:
                lines.append(f'from interlay.ops import {", ".join(sorted_ops)}')
            else:
                lines.append('from interlay.ops import (')
                for i in range(0, len(sorted_ops), 6):
                    chunk = sorted_ops[i:i+6]
                    lines.append(f'    {", ".join(chunk)},')
                lines.append(')')
        
        if logic_imports:
             lines.append(f'from interlay.logic import {", ".join(sorted(logic_imports))}')

        if var_imports:
            lines.append(f'from interlay.vars import {", ".join(sorted(var_imports))}')
            
        lines.append(f'from {base_module} import {", ".join([base_class, *extra_imports])}')
        
        # Handle Entity Reference imports (excluding scripts which we import locally)
        other_refs = []
        text_refs = []
        
        for ref in ref_imports:
            if ref.startswith('script::'):
                continue  # Imported inside the method that references the script.
            elif ref.startswith('text::'):
                _, module, symbol = ref.split('::')
                text_refs.append((module, symbol))
            else:
                other_refs.append(ref)
        
        if other_refs:
            lines.append(f'from interlay.refs import {", ".join(sorted(other_refs))}')
        for module, symbol in sorted(text_refs):
            lines.append(f'from {module} import {symbol}')
        
        lines.extend([
            '',
            '',
            f'class {class_name}({base_class}):',
        ])
        for name, value in attributes.items():
            lines.append(f'    {name} = {value}')
        for method, block in blocks:
            lines.extend(['', f'    def {method}(self):'])
            _, _, method_refs, _ = self.analyze_script({'operations': block})
            script_refs = [ref.split('::')[1:] for ref in method_refs if ref.startswith('script::')]
            for s_id, s_alias in sorted(script_refs):
                lines.append(f'        from {script_package}{s_id} import {s_alias}')
            if script_refs:
                lines.append('')
            if not block:
                lines.append('        pass')
            else:
                block_lines, _, _ = self.transpile_block(block, 0, '        ')
                lines.extend(block_lines)
        
        lines.append('')
        return '\n'.join(lines)
    
    def transpile_file(self, ir0_path: str) -> None:
        """Transpile all scripts from IR0 JSON file to Python files."""
        with open(ir0_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        scripts = data.get('scripts', [])
        self.text_map.clear()
        texts_path = Path(ir0_path).parent / 'texts.json'
        if texts_path.exists():
            from src.transpiler.texts import TextTranspiler
            self.text_map = TextTranspiler(str(self.output_dir)).transpile_file(str(texts_path))
        
        # Phase 1: Build script map
        self.script_map.clear()
        for idx, script in enumerate(scripts):
            self.script_map[idx] = script.get('id', f'script_{idx}')
            
        scripts_dir = self.output_dir / 'scripts'
        scripts_dir.mkdir(parents=True, exist_ok=True)
        
        # Phase 2: Transpile scripts
        script_names = []
        for idx, script in enumerate(scripts):
            script_id = script.get('id', 'unknown')
            script['index'] = idx  # Inject index
            filename = f'{script_id}.py'
            
            content = self.transpile_script(script)
            
            filepath = scripts_dir / filename
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            script_names.append(script_id)
        
        self._create_scripts_init(scripts_dir, script_names)
        print(f'Transpiled {len(scripts)} scripts to {scripts_dir}')
        if any((Path(ir0_path).parent / f'{kind}.json').exists() for kind in ('simple_triggers', 'triggers')):
            from src.transpiler.triggers import TriggerTranspiler
            triggers = TriggerTranspiler(str(self.output_dir))
            triggers.script_map = self.script_map.copy()
            triggers.text_map = self.text_map.copy()
            triggers.transpile_documents(Path(ir0_path).parent)
    
    def _create_scripts_init(self, scripts_dir: Path, script_names: List[str]) -> None:
        """Create __init__.py for the scripts package."""
        lines = ['"""Generated script modules."""', '']
        for name in script_names[:50]:
            lines.append(f'from .{name} import script_{name}')
        if len(script_names) > 50:
            lines.append(f'# ... and {len(script_names) - 50} more scripts')
        lines.append('')
        
        init_path = scripts_dir / '__init__.py'
        with open(init_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
        
        pkg_init = self.output_dir / '__init__.py'
        if not pkg_init.exists():
            with open(pkg_init, 'w', encoding='utf-8') as f:
                f.write('"""Generated module package."""\n')
