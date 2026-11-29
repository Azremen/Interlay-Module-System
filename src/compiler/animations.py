"""actions.txt source compilation, sequence validation, and count-only TXT codec."""

from src.compiler.owners import discover_classes, ordered_owners
from src.compiler.validation import integer, token, numeric_token
from src.ir0 import ModuleDocument


INTEGER_FIELDS = ('start_frame', 'end_frame', 'flags', 'sound_timing')
NUMBER_FIELDS = ('duration', 'ragdoll_delay')


def validate_animation(sequence):
    token(sequence['resource'], 'animation resource')
    for field in INTEGER_FIELDS:
        integer(sequence[field], f'animation {field}')
    for field in NUMBER_FIELDS:
        numeric_token(sequence[field], f'animation {field}')
    if not isinstance(sequence['displacement'], (list, tuple)) or len(sequence['displacement']) != 3:
        raise ValueError('Animation displacement requires three coordinates')
    for value in sequence['displacement']:
        numeric_token(value, 'animation displacement')


def validate_record(record):
    token(record['name'], 'action name')
    integer(record['flags'], 'action flags')
    integer(record['master_flags'], 'action master flags')
    if not isinstance(record['animations'], (list, tuple)):
        raise ValueError('Action animations must be an ordered list or tuple')
    for sequence in record['animations']:
        validate_animation(sequence)


def validate_document(document):
    if document.kind != 'animations' or document.version != 1:
        raise ValueError('Expected animations IR version 1 for actions.txt')
    records = ordered_owners(document.records, 'action')
    for record in records:
        validate_record(record)
    return records


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    from interlay.animations import Animation

    declarations = set(discover_classes(modules, Animation))
    sequences = {}

    def materialize(cls):
        if cls in sequences:
            return sequences[cls]
        sequence = {'resource': cls.resource, **{field: getattr(cls, field) for field in INTEGER_FIELDS}}
        sequence.update({field: numeric_token(getattr(cls, field), field) for field in NUMBER_FIELDS})
        if not isinstance(cls.displacement, (list, tuple)) or len(cls.displacement) != 3:
            raise ValueError(f'{cls.__name__}: displacement requires three coordinates')
        sequence['displacement'] = [numeric_token(value, 'displacement') for value in cls.displacement]
        validate_animation(sequence)
        sequences[cls] = sequence
        return sequence
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'action'):
        cls = definitions[base['name']]
        if not isinstance(cls.animations, (list, tuple)):
            raise ValueError(f'{base["name"]}.animations must be ordered')
        attached = []
        for sequence in cls.animations:
            if not isinstance(sequence, type) or sequence not in declarations:
                raise ValueError(f'{base["name"]}: reference a declared Animation class')
            payload = materialize(sequence)
            attached.append({**payload, 'displacement': list(payload['displacement'])})
        record = {**base, 'flags': cls.flags, 'master_flags': cls.master_flags, 'animations': attached}
        validate_record(record)
        records.append(record)
    metadata = dict(previous.metadata) if previous else {}
    return ModuleDocument('animations', 'actions.txt', 1, '', records, metadata)


def metadata_references(document):
    validate_document(document)
    return iter(())


def operation_blocks(document):
    return iter(())


class AnimationsCompiler:
    def __init__(self, operations=None, maps=None):
        pass

    def compile(self, document):
        records = validate_document(document)
        lines = [str(len(records))]
        for record in records:
            lines.append(f'{record["name"]} {record["flags"]} {record["master_flags"]} {len(record["animations"])}')
            for sequence in record['animations']:
                lines.append(' '.join([
                    numeric_token(sequence['duration'], 'animation duration'), sequence['resource'],
                    *(str(sequence[field]) for field in INTEGER_FIELDS),
                    *(numeric_token(value, 'animation displacement') for value in sequence['displacement']),
                    numeric_token(sequence['ragdoll_delay'], 'animation ragdoll delay'),
                ]))
        return '\n'.join(lines) + '\n'
