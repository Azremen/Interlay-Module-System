"""Compile a project's source directory to canonical IR0, without TXT export."""
import importlib,json,sys
from pathlib import Path
from src.compiler.operations import OperationRecorder
from src.compiler.scripts import discover_scripts, order_scripts
from src.compiler.texts import register_declarations as register_texts
from src.compiler.variables import register_declarations as register_globals
from src.compiler.trigger_blocks import discover_trigger_classes
from src.catalog import TRIGGER_FORMATS, load_handler
from src.compiler.owners import discover_owners, ordered_owners
from src.compiler.references import resolve_reference
from src.catalog import ENTITY_FORMATS, ALL_FORMATS
from src.project.loading import source_modules
from src.project.io import publish_documents
from src.ir0 import ScriptsFile, Script, TextResourcesDocument, allocate_slots, ModuleDocument, TriggerDefinition
from src.ir0.variables import GlobalVariablesTable
from interlay.vars import g

PROJECT_ROOT = Path(__file__).resolve().parents[2]

class ProjectCompiler:
    def __init__(self, opcodes_json_path=None):
        self.operations = OperationRecorder(opcodes_json_path or str(PROJECT_ROOT / 'src/data/opcodes.json'))

    def compile_directory(self, src_dir, ir0_dir, scripts_filename="scripts.json", scripts_source=None):
        source = Path(src_dir).resolve()
        output = Path(ir0_dir) / scripts_filename
        if not source.is_dir():
            raise FileNotFoundError(f'Script source directory not found: {source}')
        # Compilation updates the canonical IR when passed as the output path.
        version = ScriptsFile.load(str(output)).version if output.exists() else 1
        ir0 = ScriptsFile(version=version)
        texts_path = output.parent / 'texts.json'
        texts = TextResourcesDocument.load(str(texts_path)) if texts_path.exists() else TextResourcesDocument()
        if (source / 'texts').is_dir():
            texts.entries = []
            texts.warnings = []
        variables_path = output.parent / 'variables.json'
        variables_document = (ModuleDocument.from_dict(json.loads(variables_path.read_text(encoding='utf-8')))
                              if variables_path.exists() else None)
        variables = GlobalVariablesTable(variables_document)
        with g.scope(variables), source_modules(source, scripts_source) as modules:
            register_globals(modules, variables)
            register_texts(modules, texts)
            trigger_package = sys.modules.get('triggers')
            record_definitions = {
                kind: discover_owners(modules, getattr(importlib.import_module(f'interlay.{kind}'), spec.class_name))
                for kind, spec in ENTITY_FORMATS.items()
            }
            record_documents = {}
            for kind in ALL_FORMATS:
                path = output.parent / f'{kind}.json'
                record_documents[kind] = (ModuleDocument.from_dict(json.loads(path.read_text(encoding='utf-8')))
                                         if path.exists() else None)
            definitions = discover_scripts(modules, allow_empty=(
                any(name in sys.modules for name in ('texts', 'triggers', *ENTITY_FORMATS))
                or any(record_definitions.values())
                or not any(p.name != '__init__.py' for p in (Path(scripts_source) if scripts_source is not None else source / 'scripts').rglob('*.py'))
            ))
            scripts_present = 'scripts' in sys.modules or bool(definitions)
            order = order_scripts(definitions)
            if not scripts_present and output.exists():
                ir0 = ScriptsFile.load(str(output))
                order = [script.id for script in ir0.scripts]
            reference_maps = {'script': {name: index for index, name in enumerate(order)}}
            source_tables = [(spec.reference_type, kind, record_definitions[kind]) for kind, spec in ENTITY_FORMATS.items()
                             if spec.reference_type is not None]
            for reference_type, kind, values in source_tables:
                if values or kind in sys.modules:
                    reference_maps[reference_type] = {name: i for i, name in enumerate(allocate_slots({name: cls.id for name, cls in values.items()}))}
                else:
                    path = output.parent / f'{kind}.json'
                    old = json.loads(path.read_text(encoding='utf-8')) if path.exists() else {'records': []}
                    reference_maps[reference_type] = {r['name']: r['id'] for r in ordered_owners(old['records'], kind)}
            for script_id in (order if scripts_present else []):
                cls = definitions[script_id]
                print(f'Compiling {script_id} ({cls.__module__}.{cls.__name__})...')
                operations = self.operations.record(cls().run, script_id, texts)
                ir0.scripts.append(Script(id=script_id, operations=operations))
            staged_documents = []
            if trigger_package is not None:
                standalone_triggers = discover_trigger_classes(modules)
                for kind in TRIGGER_FORMATS:
                    target = output.parent / f'{kind}.json'
                    version = (ModuleDocument.from_dict(json.loads(target.read_text(encoding='utf-8'))).version
                               if target.exists() else 1)
                    document = load_handler(TRIGGER_FORMATS[kind].source_compiler)(standalone_triggers[kind],
                                                     self.operations, texts, version)
                    staged_documents.append((target, document))
            for kind in ALL_FORMATS:
                if kind in sys.modules or record_definitions.get(kind):
                    spec = ALL_FORMATS[kind]
                    previous = record_documents[kind]
                    if previous is not None and (previous.kind != kind or previous.version != spec.version):
                        raise ValueError(f'Expected {kind} version {spec.version} IR')
                    document = spec.compiler_module.compile_source(record_definitions.get(kind, {}), self.operations, texts,
                                                                  reference_maps, previous, modules)
                    record_documents[kind] = document
                    staged_documents.append((output.parent / f'{kind}.json', document))
        texts.allocate_ids()
        blocks = [(definition.id, definition.operations) for definition in ir0.scripts]
        validation_documents = list(staged_documents)
        if trigger_package is None:
            for kind in TRIGGER_FORMATS:
                path = output.parent / f'{kind}.json'
                if path.exists():
                    document = ModuleDocument.from_dict(json.loads(path.read_text(encoding='utf-8')))
                    if document.kind != kind:
                        raise ValueError(f'{path.name}: expected {kind} document')
                    validation_documents.append((path, document))
        for _, document in validation_documents:
            if document.kind in TRIGGER_FORMATS:
                for index, record in enumerate(document.records):
                    for role, operations in TriggerDefinition.from_dict(record).blocks():
                        blocks.append((f'{document.kind}[{index}].{role}', operations))
        owner_names = {spec.reference_type: set(reference_maps.get(spec.reference_type, {}))
                       for spec in ENTITY_FORMATS.values() if spec.reference_type is not None}
        for kind, document in record_documents.items():
            if document is not None:
                if document.kind != kind or document.version != ALL_FORMATS[kind].version:
                    raise ValueError(f'Expected {kind} version {ALL_FORMATS[kind].version} IR')
                for record in document.records:
                    ALL_FORMATS[kind].compiler_module.validate_record(record)
                validate_document = getattr(ALL_FORMATS[kind].compiler_module, 'validate_document', None)
                if validate_document is not None:
                    validate_document(document)
                reference_type = ALL_FORMATS[kind].reference_type
                if reference_type is not None:
                    owner_names[reference_type] = {r['name'] for r in document.records}
                blocks.extend(ALL_FORMATS[kind].compiler_module.operation_blocks(document))
                for value, reference_type in ALL_FORMATS[kind].compiler_module.metadata_references(document):
                    resolve_reference(value, reference_type, reference_maps)
        for name, operations in blocks:
            for operation in operations:
                for param in operation.params:
                    if param.type == 'global':
                        if isinstance(param.index, str):
                            if not any(r['name'] == param.index for r in variables.records):
                                raise ValueError(f'Unknown global reference {param.index!r} in {name}')
                        else:
                            variables.reserve(param.index)
                    if param.type == 'string' and isinstance(param.index, str):
                        if texts._find_entry(param.index) is None:
                            raise ValueError(f'Unknown text reference {param.index!r} in {name}')
                    if param.type == 'script' and isinstance(param.index, str) and param.index not in reference_maps['script']:
                        raise ValueError(f'Unknown script reference {param.index!r} in {name}')
                    if param.type in owner_names and isinstance(param.index, str) and param.index not in owner_names[param.type]:
                        raise ValueError(f'Unknown {param.type} reference {param.index!r} in {name}')
        variables_document = variables.to_document()
        publish_documents([(texts_path, texts), (output, ir0), (variables_path, variables_document), *staged_documents])
        print(f'Successfully compiled {len(ir0.scripts)} scripts to {output}')
        print(f'Compiled {len(texts.entries)} texts to {texts_path}')
        print(f'Compiled {len(variables.records)} global reservations to {variables_path}')
        for target, document in staged_documents:
            print(f'Compiled {len(document.records)} {document.kind} records to {target}')

def compile_project(project_dir):
    root = Path(project_dir)
    return ProjectCompiler().compile_directory(root / 'src', root / 'ir0')


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source_dir')
    parser.add_argument('ir0_dir')
    args = parser.parse_args()
    ProjectCompiler().compile_directory(args.source_dir, args.ir0_dir)


if __name__ == '__main__':
    main()
