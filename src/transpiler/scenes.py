"""Readable scene classes and named chest/passage references."""

from src.compiler.scenes import validate_record
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number
from src.ir0 import Param
from src.interlay import header_scenes as header


class ScenesTranspiler(AlphabeticalTranspiler):
    kind = 'scenes'
    class_name = 'Scene'
    version = 1
    header_module = 'header_scenes'
    validate_record = staticmethod(validate_record)

    def format_fields(self, record, symbol, used, attributes):
        if 'identifier' in record:
            attributes['identifier'] = repr(record['identifier'])
        attributes['display_name'] = repr(record['display_name'])
        attributes['flags'], imports = header_number(record['flags'], header, ('sf_',))
        for field in ('mesh', 'body', 'water_level', 'terrain_code', 'outer_terrain'):
            attributes[field] = repr(record[field])
        for field in ('min_pos', 'max_pos'):
            attributes[field] = repr(tuple(record[field]))
        refs = set()
        for field, manager in (('passages', 'scene'), ('chest_troops', 'troop')):
            entries = []
            for value in record[field]:
                index = Param.from_dict(value).index
                if field == 'passages' and index in (0, 100000):
                    entries.append(repr('exit' if index == 100000 else ''))
                else:
                    entries.append(f'{manager}[{index!r}]')
                    refs.add(manager)
            attributes[field] = '[' + ', '.join(entries) + ']'
        return attributes, [], refs, imports, set()
