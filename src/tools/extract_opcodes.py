"""
Opcode Extractor

Parses header_operations.py to extract opcode definitions.
Creates data/opcodes.json for use by transpiler.
"""

import re
import json
import sys
from pathlib import Path


# Pattern to match opcode definitions like:
# try_begin               =    4  # (try_begin),
# assign                     = 2133    # (assign, <destination>, <value>),
OPCODE_PATTERN = re.compile(
    r'^(\w+)\s*=\s*(\d+)\s*#\s*\(([^)]*)\)',
    re.MULTILINE
)

# Pattern for opcodes with neg| prefix (derived conditions)
# neq                        = neg|eq
NEG_PATTERN = re.compile(
    r'^(\w+)\s*=\s*neg\|(\w+)',
    re.MULTILINE
)


def extract_opcodes(header_path: str) -> dict:
    """Extract opcode definitions from header_operations.py.
    
    Returns:
        Dict mapping opcode number (as string) to info dict.
    """
    with open(header_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    opcodes = {}
    name_to_code = {}
    
    # Extract direct opcode definitions
    for match in OPCODE_PATTERN.finditer(content):
        name = match.group(1)
        code = int(match.group(2))
        signature = match.group(3).strip()
        
        # Parse signature to get param info
        params = [p.strip() for p in signature.split(',') if p.strip()]
        param_count = len(params) - 1  # Exclude the opcode name itself
        if param_count < 0:
            param_count = 0
        
        opcodes[str(code)] = {
            'name': name,
            'params': param_count,
            'signature': signature
        }
        name_to_code[name] = code
    
    # Handle neg| derived opcodes
    for match in NEG_PATTERN.finditer(content):
        derived_name = match.group(1)
        base_name = match.group(2)
        
        if base_name in name_to_code:
            base_code = name_to_code[base_name]
            # neg flag is 0x80000000, but we store base opcode
            # The derived opcode shares the same base code
            if str(base_code) in opcodes:
                # Add as alias
                opcodes[str(base_code)]['aliases'] = opcodes[str(base_code)].get('aliases', [])
                opcodes[str(base_code)]['aliases'].append(derived_name)
    
    return opcodes


def main():
    if len(sys.argv) < 2:
        # Default path
        header_path = r"c:\Users\andac.elmaskaya\Documents\GitHub\Champions-x-Warlords\Module System\header_operations.py"
    else:
        header_path = sys.argv[1]
    
    output_path = Path(__file__).parent.parent / 'data' / 'opcodes.json'
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    print(f"Extracting opcodes from {header_path}...")
    opcodes = extract_opcodes(header_path)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(opcodes, f, indent=2, sort_keys=True)
    
    print(f"Extracted {len(opcodes)} opcodes to {output_path}")


if __name__ == '__main__':
    main()
