"""meshes.txt source conversion, field validation, and TXT encoding."""
from src.compiler.owners import ordered_owners
from src.compiler.validation import token, inline_text, integer, numeric_token, numeric_vector
from src.ir0 import ModuleDocument, encode_text_value


def validate_record(record):
    token(record['name'], 'meshes name')
    integer(record['flags'], 'mesh flags')
    inline_text(record['resource'], 'mesh resource')
    for field in ('translation', 'rotation', 'scale'):
        numeric_vector(record[field], 3, 'mesh ' + field)


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'meshes'):
        name = base['name']
        cls = definitions[name]
        record = dict(base)
        record.update(flags=cls.flags, resource=cls.resource)
        record.update({field: numeric_vector(getattr(cls, field), 3, field) for field in ('translation', 'rotation', 'scale')})
        validate_record(record)
        records.append(record)
    return ModuleDocument('meshes', 'meshes.txt', 1, '', records, dict(previous.metadata) if previous else {})


def metadata_references(document):
    return iter(())


def operation_blocks(document):
    return iter(())


class MeshesCompiler:
    def __init__(self, operations=None, maps=None):
        pass

    def compile(self, document):
        if document.kind != 'meshes' or document.version != 1:
            raise ValueError('Unsupported meshes IR')
        records = ordered_owners(document.records, 'meshes')
        lines = [] + [str(len(records))]
        for r in records:
            validate_record(r)
            lines.append(' '.join(['mesh_' + r['name'], str(r['flags']), encode_text_value(r['resource']), *(numeric_token(v, field) for field in ('translation', 'rotation', 'scale') for v in r[field])]))
        return '\n'.join(lines) + '\n'
