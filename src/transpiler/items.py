"""Generate items source classes with their established layout."""
import importlib
from src.compiler.items import validate_record
from src.compiler.items import ITEM_STATS
from src.ir0 import Param
from src.transpiler.operations import ENTITY_MANAGERS
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number

class ItemsTranspiler(AlphabeticalTranspiler):
    kind = 'items'
    class_name = 'Item'
    version = 3
    header_module = 'header_items'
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
        additional.update(('ItemMesh', 'ItemStats'))
        if 'identifier' in r:
            attributes['identifier'] = repr(r['identifier'])
        for field in ('display_name', 'plural_name'):
            attributes[field] = repr(r[field])
        attributes['meshes'] = '[' + ', '.join(f'ItemMesh({m["resource"]!r}, modifier={m["modifier"]})' for m in r['meshes']) + ']'
        attributes['flags'] = flag(r['flags'], ('itp_',), [(0xff, 'itp_type_'), (0xf00, ('itp_force_attach_', 'itp_attach_'))])
        attributes['capabilities'] = flag(r['capabilities'], ('itc_', 'itcf_'))
        attributes['modifier_bits'] = flag(r['modifier_bits'], ('imodbit_',))
        attributes['value'] = repr(r['value'])
        attributes['stats'] = 'ItemStats(' + ', '.join(f'{field}={r["stats"][field]!r}' for field in ITEM_STATS) + ')'
        attributes['factions'] = '[' + ', '.join(ref(v) for v in r['factions']) + ']'
        return attributes, prefix, refs, header_imports, additional

    def operation_methods(self, record):
        return []
