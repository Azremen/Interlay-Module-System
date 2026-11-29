"""Compile trigger sources through the script recorder; encode their embedded IR."""

from src.ir0 import ModuleDocument, TriggerDefinition


TRIGGER_TABLES = {
    'simple_triggers': ('simple', 'simple_triggers_file'),
    'triggers': ('full', 'triggersfile'),
}


def compile_trigger(definition, recorder, texts, owner='trigger'):
    """Reusable for standalone tables and future ordered owner attachments."""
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


def compile_trigger_table(definitions, kind, recorder, texts, version=1):
    shape, header = TRIGGER_TABLES[kind]
    if not isinstance(definitions, (list, tuple)):
        raise ValueError(f'{kind} must be an ordered list or tuple')
    records = []
    for index, definition in enumerate(definitions):
        trigger = compile_trigger(definition, recorder, texts, f'{kind}[{index}]')
        if trigger.shape != shape:
            raise ValueError(f'{kind}[{index}] requires the {shape} trigger shape')
        records.append(trigger.to_dict())
    return ModuleDocument(kind=kind, source_file=f'{kind}.txt', version=version,
                          header=f'{header} version {version}', records=records)


class TriggersCompiler:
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

    def compile(self, document):
        if document.kind not in TRIGGER_TABLES:
            raise ValueError(f'Unknown trigger table: {document.kind}')
        shape, header = TRIGGER_TABLES[document.kind]
        lines = [f'{header} version {document.version}', str(len(document.records))]
        for record in document.records:
            trigger = TriggerDefinition.from_dict(record)
            if trigger.shape != shape:
                raise ValueError(f'{document.kind} requires the {shape} trigger shape')
            lines.append(self.compile_definition(trigger))
        return '\n'.join(lines) + '\n'
