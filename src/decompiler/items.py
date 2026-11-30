"""item_kinds1.txt parsing and lightweight symbol scanning."""
from src.compiler.items import validate_record
from src.compiler.items import ITEM_STATS
from src.compiler.validation import numeric_token
from src.decompiler.operations import OperationDecompiler
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter
from src.ir0 import TriggerDefinition, decode_text_value

def read_record(r, logical, tokens, count, block, parse_operations):
    r.update({field: decode_text_value(next(tokens)) for field in ('display_name', 'plural_name')})
    r['meshes'] = [{'resource': next(tokens), 'modifier': int(next(tokens))} for _ in range(count('item mesh'))]
    r.update({field: int(next(tokens)) for field in ('flags', 'capabilities', 'value', 'modifier_bits')})
    r['stats'] = {'weight': numeric_token(next(tokens), 'item weight')}
    r['stats'].update({field: int(next(tokens)) for field in ITEM_STATS[1:]})
    r['factions'] = [{'type': 'faction', 'index': int(next(tokens))} for _ in range(count('item faction'))]
    r['triggers'] = []
    for trigger_index in range(count('trigger')):
        definition = TriggerDefinition(check=float(next(tokens)), shape='simple',
                                       name=f'{r["name"]}_trigger_{trigger_index + 1}',
                                       operations=parse_operations(tokens))
        r['triggers'].append(definition.to_dict())

def parse_document(content, parse_operations, metadata=None):
    return parse_table(content, kind='items', filename='item_kinds1.txt', header='itemsfile', prefix='itm_', version=3,
                       read_record=read_record, validate=validate_record, parse_operations=parse_operations, metadata=metadata,
                       repeated_names=True, repeat_suffix='_record', identifier_field='identifier')

def scan_ids(content):
    return [r["name"] for r in parse_document(content, skip_operations).records]

class ItemsDecompiler(DocumentWriter, OperationDecompiler):
    def parse(self, content, script_ids=()):
        metadata = None
        return parse_document(content, lambda tokens: self.parse_operations(tokens, script_ids), metadata)
