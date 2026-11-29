"""Generate all supported source packages from an IR0 directory."""
from pathlib import Path
from src.catalog import ENTITY_FORMATS, load_handler
from src.ir0 import ScriptsFile
from src.transpiler.scripts import ScriptTranspiler
from src.transpiler.texts import TextTranspiler
from src.transpiler.variables import transpile_variables
from src.transpiler.trigger_blocks import TriggerTranspiler
from src.transpiler.trigger_tables import transpile_tables


def transpile_module(ir0_dir, output_dir, scripts_filename='scripts.json'):
    source, output = Path(ir0_dir), Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    global_map = transpile_variables(source / 'variables.json', output) if (source / 'variables.json').exists() else {}
    text_map = TextTranspiler(str(output)).transpile_file(str(source / 'texts.json')) if (source / 'texts.json').exists() else {}
    scripts_path = source / scripts_filename
    scripts = ScriptsFile.load(str(scripts_path)) if scripts_path.exists() else ScriptsFile()
    script_map = {index: script.id for index, script in enumerate(scripts.scripts)}
    def configure(renderer):
        renderer.script_map = script_map.copy()
        renderer.text_map = text_map.copy()
        renderer.global_map = global_map.copy()
        return renderer
    if scripts_path.exists():
        configure(ScriptTranspiler(str(output))).transpile_file(str(scripts_path))
    if any((source / (kind + '.json')).exists() for kind in ('simple_triggers', 'triggers')):
        transpile_tables(source, configure(TriggerTranspiler(str(output))))
    reports = {}
    for kind, spec in ENTITY_FORMATS.items():
        path = source / spec.ir_file
        if path.exists():
            reports[kind] = configure(load_handler(spec.transpiler)(str(output))).transpile_document(path)
    return reports


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ir0_dir')
    parser.add_argument('output_dir')
    args = parser.parse_args()
    transpile_module(args.ir0_dir, args.output_dir)


if __name__ == '__main__':
    main()
