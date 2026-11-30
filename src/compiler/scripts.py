"""scripts.txt encoding; operation encoding is shared with other formats."""
import sys
from pathlib import Path
from src.ir0 import ScriptsFile
from src.compiler.operations import OperationEncoder
from src.project.text import write_module_text

class ScriptsCompiler:
    def __init__(self, operations=None):
        self.operations = operations or OperationEncoder()

    def compile(self, scripts_file: ScriptsFile) -> str:
            """Compile ScriptsFile IR0 to scripts.txt format."""
            lines = []

            # Header
            lines.append(f"scriptsfile version {scripts_file.version}")
            lines.append(str(len(scripts_file.scripts)))

            # Scripts
            for script in scripts_file.scripts:
                lines.append(f"{script.id} -1")
                ops_str = self.operations.compile_operations(script.operations)
                lines.append(f" {ops_str} ")

            return '\n'.join(lines)

    def compile_file(self, input_path: str, output_path: str, texts_json_path: str | None = None) -> None:
            """Compile IR0 JSON file to scripts.txt."""
            self.operations.load_text_maps(texts_json_path)
            self.operations.load_global_map(Path(input_path).parent / 'variables.json')
            self.operations.load_record_maps(Path(input_path).parent)
            scripts_file = ScriptsFile.load(input_path)
            self.operations.load_script_map(scripts_file)
            result = self.compile(scripts_file)

            write_module_text(output_path, result)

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


import inspect
from interlay.script import Script as RuntimeScript
from src.ir0 import allocate_slots

def discover_scripts(modules, allow_empty=False):
    definitions = {}
    seen_classes = set()
    for module in modules:
        for _, cls in inspect.getmembers(module, inspect.isclass):
            if (cls in seen_classes or cls is RuntimeScript
                    or cls.__module__ != module.__name__
                    or not issubclass(cls, RuntimeScript)
                    or inspect.isabstract(cls)):
                continue
            seen_classes.add(cls)
            # Accept old generated projects while emitting the new convention.
            if cls.__name__ == 'ScriptImpl':
                script_id = module.__name__.rsplit('.', 1)[-1]
            else:
                script_id = cls.__name__.removeprefix('script_')
            if not script_id:
                raise ValueError(f'Empty script id in {module.__name__}.{cls.__name__}')
            if script_id in definitions:
                raise ValueError(f'Duplicate script id: {script_id}')
            definitions[script_id] = cls
            cls._interlay_script_id = script_id
    if not definitions and not allow_empty:
        raise ValueError('No concrete Script subclasses found in the source directory')
    return definitions

def order_scripts(definitions):
    """Preserve requested positions and fill available positions by name."""
    return allocate_slots({script_id: cls.ID for script_id, cls in definitions.items()})
