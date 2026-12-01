"""Generate map_icons source classes with their established layout."""
import importlib
from src.compiler.map_icons import validate_record
from src.ir0 import Param
from src.transpiler.operations import ENTITY_MANAGERS
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number

class MapIconsTranspiler(AlphabeticalTranspiler):
    kind = 'map_icons'
    class_name = 'MapIcon'
    version = 1
    header_module = 'header_map_icons'
    has_triggers = True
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
        attributes.update(flags=flag(r['flags'], ('mcn_',)), mesh=repr(r['mesh']), scale=repr(r['scale']),
                          sound=ref(r['sound']), offset=repr(tuple(r['offset'])))
        return attributes, prefix, refs, header_imports, additional

    def operation_methods(self, record):
        return []
