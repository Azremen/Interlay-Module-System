"""meshes.txt parsing and lightweight identifier scanning."""
from src.compiler.meshes import validate_record
from src.compiler.validation import numeric_token
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter


def read_record(r, logical, tokens, count, block, parse_operations):
    r.update(flags=int(next(tokens)), resource=next(tokens))
    for field in ('translation', 'rotation', 'scale'):
        r[field] = [numeric_token(next(tokens), field) for _ in range(3)]


def parse_document(content):
    return parse_table(content, kind='meshes', filename='meshes.txt', header=None, prefix='mesh_', version=1,
                       read_record=read_record, validate=validate_record, parse_operations=skip_operations)


def scan_ids(content):
    return [r['name'] for r in parse_document(content).records]


class MeshesDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        return parse_document(content)
