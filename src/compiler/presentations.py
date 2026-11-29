"""Presentation source compilation and separate IR-to-TXT export."""

from src.compiler.owners import compile_owner_triggers, ordered_owners
from src.compiler.trigger_blocks import TriggerEncoder
from src.ir0 import ModuleDocument, Param, TriggerDefinition, allocate_slots


def ordered_presentations(records):
    return ordered_owners(records, 'presentation')


def mesh_index(value):
    if type(value) is int:
        return value
    if hasattr(value, 'to_ir0'):
        value = value.to_ir0()
    if not isinstance(value, (dict, Param)):
        raise ValueError('Presentation background_mesh requires a numeric mesh reference or raw index')
    param = value if isinstance(value, Param) else Param.from_dict(value)
    if param.type != 'mesh' or type(param.index) is not int:
        raise ValueError('Presentation background_mesh requires a numeric mesh reference or raw index')
    return param.index


def validate_record(record):
    if type(record['flags']) is not int:
        raise ValueError('Presentation flags must be an integer')
    mesh_index(record['background_mesh'])
    if not isinstance(record['triggers'], (list, tuple)):
        raise ValueError('Presentation triggers must be an ordered list or tuple')
    for trigger in record['triggers']:
        if TriggerDefinition.from_dict(trigger).shape != 'simple':
            raise ValueError('Presentations require SimpleTrigger attachments')


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    version = 1
    order = allocate_slots({name: cls.id for name, cls in definitions.items()})
    records = []
    for index, name in enumerate(order):
        cls = definitions[name]
        record = {
            'id': index, 'name': name, 'flags': cls.flags,
            'background_mesh': {'type': 'mesh', 'index': mesh_index(cls.background_mesh)},
            'triggers': [],
        }
        validate_record(record)
        record['triggers'] = compile_owner_triggers(
            cls.triggers, 'simple', recorder, texts, f'presentations/{name}',
        )
        records.append(record)
    return ModuleDocument(kind='presentations', source_file='presentations.txt', version=version,
                          header=f'presentationsfile version {version}', records=records)






class PresentationsCompiler:
    def __init__(self, operations, maps=None):
        self.triggers = TriggerEncoder(operations)

    def compile(self, document):
        if document.kind != 'presentations':
            raise ValueError('Expected presentations IR')
        records = ordered_presentations(document.records)
        lines = [f'presentationsfile version {document.version}', str(len(records))]
        for record in records:
            validate_record(record)
            lines.append(f'prsnt_{record["name"]} {record["flags"]} '
                         f'{mesh_index(record["background_mesh"])} {len(record["triggers"])}')
            lines.extend(self.triggers.compile_definition(TriggerDefinition.from_dict(trigger))
                         for trigger in record['triggers'])
        return '\n'.join(lines) + '\n'


def metadata_references(document):
    return iter(())

def operation_blocks(document):
    from src.compiler.owners import embedded_blocks
    return embedded_blocks(document)
