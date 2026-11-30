"""info_pages.txt source conversion, field validation, and TXT encoding."""
from src.compiler.owners import ordered_owners
from src.compiler.validation import token, inline_text
from src.ir0 import ModuleDocument, encode_text_value


def validate_record(record):
    token(record['name'], 'info_pages name')
    inline_text(record['title'], 'info page title')
    inline_text(record['text'], 'info page text')


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'info_pages'):
        name = base['name']
        cls = definitions[name]
        record = dict(base)
        record.update(title=cls.title if cls.title is not None else name, text=cls.text)
        validate_record(record)
        records.append(record)
    return ModuleDocument('info_pages', 'info_pages.txt', 1, 'infopagesfile version 1', records, dict(previous.metadata) if previous else {})


def metadata_references(document):
    return iter(())


def operation_blocks(document):
    return iter(())


class InfoPagesCompiler:
    def __init__(self, operations=None, maps=None):
        pass

    def compile(self, document):
        if document.kind != 'info_pages' or document.version != 1:
            raise ValueError('Unsupported info_pages IR')
        records = ordered_owners(document.records, 'info_pages')
        lines = ['infopagesfile version 1'] + [str(len(records))]
        for r in records:
            validate_record(r)
            lines.append(' '.join(['ip_' + r['name'], encode_text_value(r['title']), encode_text_value(r['text'])]))
        return '\n'.join(lines) + '\n'
