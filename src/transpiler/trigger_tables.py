"""Shared standalone-trigger layout and single publication of their source package."""
import json
from pathlib import Path
from src.catalog import TRIGGER_FORMATS, load_handler
from src.compiler.trigger_blocks import ordered_trigger_records
from src.ir0 import ModuleDocument, TriggerDefinition
from src.interlay.triggers import TRIGGER_NAMES
from src.transpiler.operations import ENTITY_MANAGERS, get_opcodes
from src.transpiler.files import combine_sources, group_alphabetically, publish_sources
from src.transpiler.owners import python_name


def render_table(document, renderer, kind, shape):
    reserved = {'SimpleTrigger', 'Trigger', 'g', 'l', 'reg', 'n', 'this_or_next',
                'try_begin', 'else_try', *renderer.LOOP_OPS, *ENTITY_MANAGERS.values(),
                *TRIGGER_NAMES.values(), *(info['name'] for info in get_opcodes().values() if info.get('name'))}
    generated = {}
    content = []
    names = []
    used_symbols = set(reserved)
    used_names = set()
    for index, record in enumerate(ordered_trigger_records(document.records) if document else []):
        definition = TriggerDefinition.from_dict(record)
        expected = shape
        if definition.shape != expected:
            raise ValueError(f'{kind}[{index}]: wrong trigger shape')
        name = definition.name or f'trigger_{index:04d}'
        while name in used_names:
            name += '_repeat'
        used_names.add(name)
        definition.name = name
        symbol = python_name(name, 'trigger_')
        while symbol in used_symbols:
            symbol += '_trigger'
        used_symbols.add(symbol)
        names.append(name)
        content.append(renderer.transpile_definition(definition, symbol))
    for filename, indices in group_alphabetically(names, kind):
        generated[filename] = combine_sources(content[index] for index in indices)
    return generated


def transpile_tables(ir0_dir, renderer):
    directory = renderer.output_dir / 'triggers'
    directory.mkdir(parents=True, exist_ok=True)
    generated = {'__init__.py': ''}
    for kind, spec in TRIGGER_FORMATS.items():
        path = Path(ir0_dir) / (kind + '.json')
        document = ModuleDocument.from_dict(json.loads(path.read_text(encoding='utf-8'))) if path.exists() else None
        if document is not None and document.kind != kind:
            raise ValueError(f'{path.name}: wrong document kind')
        generated.update(load_handler(spec.renderer)(document, renderer))
    publish_sources(directory, generated)
