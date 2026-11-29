"""map_icons.txt parsing and lightweight symbol scanning."""
from src.compiler.map_icons import validate_record
from src.compiler.validation import numeric_token
from src.decompiler.operations import OperationDecompiler
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter
from src.ir0 import TriggerDefinition

def read_record(r, logical, tokens, count, block, parse_operations):
    r.update(flags=int(next(tokens)), mesh=next(tokens), scale=numeric_token(next(tokens), 'icon scale'),
             sound={'type': 'sound', 'index': int(next(tokens))})
    r['offset'] = [numeric_token(next(tokens), 'icon offset') for _ in range(3)]
    r['triggers'] = []
    for trigger_index in range(count('trigger')):
        definition = TriggerDefinition(check=float(next(tokens)), shape='simple',
                                       name=f'{r["name"]}_trigger_{trigger_index + 1}',
                                       operations=parse_operations(tokens))
        r['triggers'].append(definition.to_dict())

def parse_document(content, parse_operations, metadata=None):
    return parse_table(content, kind='map_icons', filename='map_icons.txt', header='map_icons_file', prefix='', version=1, read_record=read_record, validate=validate_record, parse_operations=parse_operations, metadata=metadata, repeated_names=False)

def scan_ids(content):
    return [r["name"] for r in parse_document(content, skip_operations).records]

class MapIconsDecompiler(DocumentWriter, OperationDecompiler):
    def parse(self, content, script_ids=()):
        metadata = None
        return parse_document(content, lambda tokens: self.parse_operations(tokens, script_ids), metadata)
