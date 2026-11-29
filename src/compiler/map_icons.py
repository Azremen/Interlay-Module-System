"""map_icons.txt: source compilation, field validation, and TXT encoding."""
from src.ir0 import ModuleDocument, Operation, TriggerDefinition
from src.compiler.owners import ordered_owners, compile_owner_triggers, embedded_blocks
from src.compiler.validation import integer, token, numeric_token, operations
from src.compiler.references import reference, resolve_reference
from src.compiler.trigger_blocks import TriggerEncoder


def validate_record(record):
    token(record['name'], 'map_icons name')
    integer(record['flags'], 'icon flags')
    token(record['mesh'], 'icon mesh')
    numeric_token(record['scale'], 'icon scale')
    reference(record['sound'], 'sound', True)
    if not isinstance(record['offset'], (list, tuple)) or len(record['offset']) != 3:
        raise ValueError('Icon offset requires three coordinates')
    for value in record['offset']:
        numeric_token(value, 'icon offset')
    if not isinstance(record["triggers"], (list, tuple)):
        raise ValueError("Triggers must be ordered")
    for trigger in record["triggers"]:
        if TriggerDefinition.from_dict(trigger).shape != "simple":
            raise ValueError("Expected SimpleTrigger attachments")

def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    metadata = dict(previous.metadata) if previous else {}
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'map_icons'):
        name, index = base['name'], base['id']
        cls = definitions[name]
        owner = 'map_icons/' + name
        record = {'name': name, 'id': index}
        if not isinstance(cls.offset, (list, tuple)) or len(cls.offset) != 3:
            raise ValueError(f'{owner}: offset must have three coordinates')
        record.update(flags=cls.flags, mesh=cls.mesh, scale=numeric_token(cls.scale, 'scale'),
                      sound=reference(cls.sound, 'sound', True), offset=[numeric_token(v, 'offset') for v in cls.offset], triggers=[])
        validate_record(record)
        record['triggers'] = compile_owner_triggers(cls.triggers, 'simple', recorder, texts, owner)
        validate_record(record)
        records.append(record)
    return ModuleDocument('map_icons', 'map_icons.txt', 1, 'map_icons_file version 1', records, metadata)

class MapIconsCompiler:
    def __init__(self, operations, maps=None):
        self.operations = operations
        self.maps = operations.reference_maps() if maps is None else maps
        self.triggers = TriggerEncoder(operations)

    def block(self, operations):
        return self.operations.compile_operations([Operation.from_dict(op) for op in operations])

    def compile(self, document):
        if document.kind != 'map_icons' or document.version != 1:
            raise ValueError('Unsupported map_icons IR')
        records = ordered_owners(document.records, 'map_icons')
        lines = ['map_icons_file version 1'] + [str(len(records))]
        for r in records:
            validate_record(r)
            lines.append(' '.join([r['name'], str(r['flags']), r['mesh'], numeric_token(r['scale'], 'scale'),
                                   str(resolve_reference(r['sound'], 'sound', self.maps)), *(numeric_token(v, 'offset') for v in r['offset'])]))
            lines.append(str(len(r['triggers'])))
            lines.extend(self.triggers.compile_definition(TriggerDefinition.from_dict(t)) for t in r['triggers'])
        return '\n'.join(lines) + '\n'

def metadata_references(document):
    for r in document.records:
        yield r['sound'], 'sound'

def operation_blocks(document):
    return embedded_blocks(document)
