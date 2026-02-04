"""
Scripts Transpiler CLI

Usage:
    python -m src.transpiler.scripts <ir0_json_path> <output_dir>
"""

import sys
from pathlib import Path

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.transpiler import ScriptTranspiler


def main():
    if len(sys.argv) < 3:
        print("Usage: python -m src.transpiler.scripts <ir0_json> <output_dir>")
        sys.exit(1)
    
    ir0_path = sys.argv[1]
    output_dir = sys.argv[2]
    
    transpiler = ScriptTranspiler(output_dir)
    transpiler.transpile_file(ir0_path)


if __name__ == '__main__':
    main()
