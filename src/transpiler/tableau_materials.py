"""Generate tableau_materials source classes with their established layout."""
import importlib
from src.compiler.tableau_materials import validate_record
from src.compiler.tableau_materials import TABLEAU_FIELDS
from src.ir0 import Param
from src.transpiler.operations import ENTITY_MANAGERS
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number

class TableauMaterialsTranspiler(AlphabeticalTranspiler):
    kind = 'tableau_materials'
    class_name = 'Tableau'
    version = 1
    header_module = None
    has_triggers = False
    validate_record = staticmethod(validate_record)

    def format_fields(self, r, symbol, used, attributes):
        prefix = []
        refs, header_imports, additional = set(), set(), set()
        header = importlib.import_module('src.interlay.' + self.header_module) if self.header_module else None
        def ref(value):
            param = Param.from_dict(value)
            manager = ENTITY_MANAGERS[param.type]
            refs.add(manager)
            return f'{manager}[{param.index!r}]'
        def flag(value, prefixes, packed=()):
            text, names = header_number(value, header, prefixes, packed)
            header_imports.update(names)
            return text
        attributes.update({field: repr(r[field]) for field in TABLEAU_FIELDS})
        attributes['material'] = repr(r['material'])
        return attributes, prefix, refs, header_imports, additional

    def operation_methods(self, record):
        return [('run', record['operations'])]
