"""postfx.txt source conversion, field validation, and TXT encoding."""
from src.compiler.owners import ordered_owners
from src.compiler.validation import token, integer, numeric_token, numeric_vector
from src.ir0 import ModuleDocument


def validate_record(record):
    token(record['name'], 'postfx name')
    integer(record['flags'], 'postfx flags')
    integer(record['tonemap_operator'], 'tonemap operator')
    for field in ('params1', 'params2', 'params3'):
        numeric_vector(record[field], 4, field)


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'postfx'):
        name = base['name']
        cls = definitions[name]
        record = dict(base)
        record.update(flags=cls.flags, tonemap_operator=cls.tonemap_operator)
        record.update({field: numeric_vector(getattr(cls, field), 4, field) for field in ('params1', 'params2', 'params3')})
        validate_record(record)
        records.append(record)
    return ModuleDocument('postfx', 'postfx.txt', 1, 'postfx_paramsfile version 1', records, dict(previous.metadata) if previous else {})


def metadata_references(document):
    return iter(())


def operation_blocks(document):
    return iter(())


class PostFXCompiler:
    def __init__(self, operations=None, maps=None):
        pass

    def compile(self, document):
        if document.kind != 'postfx' or document.version != 1:
            raise ValueError('Unsupported postfx IR')
        records = ordered_owners(document.records, 'postfx')
        lines = ['postfx_paramsfile version 1'] + [str(len(records))]
        for r in records:
            validate_record(r)
            lines.append(' '.join(['pfx_' + r['name'], str(r['flags']), str(r['tonemap_operator']), *(numeric_token(v, field) for field in ('params1', 'params2', 'params3') for v in r[field])]))
        return '\n'.join(lines) + '\n'
