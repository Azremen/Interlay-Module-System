"""Export the supported project IR documents to module TXT files."""

import argparse
import json
from pathlib import Path

from src.compiler.scripts import ScriptsCompiler
from src.compiler.texts import TextResourcesCompiler
from src.compiler.triggers import TriggersCompiler, TRIGGER_TABLES
from src.ir0 import ScriptsFile, TextResourcesDocument, ModuleDocument


def export_module(ir0_dir: str, output_dir: str):
    source = Path(ir0_dir)
    texts_path = source / 'texts.json'
    compiler = ScriptsCompiler()
    compiler.load_text_maps(str(texts_path) if texts_path.exists() else None)
    scripts = ScriptsFile.load(str(source / 'scripts.json'))
    compiler.load_script_map(scripts)
    outputs = {'scripts.txt': compiler.compile(scripts)}
    if texts_path.exists():
        outputs.update(TextResourcesCompiler().compile(TextResourcesDocument.load(str(texts_path))))
    for kind in TRIGGER_TABLES:
        path = source / f'{kind}.json'
        if path.exists():
            document = ModuleDocument.from_dict(json.loads(path.read_text(encoding='utf-8')))
            if document.kind != kind:
                raise ValueError(f'{path.name}: expected {kind} document')
            outputs[f'{kind}.txt'] = TriggersCompiler(compiler).compile(document)
    # Validate and encode all supported documents before publishing output files.
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    for filename, content in outputs.items():
        (directory / filename).write_text(content, encoding='utf-8')
    print(f'Exported {len(scripts.scripts)} scripts across {len(outputs)} TXT files to {directory}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ir0_dir')
    parser.add_argument('output_dir')
    args = parser.parse_args()
    export_module(args.ir0_dir, args.output_dir)


if __name__ == '__main__':
    main()
