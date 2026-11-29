"""Script source generation and the established project transpilation command."""
import json,sys
from pathlib import Path
from src.transpiler.operations import OperationRenderer

class ScriptTranspiler(OperationRenderer):
    def transpile_script(self, script: dict) -> str:
        """Convert a script to a Python class definition."""
        script_id = script.get('id', 'unknown')
        return self.transpile_class(
            f'script_{script_id}', 'interlay.script', 'Script',
            {'ID': str(script.get('index', -1))}, [('run', script.get('operations', []))],
        )

    def transpile_file(self, ir0_path: str) -> None:
        """Transpile all scripts from IR0 JSON file to Python files."""
        with open(ir0_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        scripts = data.get('scripts', [])
        # Phase 1: Build script map
        self.script_map.clear()
        for idx, script in enumerate(scripts):
            self.script_map[idx] = script.get('id', f'script_{idx}')

        scripts_dir = self.output_dir / 'scripts'
        scripts_dir.mkdir(parents=True, exist_ok=True)

        # Phase 2: Transpile scripts
        for idx, script in enumerate(scripts):
            script_id = script.get('id', 'unknown')
            script['index'] = idx  # Inject index
            filename = f'{script_id}.py'

            content = self.transpile_script(script)

            filepath = scripts_dir / filename
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)


        self._create_scripts_init(scripts_dir)
        print(f'Transpiled {len(scripts)} scripts to {scripts_dir}')


    def _create_scripts_init(self, scripts_dir: Path) -> None:
        """Create a package marker; generated references import defining modules."""
        (scripts_dir / '__init__.py').write_text('', encoding='utf-8')

        pkg_init = self.output_dir / '__init__.py'
        if not pkg_init.exists():
            with open(pkg_init, 'w', encoding='utf-8') as f:
                f.write('"""Generated module package."""\n')


def main():
    from src.transpiler.module import transpile_module
    if len(sys.argv) != 3:
        raise SystemExit('Usage: python -m src.transpiler.scripts <scripts.json> <output_dir>')
    transpile_module(Path(sys.argv[1]).parent, sys.argv[2], scripts_filename=Path(sys.argv[1]).name)

if __name__ == '__main__':
    main()
