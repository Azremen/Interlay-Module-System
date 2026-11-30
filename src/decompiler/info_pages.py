"""info_pages.txt parsing and lightweight identifier scanning."""
from src.compiler.info_pages import validate_record
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter
from src.ir0 import decode_text_value


def read_record(r, logical, tokens, count, block, parse_operations):
    r.update(title=decode_text_value(next(tokens)), text=decode_text_value(next(tokens)))


def parse_document(content):
    return parse_table(content, kind='info_pages', filename='info_pages.txt', header='infopagesfile', prefix='ip_', version=1,
                       read_record=read_record, validate=validate_record, parse_operations=skip_operations)


def scan_ids(content):
    return [r['name'] for r in parse_document(content).records]


class InfoPagesDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        return parse_document(content)
