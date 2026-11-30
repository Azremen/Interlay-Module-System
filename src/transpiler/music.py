"""Alphabetical music source declarations with explicit numeric IDs."""
from src.compiler.music import validate_record
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number
from src.interlay import header_music as header


class MusicTranspiler(AlphabeticalTranspiler):
    kind = 'music'
    class_name = 'Track'
    version = 1
    header_module = 'header_music'
    reserved_names = ()
    validate_record = staticmethod(validate_record)

    def format_fields(self, r, symbol, used, attributes):
        refs, header_imports, additional = set(), set(), set()
        attributes['filename'] = repr(r['filename'])
        for field in ('flags', 'continuation_mask'):
            attributes[field], names = header_number(r[field], header, ('mtf_',))
            header_imports.update(names)
        return attributes, [], refs, header_imports, additional
