"""music.txt: named source tracks and lossless raw start/continuation masks."""

from src.compiler.owners import ordered_owners
from src.compiler.validation import token, integer
from src.ir0 import ModuleDocument


def validate_record(record):
    token(record['name'], 'track name')
    token(record['filename'], 'track filename')
    integer(record['flags'], 'track start flags')
    integer(record['continuation_mask'], 'track continuation mask')


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'track'):
        cls = definitions[base['name']]
        integer(cls.flags, 'track start flags')
        integer(cls.continue_flags, 'track additional continuation flags')
        if cls.continuation_mask is not None and cls.continue_flags != 0:
            raise ValueError(f'{base["name"]}: use continuation_mask or continue_flags, not both')
        continuation = cls.flags | cls.continue_flags if cls.continuation_mask is None else cls.continuation_mask
        record = {**base, 'filename': cls.filename, 'flags': cls.flags, 'continuation_mask': continuation}
        validate_record(record)
        records.append(record)
    return ModuleDocument('music', 'music.txt', 1, '', records, dict(previous.metadata) if previous else {})


def metadata_references(document):
    return iter(())


def operation_blocks(document):
    return iter(())


class MusicCompiler:
    def __init__(self, operations=None, maps=None):
        pass

    def compile(self, document):
        if document.kind != 'music' or document.version != 1:
            raise ValueError('Unsupported music IR')
        records = ordered_owners(document.records, 'track')
        lines = [str(len(records))]
        for record in records:
            validate_record(record)
            lines.append(f'{record["filename"]} {record["flags"]} {record["continuation_mask"]}')
        return '\n'.join(lines) + '\n'
