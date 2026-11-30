"""Read fixed particle scalar, curve, and emission fields."""

from src.compiler.particle_systems import SCALARS, CURVES, VECTORS, validate_record
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter


def read_record(record, logical, tokens, count, block, parse_operations):
    record.update(flags=int(next(tokens)), mesh=next(tokens), number=int(next(tokens)))
    record.update({field: next(tokens) for field in SCALARS[:5]})
    record.update({field: [[next(tokens) for _ in range(2)] for _ in range(2)] for field in CURVES})
    record.update({field: [next(tokens) for _ in range(3)] for field in VECTORS})
    record.update({field: next(tokens) for field in SCALARS[5:]})


def parse_document(content):
    return parse_table(content, kind='particle_systems', filename='particle_systems.txt', header='particle_systemsfile',
                       prefix='psys_', version=1, read_record=read_record, validate=validate_record, parse_operations=skip_operations)


def scan_ids(content):
    return [r['name'] for r in parse_document(content).records]


class ParticleSystemsDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        return parse_document(content)
