"""Particle classes retain the module-system paired-key layout."""

from src.compiler.particle_systems import SCALARS, CURVES, VECTORS, validate_record
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number
from src.interlay import header_particle_systems as header


class ParticleSystemsTranspiler(AlphabeticalTranspiler):
    kind = 'particle_systems'
    class_name = 'ParticleSystem'
    version = 1
    header_module = 'header_particle_systems'
    validate_record = staticmethod(validate_record)

    def format_fields(self, record, symbol, used, attributes):
        attributes['flags'], imports = header_number(record['flags'], header, ('psf_',), [(0x300, 'psf_billboard_')])
        attributes.update(mesh=repr(record['mesh']), number=repr(record['number']))
        attributes.update({field: repr(record[field]) for field in SCALARS})
        attributes.update({field: repr(tuple(record[field])) for field in VECTORS})
        attributes.update({field: repr(tuple(tuple(pair) for pair in record[field])) for field in CURVES})
        return attributes, [], set(), imports, set()
