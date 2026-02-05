import os
import sys
import json
import importlib.util
from pathlib import Path
from typing import List, Dict, Any

# Standardize paths to ensure consistent module loading
PROJECT_ROOT = Path(__file__).parent.parent.parent.absolute()
SRC_PATH = str(PROJECT_ROOT / 'src')
if SRC_PATH not in sys.path:
    sys.path.insert(0, SRC_PATH)

from interlay.context import CompilerContext, set_current_context
from ir0 import ScriptsFile, Script, Operation

class PythonToIR0Compiler:
    def __init__(self, opcodes_json_path: str):
        with open(opcodes_json_path, 'r', encoding='utf-8') as f:
            self.opcode_db = json.load(f)
        
        # Create mapping name -> opcode_id
        self.name_to_id = {}
        for op_id_str, info in self.opcode_db.items():
            name = info.get('name')
            if name:
                self.name_to_id[name] = int(op_id_str)

    def compile_dir(self, src_dir: str, output_ir0_path: str):
        """Compile all .py script files in a directory back to IR0."""
        # Ensure interlay can be found
        project_root = Path(__file__).parent.parent.parent.absolute()
        src_path = project_root / 'src'
        if str(src_path) not in sys.path:
            sys.path.insert(0, str(src_path))
        
        # Add the directory containing the 'scripts' package to path
        # If src_dir is projects/Champions/src/scripts, we add projects/Champions/src
        scripts_parent = Path(src_dir).parent.absolute()
        if str(scripts_parent) not in sys.path:
            sys.path.insert(0, str(scripts_parent))
        
        # Load existing IR0 if it exists to preserve version/header if needed?
        # Actually, let's just create a new one.
        ir0 = ScriptsFile(version=1)
        
        script_files = [f for f in os.listdir(src_dir) if f.startswith('script_') and f.endswith('.py')]
        script_files.sort()
        
        for filename in script_files:
            script_id = filename[len('script_'):-len('.py')]
            file_path = os.path.join(src_dir, filename)
            
            print(f"Compiling {script_id}...")
            
            try:
                # Dynamic import
                module_name = f"scripts.{filename[:-3]}"
                spec = importlib.util.spec_from_file_location(module_name, file_path)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                
                # Find the Script class (the one inheriting from Script and not being Script itself)
                class_name = ''.join(word.capitalize() for word in script_id.split('_'))
                script_class = getattr(module, class_name, None)
                
                if not script_class:
                    print(f"  Warning: No class {class_name} found in {filename}")
                    continue
                
                # Create recorder context
                ctx = CompilerContext(script_id)
                set_current_context(ctx)
                
                # Instantiate and run
                instance = script_class()
                # We need to make sure 'run' doesn't actually do side effects (it won't because ops are stubs)
                instance.run()
                ctx.flush()
                
                # Convert recorded ops to IR0 Operations
                ir0_ops = []
                for recorded in ctx.operations:
                    name = recorded['opcode_name']
                    opcode_id = self.name_to_id.get(name)
                    
                    if opcode_id is None:
                        # Fallback for some hardcoded logic names if any
                        print(f"  Error: Unknown opcode name '{name}' in {script_id}")
                        continue
                    
                    # Handle flags (negation, etc.)
                    flags = []
                    if 'neg' in recorded['flags']:
                        flags.append('neg')
                    if 'this_or_next' in recorded['flags']:
                        flags.append('this_or_next')
                    
                    ir0_ops.append(Operation(
                        opcode=opcode_id,
                        flags=flags,
                        params=recorded['params']
                    ))
                
                ir0.scripts.append(Script(id=script_id, operations=ir0_ops))
                
                # Cleanup context for next script
                set_current_context(None)
                
            except Exception as e:
                print(f"  Error compiling {script_id}: {e}")
                import traceback
                traceback.print_exc()

        # Save result
        ir0.save(output_ir0_path)
        print(f"Successfully compiled {len(ir0.scripts)} scripts to {output_ir0_path}")

def main():
    if len(sys.argv) < 3:
        print("Usage: python -m src.compiler.scripts_py <src_dir> <output_ir0.json>")
        sys.exit(1)
    
    src_dir = sys.argv[1]
    output_path = sys.argv[2]
    
    opcodes_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'opcodes.json')
    
    compiler = PythonToIR0Compiler(opcodes_path)
    compiler.compile_dir(src_dir, output_path)

if __name__ == '__main__':
    main()
