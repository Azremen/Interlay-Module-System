"""Particle fields and paired keys, preserving all numeric spellings."""

from src.compiler.owners import ordered_owners
from src.compiler.validation import token, integer, numeric_token, numeric_vector
from src.ir0 import ModuleDocument

SCALARS = ('life', 'damping', 'gravity', 'turbulence_size', 'turbulence_strength',
           'emit_direction_randomness', 'rotation_speed', 'rotation_damping')
CURVES = ('alpha', 'red', 'green', 'blue', 'scale')
VECTORS = ('emit_box', 'emit_velocity')


def validate_record(record):
    token(record['name'], 'particle name')
    token(record['mesh'], 'particle mesh')
    integer(record['flags'], 'particle flags')
    if integer(record['number'], 'particle number') < 0:
        raise ValueError('Particle emission count must be nonnegative')
    for field in SCALARS:
        numeric_token(record[field], field)
    for field in VECTORS:
        numeric_vector(record[field], 3, field)
    for field in CURVES:
        if not isinstance(record[field], (list, tuple)) or len(record[field]) != 2:
            raise ValueError(f'{field} requires two time/magnitude keys')
        for pair in record[field]:
            numeric_vector(pair, 2, field)


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    records = []
    for base in ordered_owners([{'name': n, 'id': cls.id} for n, cls in definitions.items()], 'particle'):
        cls = definitions[base['name']]
        record = {**base, 'flags': cls.flags, 'mesh': cls.mesh, 'number': cls.number}
        # Validate shape before normalizing, so invalid macro values produce useful errors.
        record.update({field: getattr(cls, field) for field in (*SCALARS, *VECTORS, *CURVES)})
        validate_record(record)
        record.update({field: numeric_token(record[field], field) for field in SCALARS})
        record.update({field: numeric_vector(record[field], 3, field) for field in VECTORS})
        record.update({field: [numeric_vector(pair, 2, field) for pair in record[field]] for field in CURVES})
        records.append(record)
    return ModuleDocument('particle_systems', 'particle_systems.txt', 1, 'particle_systemsfile version 1', records,
                          dict(previous.metadata) if previous else {})


def metadata_references(document):
    return iter(())


def operation_blocks(document):
    return iter(())


class ParticleSystemsCompiler:
    def __init__(self, operations=None, maps=None):
        pass

    def compile(self, document):
        if document.kind != 'particle_systems' or document.version != 1:
            raise ValueError('Unsupported particle IR')
        records = ordered_owners(document.records, 'particle')
        lines = ['particle_systemsfile version 1', str(len(records))]
        for record in records:
            validate_record(record)
            row = ['psys_' + record['name'], str(record['flags']), record['mesh'], str(record['number'])]
            row.extend(numeric_token(record[field], field) for field in SCALARS[:5])
            row.extend(numeric_token(value, field) for field in CURVES for pair in record[field] for value in pair)
            row.extend(numeric_token(value, field) for field in VECTORS for value in record[field])
            row.extend(numeric_token(record[field], field) for field in SCALARS[5:])
            lines.append(' '.join(row))
        return '\n'.join(lines) + '\n'
