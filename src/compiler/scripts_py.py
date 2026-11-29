"""Established Python-to-IR CLI; compilation is project-wide."""
import sys
from pathlib import Path
from src.compiler.source import ProjectCompiler


def main():
    if len(sys.argv) != 3:
        raise SystemExit('Usage: python -m src.compiler.scripts_py <src/scripts> <output_scripts.json>')
    source, output = map(Path, sys.argv[1:])
    if not source.is_dir():
        raise FileNotFoundError(f'Script source directory not found: {source}')
    ProjectCompiler().compile_directory(source.parent, output.parent, scripts_filename=output.name, scripts_source=source)


if __name__ == '__main__':
    main()
