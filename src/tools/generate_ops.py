"""
Operations Generator

Generates ops.py from opcodes.json with all operations as stub functions.
"""

import json
import re
import sys
from pathlib import Path


def sanitize_name(name: str) -> str:
    """Ensure name is a valid Python identifier."""
    # Replace any non-alphanumeric chars with underscore
    name = re.sub(r'[^a-zA-Z0-9_]', '_', name)
    # Ensure doesn't start with number
    if name and name[0].isdigit():
        name = '_' + name
    return name


def generate_ops(opcodes_path: str, output_path: str) -> None:
    """Generate ops.py from opcodes.json."""
    
    with open(opcodes_path, 'r', encoding='utf-8') as f:
        opcodes = json.load(f)
    
    lines = [
        '"""',
        'Operations Module',
        '',
        'Auto-generated from opcodes.json.',
        'Contains all 1423+ operations as callable functions.',
        '',
        'Each operation is a stub that can be:',
        '1. Used for code generation (transpiler output)',
        '2. Traced for analysis',
        '3. Executed in a runtime environment (future)',
        '"""',
        '',
        'from typing import Any, Union',
        'from .vars import VarRef',
        'from .refs import EntityRef',
        '',
        '',
        '# Type alias for parameters',
        'Param = Union[int, VarRef, EntityRef]',
        '',
        '',
        '# --- Operations ---',
        '',
    ]
    
    # Group by opcode number for consistent ordering
    sorted_codes = sorted(opcodes.keys(), key=lambda x: int(x))
    
    generated_names = set()
    
    for code in sorted_codes:
        info = opcodes[code]
        name = sanitize_name(info['name'])
        
        # Skip if already generated (some opcodes share names)
        if name in generated_names:
            continue
        generated_names.add(name)
        
        param_count = info.get('params', 0)
        signature = info.get('signature', '')
        
        # Generate parameter list
        if param_count == 0:
            params = ''
        else:
            params = ', '.join(f'p{i}: Param = 0' for i in range(param_count))
        
        # Build function
        lines.append(f'def {name}({params}) -> None:')
        if signature:
            # Clean up signature for docstring
            sig_clean = signature.replace('<', '').replace('>', '')
            lines.append(f'    """{sig_clean}"""')
        lines.append('    pass')
        lines.append('')
    
    # Write output
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    
    print(f'Generated {len(generated_names)} operation stubs to {output_path}')


def main():
    # Default paths
    base_dir = Path(__file__).parent.parent
    opcodes_path = base_dir / 'data' / 'opcodes.json'
    output_path = base_dir / 'interlay' / 'ops.py'
    
    if len(sys.argv) >= 3:
        opcodes_path = sys.argv[1]
        output_path = sys.argv[2]
    
    generate_ops(str(opcodes_path), str(output_path))


if __name__ == '__main__':
    main()
