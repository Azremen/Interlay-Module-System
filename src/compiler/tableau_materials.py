"""tableau_materials.txt: source compilation, field validation, and TXT encoding."""
from src.ir0 import ModuleDocument, Operation
from src.compiler.owners import ordered_owners
from src.compiler.validation import integer, token, operations
from src.compiler.trigger_blocks import TriggerEncoder
TABLEAU_FIELDS = ('flags', 'width', 'height', 'min_x', 'min_y', 'max_x', 'max_y')


def validate_record(record):
    token(record['name'], 'tableau_materials name')
    token(record['material'], 'tableau material')
    for field in TABLEAU_FIELDS:
        integer(record[field], f'tableau {field}')
    operations(record, 'operations')

def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    metadata = dict(previous.metadata) if previous else {}
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'tableau_materials'):
        name, index = base['name'], base['id']
        cls = definitions[name]
        owner = 'tableau_materials/' + name
        record = {'name': name, 'id': index}
        record.update({field: getattr(cls, field) for field in TABLEAU_FIELDS})
        record.update(material=cls.material, operations=[])
        validate_record(record)
        record['operations'] = [op.to_dict() for op in recorder.record(cls().run, owner + '/run', texts)]
        validate_record(record)
        records.append(record)
    return ModuleDocument('tableau_materials', 'tableau_materials.txt', 1, '', records, metadata)

class TableauMaterialsCompiler:
    def __init__(self, operations, maps=None):
        self.operations = operations
        self.maps = operations.reference_maps() if maps is None else maps
        self.triggers = TriggerEncoder(operations)

    def block(self, operations):
        return self.operations.compile_operations([Operation.from_dict(op) for op in operations])

    def compile(self, document):
        if document.kind != 'tableau_materials' or document.version != 1:
            raise ValueError('Unsupported tableau_materials IR')
        records = ordered_owners(document.records, 'tableau_materials')
        lines = [] + [str(len(records))]
        for r in records:
            validate_record(r)
            lines.append(' '.join(['tab_' + r['name'], str(r['flags']), r['material'],
                                   *(str(r[f]) for f in TABLEAU_FIELDS[1:]), self.block(r['operations'])]))
        return '\n'.join(lines) + '\n'

def metadata_references(document):
    return iter(())

def operation_blocks(document):
    for r in document.records:
        yield 'tableau_materials/' + r['name'] + '/run', [Operation.from_dict(op) for op in r['operations']]
