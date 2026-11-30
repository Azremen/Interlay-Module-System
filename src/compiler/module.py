"""Export the supported project IR documents to module TXT files."""

import argparse
import json
from pathlib import Path

from src.compiler.scripts import ScriptsCompiler
from src.compiler.operations import OperationEncoder
from src.compiler.texts import TextResourcesCompiler
from src.catalog import TRIGGER_FORMATS
from src.compiler.dialog_states import export_dialogue_states
from src.catalog import ALL_FORMATS, load_handler
from src.ir0 import ScriptsFile, TextResourcesDocument, ModuleDocument
from src.project.text import write_module_text


def export_module(ir0_dir: str, output_dir: str):
    source = Path(ir0_dir)
    texts_path = source / 'texts.json'
    compiler = OperationEncoder()
    compiler.load_text_maps(str(texts_path) if texts_path.exists() else None)
    compiler.load_record_maps(source)
    variables = compiler.load_global_map(source / 'variables.json')
    scripts_path = source / 'scripts.json'
    scripts = ScriptsFile.load(str(scripts_path)) if scripts_path.exists() else ScriptsFile()
    compiler.load_script_map(scripts)
    outputs = {'scripts.txt': ScriptsCompiler(compiler).compile(scripts)} if scripts_path.exists() else {}
    if variables is not None:
        outputs['variables.txt'] = variables.export_names()
    if texts_path.exists():
        outputs.update(TextResourcesCompiler().compile(TextResourcesDocument.load(str(texts_path))))
    for kind in TRIGGER_FORMATS:
        path = source / f'{kind}.json'
        if path.exists():
            document = ModuleDocument.from_dict(json.loads(path.read_text(encoding='utf-8')))
            if document.kind != kind:
                raise ValueError(f'{path.name}: expected {kind} document')
            outputs[f'{kind}.txt'] = load_handler(TRIGGER_FORMATS[kind].compiler)(compiler).compile(document)
    for kind, spec in ALL_FORMATS.items():
        path = source / f'{kind}.json'
        if path.exists():
            document = ModuleDocument.from_dict(json.loads(path.read_text(encoding='utf-8')))
            if document.kind != kind:
                raise ValueError(f'{path.name}: expected {kind} document')
            outputs[spec.filename] = load_handler(spec.compiler)(compiler, compiler.reference_maps()).compile(document)
            if kind == 'dialogues':
                states = export_dialogue_states(document)
                if states is not None:
                    outputs['dialog_states.txt'] = states
    # Validate and encode all supported documents before publishing output files.
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    for filename, content in outputs.items():
        write_module_text(directory / filename, content)
    print(f'Exported {len(scripts.scripts)} scripts across {len(outputs)} TXT files to {directory}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ir0_dir')
    parser.add_argument('output_dir')
    args = parser.parse_args()
    export_module(args.ir0_dir, args.output_dir)


if __name__ == '__main__':
    main()
