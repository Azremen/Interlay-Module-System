"""Alphabetical quests source declarations with explicit numeric IDs."""
from src.compiler.quests import validate_record
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number
from src.interlay import header_quests as header


class QuestsTranspiler(AlphabeticalTranspiler):
    kind = 'quests'
    class_name = 'Quest'
    version = 1
    header_module = 'header_quests'
    reserved_names = ()
    validate_record = staticmethod(validate_record)

    def format_fields(self, r, symbol, used, attributes):
        refs, header_imports, additional = set(), set(), set()
        for field in ('display_name', 'description'):
            attributes[field] = repr(r[field])
        attributes['flags'], names = header_number(r['flags'], header, ('qf_',))
        header_imports.update(names)
        return attributes, [], refs, header_imports, additional
