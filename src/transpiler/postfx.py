"""Alphabetical postfx source declarations with explicit numeric IDs."""
from src.compiler.postfx import validate_record
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number
from src.interlay import header_postfx as header


class PostFXTranspiler(AlphabeticalTranspiler):
    kind = 'postfx'
    class_name = 'PostFX'
    version = 1
    header_module = 'header_postfx'
    reserved_names = ()
    validate_record = staticmethod(validate_record)

    def format_fields(self, r, symbol, used, attributes):
        refs, header_imports, additional = set(), set(), set()
        attributes['flags'], names = header_number(r['flags'], header, ('fxf_',))
        header_imports.update(names)
        attributes['tonemap_operator'] = repr(r['tonemap_operator'])
        for field in ('params1', 'params2', 'params3'):
            attributes[field] = repr(tuple(r[field]))
        return attributes, [], refs, header_imports, additional
