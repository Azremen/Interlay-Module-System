"""Alphabetical skill classes with explicit engine positions."""

from src.compiler.skills import validate_record
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number
from src.interlay import header_skills as header


class SkillsTranspiler(AlphabeticalTranspiler):
    kind = 'skills'
    class_name = 'Skill'
    version = 1
    header_module = 'header_skills'
    validate_record = staticmethod(validate_record)

    def format_fields(self, record, symbol, used, attributes):
        attributes['display_name'] = repr(record['display_name'])
        attributes['flags'], imports = header_number(record['flags'], header, ('sf_',), [(3, 'sf_base_att_')])
        attributes['max_level'] = repr(record['max_level'])
        attributes['description'] = repr(record['description'])
        return attributes, [], set(), imports, set()
