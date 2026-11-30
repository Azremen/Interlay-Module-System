"""Alphabetical meshes source declarations with explicit numeric IDs."""
from src.compiler.meshes import validate_record
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number
from src.interlay import header_meshes as header


class MeshesTranspiler(AlphabeticalTranspiler):
    kind = 'meshes'
    class_name = 'Mesh'
    version = 1
    header_module = 'header_meshes'
    reserved_names = ()
    validate_record = staticmethod(validate_record)

    def format_fields(self, r, symbol, used, attributes):
        refs, header_imports, additional = set(), set(), set()
        attributes.update(resource=repr(r['resource']))
        attributes['flags'], names = header_number(r['flags'], header, ('render_order_',))
        header_imports.update(names)
        for field in ('translation', 'rotation', 'scale'):
            attributes[field] = repr(tuple(r[field]))
        return attributes, [], refs, header_imports, additional
