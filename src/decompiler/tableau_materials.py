"""tableau_materials.txt parsing and lightweight symbol scanning."""
from src.compiler.tableau_materials import validate_record
from src.compiler.tableau_materials import TABLEAU_FIELDS
from src.decompiler.operations import OperationDecompiler
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter

def read_record(r, logical, tokens, count, block, parse_operations):
    r.update(flags=int(next(tokens)), material=next(tokens))
    r.update({field: int(next(tokens)) for field in TABLEAU_FIELDS[1:]})
    r['operations'] = block()

def parse_document(content, parse_operations, metadata=None):
    return parse_table(content, kind='tableau_materials', filename='tableau_materials.txt', header=None, prefix='tab_', version=1, read_record=read_record, validate=validate_record, parse_operations=parse_operations, metadata=metadata, repeated_names=False)

def scan_ids(content):
    return [r["name"] for r in parse_document(content, skip_operations).records]

class TableauMaterialsDecompiler(DocumentWriter, OperationDecompiler):
    def parse(self, content, script_ids=()):
        metadata = None
        return parse_document(content, lambda tokens: self.parse_operations(tokens, script_ids), metadata)
