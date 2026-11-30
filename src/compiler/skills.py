"""Skill source records, validation, and count-only skills.txt encoding."""

from src.compiler.owners import ordered_owners
from src.compiler.validation import token, integer, inline_text
from src.ir0 import ModuleDocument, encode_text_value


def validate_record(record):
    token(record['name'], 'skill name')
    inline_text(record['display_name'], 'skill display name')
    inline_text(record['description'], 'skill description')
    integer(record['flags'], 'skill flags')
    if integer(record['max_level'], 'skill maximum level') < 0:
        raise ValueError('Skill maximum level must be nonnegative')


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'skill'):
        cls = definitions[base['name']]
        record = {**base, 'display_name': cls.display_name if cls.display_name is not None else base['name'],
                  'flags': cls.flags, 'max_level': cls.max_level, 'description': cls.description}
        validate_record(record)
        records.append(record)
    return ModuleDocument('skills', 'skills.txt', 1, '', records, dict(previous.metadata) if previous else {})


def metadata_references(document):
    return iter(())


def operation_blocks(document):
    return iter(())


class SkillsCompiler:
    def __init__(self, operations=None, maps=None):
        pass

    def compile(self, document):
        if document.kind != 'skills' or document.version != 1:
            raise ValueError('Unsupported skills IR')
        records = ordered_owners(document.records, 'skill')
        lines = [str(len(records))]
        for record in records:
            validate_record(record)
            lines.append(' '.join(['skl_' + record['name'], encode_text_value(record['display_name']),
                                   str(record['flags']), str(record['max_level']), encode_text_value(record['description'])]))
        return '\n'.join(lines) + '\n'
