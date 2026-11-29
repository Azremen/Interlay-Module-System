"""Mission-template source compilation and separate IR-to-TXT export."""

from src.compiler.owners import compile_owner_triggers, ordered_owners
from src.compiler.trigger_blocks import TriggerEncoder
from src.compiler.references import reference
from src.ir0 import ModuleDocument, Param, TriggerDefinition, allocate_slots, encode_text_value


SPAWN_FIELDS = ('entry_point', 'spawn_flags', 'alter_flags', 'ai_flags', 'troop_count')


def ordered_missions(records):
    return ordered_owners(records, 'mission')


def item_reference(value):
    return reference(value, 'item', True)


def item_index(value, names=None):
    index = Param.from_dict(item_reference(value)).index
    if isinstance(index, str):
        if names is None or index not in names:
            raise ValueError(f'Unknown spawn item: {index}')
        return names[index]
    return index


def validate_record(record):
    for field in ('flags', 'mission_type'):
        if type(record[field]) is not int:
            raise ValueError(f'Mission {field} must be an integer')
    if not isinstance(record['description'], str):
        raise ValueError('Mission description must be a string')
    for field in ('spawn_records', 'triggers'):
        if not isinstance(record[field], (list, tuple)):
            raise ValueError(f'Mission {field} must be an ordered list or tuple')
    header_name = record.get('header_name', record['name'])
    if not isinstance(header_name, str) or not header_name or any(c.isspace() for c in header_name):
        raise ValueError('Mission header name must be a nonempty token')
    for spawn in record['spawn_records']:
        for field in SPAWN_FIELDS:
            if type(spawn[field]) is not int:
                raise ValueError(f'Spawn {field} must be an integer')
        if not isinstance(spawn['items'], (list, tuple)) or len(spawn['items']) > 8:
            raise ValueError('Spawn records allow at most eight item overrides')
        for value in spawn['items']:
            item_reference(value)
    for trigger in record['triggers']:
        if TriggerDefinition.from_dict(trigger).shape != 'full':
            raise ValueError('Mission templates require full Trigger attachments')


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    version = 1
    from interlay.mission_templates import SpawnRecord
    order = allocate_slots({name: cls.id for name, cls in definitions.items()})
    records = []
    for index, name in enumerate(order):
        cls = definitions[name]
        if not isinstance(cls.spawn_records, (list, tuple)):
            raise ValueError(f'{name}.spawn_records must be an ordered list or tuple')
        spawns = []
        for spawn in cls.spawn_records:
            if not isinstance(spawn, SpawnRecord):
                raise ValueError(f'{name}: expected SpawnRecord declarations')
            if not isinstance(spawn.items, (list, tuple)) or len(spawn.items) > 8:
                raise ValueError(f'{name}: spawn records allow at most eight item overrides')
            spawns.append({**{field: getattr(spawn, field) for field in SPAWN_FIELDS},
                           'items': [item_reference(value) for value in spawn.items]})
        record = {
            'id': index, 'name': name, 'flags': cls.flags, 'mission_type': cls.mission_type,
            'description': cls.description, 'spawn_records': spawns,
            'triggers': [],
        }
        if cls.header_name is not None:
            record['header_name'] = cls.header_name
        validate_record(record)
        record['triggers'] = compile_owner_triggers(cls.triggers, 'full', recorder, texts, f'mission_templates/{name}')
        records.append(record)
    return ModuleDocument(kind='mission_templates', source_file='mission_templates.txt', version=version,
                          header=f'missionsfile version {version}', records=records)






class MissionTemplatesCompiler:
    def __init__(self, operations, maps=None):
        self.triggers = TriggerEncoder(operations)
        self.item_map = (operations.reference_maps() if maps is None else maps).get('item', {})

    def compile(self, document):
        if document.kind != 'mission_templates':
            raise ValueError('Expected mission_templates IR')
        records = ordered_missions(document.records)
        lines = [f'missionsfile version {document.version}', str(len(records))]
        for record in records:
            validate_record(record)
            name = record['name']
            lines.extend([
                f'mst_{name} {record.get("header_name", name)} {record["flags"]} {record["mission_type"]}',
                encode_text_value(record['description']) + ' ',
                str(len(record['spawn_records'])),
            ])
            for spawn in record['spawn_records']:
                fields = [str(spawn[field]) for field in SPAWN_FIELDS]
                fields.append(str(len(spawn['items'])))
                fields.extend(str(item_index(item, self.item_map)) for item in spawn['items'])
                lines.append(' '.join(fields))
            lines.append(str(len(record['triggers'])))
            lines.extend(self.triggers.compile_definition(TriggerDefinition.from_dict(trigger))
                         for trigger in record['triggers'])
        return '\n'.join(lines) + '\n'


def metadata_references(document):
    for r in document.records:
        for spawn in r['spawn_records']:
            for value in spawn['items']:
                yield value, 'item'

def operation_blocks(document):
    from src.compiler.owners import embedded_blocks
    return embedded_blocks(document)
