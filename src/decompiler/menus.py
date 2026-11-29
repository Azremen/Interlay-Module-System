"""menus.txt parsing and lightweight symbol scanning."""
from src.compiler.menus import validate_record
from src.decompiler.operations import OperationDecompiler
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter
from src.ir0 import decode_text_value

def read_record(r, logical, tokens, count, block, parse_operations):
    r.update(flags=int(next(tokens)), text=decode_text_value(next(tokens)), mesh=next(tokens))
    r['operations'] = block()
    r['options'] = []
    for _ in range(count('menu option')):
        identifier = next(tokens)
        if not identifier.startswith('mno_') or len(identifier) == 4:
            raise ValueError(f'Invalid menu-option identifier: {identifier}')
        option = {'name': identifier[4:], 'conditions': block(), 'text': decode_text_value(next(tokens)),
                  'consequences': block(), 'door': decode_text_value(next(tokens))}
        r['options'].append(option)

def parse_document(content, parse_operations, metadata=None):
    return parse_table(content, kind='menus', filename='menus.txt', header='menusfile', prefix='menu_', version=1, read_record=read_record, validate=validate_record, parse_operations=parse_operations, metadata=metadata, repeated_names=False)

def scan_ids(content):
    return [r["name"] for r in parse_document(content, skip_operations).records]

class MenusDecompiler(DocumentWriter, OperationDecompiler):
    def parse(self, content, script_ids=()):
        metadata = None
        return parse_document(content, lambda tokens: self.parse_operations(tokens, script_ids), metadata)
