"""Alphabetical info_pages source declarations with explicit numeric IDs."""
from src.compiler.info_pages import validate_record
from src.transpiler.entities import AlphabeticalTranspiler


class InfoPagesTranspiler(AlphabeticalTranspiler):
    kind = 'info_pages'
    class_name = 'InfoPage'
    version = 1
    header_module = None
    reserved_names = ()
    validate_record = staticmethod(validate_record)

    def format_fields(self, r, symbol, used, attributes):
        refs, header_imports, additional = set(), set(), set()
        attributes.update(title=repr(r['title']), text=repr(r['text']))
        return attributes, [], refs, header_imports, additional
