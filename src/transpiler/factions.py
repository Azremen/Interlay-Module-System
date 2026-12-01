"""Named directed rows keep faction matrices explicit and lossless."""

from src.compiler.factions import validate_record, validate_document
from src.compiler.owners import ordered_owners
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number
from src.interlay import header_factions as header


class FactionsTranspiler(AlphabeticalTranspiler):
    kind = 'factions'
    class_name = 'Faction'
    version = 1
    header_module = 'header_factions'
    validate_record = staticmethod(validate_record)

    def validate_document(self, document):
        validate_document(document)

    def format_fields(self, record, symbol, used, attributes):
        attributes['display_name'] = repr(record['display_name'])
        attributes['flags'], imports = header_number(record['flags'], header, ('ff_always_',))
        attributes['color'] = hex(record['color'])
        names = [r['name'] for r in ordered_owners(self.document.records, 'faction')]
        attributes['relation_row'] = '{' + ', '.join(
            f'faction[{name!r}]: {value!r}' for name, value in zip(names, record['relations'])) + '}'
        attributes['ranks'] = repr(list(record['ranks']))
        return attributes, [], {'faction'}, imports, set()
