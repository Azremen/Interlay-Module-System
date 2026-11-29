"""Common owner discovery and ordered embedded-trigger compilation."""

import inspect
from src.compiler.trigger_blocks import compile_trigger
from src.ir0 import allocate_slots


def ordered_owners(records, kind):
    by_name = {}
    for record in records:
        name = record.get('name')
        if not isinstance(name, str) or not name or any(c.isspace() for c in name):
            raise ValueError(f'Invalid {kind} name: {name!r}')
        if name in by_name:
            raise ValueError(f'Duplicate {kind} name: {name}')
        by_name[name] = record
    order = allocate_slots({name: record.get('id') for name, record in by_name.items()})
    return [{**by_name[name], 'id': index} for index, name in enumerate(order)]


def discover_classes(modules, base):
    """Collect local concrete classes by identity, without imposing a name space."""
    seen = set()
    for module in modules:
        for _, cls in inspect.getmembers(module, inspect.isclass):
            if (cls in seen or cls is base or cls.__module__ != module.__name__
                    or not issubclass(cls, base) or inspect.isabstract(cls)):
                continue
            seen.add(cls)
            yield cls


def discover_owners(modules, base):
    definitions = {}
    for cls in discover_classes(modules, base):
        name = cls.name if cls.name is not None else cls.__name__
        if not isinstance(name, str) or not name or any(c.isspace() for c in name):
            raise ValueError(f'Invalid entity name for {cls.__name__}: {name!r}')
        if name in definitions:
            raise ValueError(f'Duplicate entity name: {name}')
        definitions[name] = cls
        cls._interlay_entity_name = name
    return definitions


def compile_owner_triggers(attachments, shape, recorder, texts, owner):
    if not isinstance(attachments, (list, tuple)):
        raise ValueError(f'{owner}.triggers must be an ordered list or tuple')
    result = []
    for index, attachment in enumerate(attachments):
        definition = compile_trigger(attachment, recorder, texts, f'{owner}/triggers[{index}]')
        if definition.shape != shape:
            raise ValueError(f'{owner}/triggers[{index}] requires a {shape} trigger')
        result.append(definition.to_dict())
    return result


def embedded_blocks(document):
    from src.ir0 import TriggerDefinition
    for record in document.records:
        for index, raw in enumerate(record.get('triggers', [])):
            for role, block in TriggerDefinition.from_dict(raw).blocks():
                yield f'{document.kind}/{record["name"]}/triggers[{index}]/{role}', block
