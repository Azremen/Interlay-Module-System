"""Compile trigger sources through the script recorder; encode their embedded IR."""

import inspect

from src.ir0 import ModuleDocument, TriggerDefinition, allocate_slots


from src.catalog import TRIGGER_FORMATS

def compile_trigger(definition, recorder, texts, owner='trigger'):
    """Reusable for standalone tables and ordered owner attachments."""
    from interlay.triggers import SimpleTrigger, Trigger
    if isinstance(definition, type):
        if not issubclass(definition, SimpleTrigger):
            raise ValueError(f'{owner}: expected a SimpleTrigger or Trigger class')
        instance = definition()
    else:
        instance = definition
    if not isinstance(instance, SimpleTrigger):
        raise ValueError(f'{owner}: expected a SimpleTrigger or Trigger instance')
    full = isinstance(instance, Trigger)
    if not full and any(hasattr(instance, field) for field in ('conditions', 'delay', 'rearm')):
        raise ValueError(f'{owner}: use Trigger for conditions, delay, or rearm')
    name = type(instance).__name__
    result = TriggerDefinition(
        check=instance.check, shape='full' if full else 'simple', name=name,
        delay=instance.delay if full else 0.0, rearm=instance.rearm if full else 0.0,
    )
    result.validate()
    if full:
        result.conditions = recorder.record(instance.conditions, f'{owner}/{name}.conditions', texts)
        result.consequences = recorder.record(instance.run, f'{owner}/{name}.run', texts)
    else:
        result.operations = recorder.record(instance.run, f'{owner}/{name}.run', texts)
    return result


def discover_trigger_classes(modules):
    """Discover local standalone classes; imported owner handlers are not tables."""
    from interlay.triggers import SimpleTrigger, Trigger
    definitions = {kind: {} for kind in TRIGGER_FORMATS}
    seen = set()
    for module in modules:
        if module.__name__ != 'triggers' and not module.__name__.startswith('triggers.'):
            continue
        for kind in TRIGGER_FORMATS:
            if isinstance(vars(module).get(kind), (list, tuple)):
                raise ValueError('Standalone trigger lists are no longer supported; define trigger classes in src/triggers')
        for _, cls in inspect.getmembers(module, inspect.isclass):
            if (cls in seen or cls in (SimpleTrigger, Trigger) or cls.__module__ != module.__name__
                    or not issubclass(cls, SimpleTrigger) or inspect.isabstract(cls)):
                continue
            seen.add(cls)
            kind = 'triggers' if issubclass(cls, Trigger) else 'simple_triggers'
            name = cls.name if cls.name is not None else cls.__name__
            if not isinstance(name, str) or not name:
                raise ValueError(f'Invalid standalone trigger name: {name!r}')
            if name in definitions[kind]:
                raise ValueError(f'Duplicate {kind} class name: {name}')
            definitions[kind][name] = cls
    return definitions


def ordered_trigger_records(records):
    """Preserve legacy IR list order where IDs are absent; honor explicit IDs."""
    by_key = {f'{i:020d}': record for i, record in enumerate(records)}
    order = allocate_slots({key: record.get('id', i) for i, (key, record) in enumerate(by_key.items())})
    return [{**by_key[key], 'id': i} for i, key in enumerate(order)]


def compile_trigger_table(definitions, kind, recorder, texts, version=1):
    shape, header = TRIGGER_FORMATS[kind].shape, TRIGGER_FORMATS[kind].header
    if not isinstance(definitions, dict):
        raise ValueError(f'{kind} requires discovered trigger classes')
    records = []
    order = allocate_slots({name: cls.id for name, cls in definitions.items()})
    for index, name in enumerate(order):
        trigger = compile_trigger(definitions[name], recorder, texts, f'{kind}/{name}[{index}]')
        if trigger.shape != shape:
            raise ValueError(f'{kind}[{index}] requires the {shape} trigger shape')
        trigger.id = index
        trigger.name = name
        records.append(trigger.to_dict())
    return ModuleDocument(kind=kind, source_file=f'{kind}.txt', version=version,
                          header=f'{header} version {version}', records=records)


class TriggerEncoder:
    def __init__(self, operations):
        # This is the same encoder, including reference maps, used by scripts.
        self.operations = operations

    def compile_definition(self, trigger):
        trigger.validate()
        values = [f'{trigger.check:.6f}']
        if trigger.shape == 'full':
            values.extend([f'{trigger.delay:.6f}', f'{trigger.rearm:.6f}'])
        for _, block in trigger.blocks():
            values.append(self.operations.compile_operations(block))
        return ' '.join(values)

    def compile_table(self, document, shape, header):
        records = ordered_trigger_records(document.records)
        lines = [f'{header} version {document.version}', str(len(records))]
        for record in records:
            trigger = TriggerDefinition.from_dict(record)
            if trigger.shape != shape:
                raise ValueError(f'{document.kind} requires the {shape} trigger shape')
            lines.append(self.compile_definition(trigger))
        return '\n'.join(lines) + '\n'
