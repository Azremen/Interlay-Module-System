"""postfx.txt parsing and lightweight identifier scanning."""
from src.compiler.postfx import validate_record
from src.compiler.validation import numeric_token
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter


def read_record(r, logical, tokens, count, block, parse_operations):
    r.update(flags=int(next(tokens)), tonemap_operator=int(next(tokens)))
    for field in ('params1', 'params2', 'params3'):
        r[field] = [numeric_token(next(tokens), field) for _ in range(4)]


def parse_document(content):
    return parse_table(content, kind='postfx', filename='postfx.txt', header='postfx_paramsfile', prefix='pfx_', version=1,
                       read_record=read_record, validate=validate_record, parse_operations=skip_operations)


def scan_ids(content):
    return [r['name'] for r in parse_document(content).records]


class PostFXDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        return parse_document(content)
