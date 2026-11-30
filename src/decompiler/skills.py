"""Count-only skill tables retain row IDs, flags, and inline descriptions."""

from src.compiler.skills import validate_record
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter
from src.ir0 import decode_text_value


def read_record(record, logical, tokens, count, block, parse_operations):
    record.update(display_name=decode_text_value(next(tokens)), flags=int(next(tokens)),
                  max_level=int(next(tokens)), description=decode_text_value(next(tokens)))


def parse_document(content):
    return parse_table(content, kind='skills', filename='skills.txt', header=None, prefix='skl_', version=1,
                       read_record=read_record, validate=validate_record, parse_operations=skip_operations)


def scan_ids(content):
    return [record['name'] for record in parse_document(content).records]


class SkillsDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        return parse_document(content)
