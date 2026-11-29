"""Scene-prop source compilation and separate IR-to-TXT export."""

from src.compiler.owners import compile_owner_triggers, ordered_owners
from src.compiler.trigger_blocks import TriggerEncoder
from src.ir0 import ModuleDocument, TriggerDefinition, allocate_slots
from src.interlay.scene_props import get_spr_hit_points


def ordered_scene_props(records):
    return ordered_owners(records, 'scene prop')


def validate_record(record):
    for field in ('flags', 'hit_points'):
        if type(record[field]) is not int:
            raise ValueError(f'Scene prop {field} must be an integer')
    for field in ('mesh', 'physics'):
        value = record[field]
        if not isinstance(value, str) or not value or any(c.isspace() for c in value):
            raise ValueError(f'Scene prop {field} must be a resource-name token; use "0" for none')
    if not isinstance(record['triggers'], (list, tuple)):
        raise ValueError('Scene prop triggers must be an ordered list or tuple')
    for trigger in record['triggers']:
        if TriggerDefinition.from_dict(trigger).shape != 'simple':
            raise ValueError('Scene props require SimpleTrigger attachments')


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    version = 1
    order = allocate_slots({name: cls.id for name, cls in definitions.items()})
    records = []
    for index, name in enumerate(order):
        cls = definitions[name]
        if type(cls.flags) is not int:
            raise ValueError(f'{name}: scene prop flags must be an integer')
        record = {
            'id': index, 'name': name, 'flags': cls.flags,
            'hit_points': (get_spr_hit_points(cls.flags) if cls.header_hit_points is None
                           else cls.header_hit_points),
            'mesh': cls.mesh, 'physics': cls.physics, 'triggers': [],
        }
        validate_record(record)
        record['triggers'] = compile_owner_triggers(
            cls.triggers, 'simple', recorder, texts, f'scene_props/{name}',
        )
        records.append(record)
    return ModuleDocument(kind='scene_props', source_file='scene_props.txt', version=version,
                          header=f'scene_propsfile version {version}', records=records)






class ScenePropsCompiler:
    def __init__(self, operations, maps=None):
        self.triggers = TriggerEncoder(operations)

    def compile(self, document):
        if document.kind != 'scene_props':
            raise ValueError('Expected scene_props IR')
        records = ordered_scene_props(document.records)
        lines = [f'scene_propsfile version {document.version}', str(len(records))]
        for record in records:
            validate_record(record)
            lines.append(f'spr_{record["name"]} {record["flags"]} {record["hit_points"]} '
                         f'{record["mesh"]} {record["physics"]} {len(record["triggers"])}')
            lines.extend(self.triggers.compile_definition(TriggerDefinition.from_dict(trigger))
                         for trigger in record['triggers'])
        return '\n'.join(lines) + '\n'


def metadata_references(document):
    return iter(())

def operation_blocks(document):
    from src.compiler.owners import embedded_blocks
    return embedded_blocks(document)
