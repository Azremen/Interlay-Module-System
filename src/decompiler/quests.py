"""quests.txt parsing and lightweight identifier scanning."""
from src.compiler.quests import validate_record
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter
from src.ir0 import decode_text_value


def read_record(r, logical, tokens, count, block, parse_operations):
    r.update(display_name=decode_text_value(next(tokens)), flags=int(next(tokens)), description=decode_text_value(next(tokens)))


def parse_document(content):
    return parse_table(content, kind='quests', filename='quests.txt', header='questsfile', prefix='qst_', version=1,
                       read_record=read_record, validate=validate_record, parse_operations=skip_operations)


def scan_ids(content):
    return [r['name'] for r in parse_document(content).records]


class QuestsDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        return parse_document(content)
