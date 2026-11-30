"""quests.txt source conversion, field validation, and TXT encoding."""
from src.compiler.owners import ordered_owners
from src.compiler.validation import token, inline_text, integer
from src.ir0 import ModuleDocument, encode_text_value


def validate_record(record):
    token(record['name'], 'quests name')
    inline_text(record['display_name'], 'quest name')
    integer(record['flags'], 'quest flags')
    inline_text(record['description'], 'quest description')


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'quests'):
        name = base['name']
        cls = definitions[name]
        record = dict(base)
        record.update(display_name=cls.display_name if cls.display_name is not None else name, flags=cls.flags, description=cls.description)
        validate_record(record)
        records.append(record)
    return ModuleDocument('quests', 'quests.txt', 1, 'questsfile version 1', records, dict(previous.metadata) if previous else {})


def metadata_references(document):
    return iter(())


def operation_blocks(document):
    return iter(())


class QuestsCompiler:
    def __init__(self, operations=None, maps=None):
        pass

    def compile(self, document):
        if document.kind != 'quests' or document.version != 1:
            raise ValueError('Unsupported quests IR')
        records = ordered_owners(document.records, 'quests')
        lines = ['questsfile version 1'] + [str(len(records))]
        for r in records:
            validate_record(r)
            lines.append(' '.join(['qst_' + r['name'], encode_text_value(r['display_name']), str(r['flags']), encode_text_value(r['description'])]))
        return '\n'.join(lines) + '\n'
