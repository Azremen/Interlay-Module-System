"""Parse packed icons and every troop-stack slot, including interior empties."""

from src.compiler.party_templates import validate_record, ICON_MASK
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter
from src.ir0 import decode_text_value


def read_record(r, logical, tokens, count, block, parse_operations):
    r['display_name'] = decode_text_value(next(tokens))
    packed = int(next(tokens))
    r.update(flags=packed & ~ICON_MASK, icon={'type': 'map_icon', 'index': packed & ICON_MASK},
             menu={'type': 'menu', 'index': int(next(tokens))},
             faction={'type': 'faction', 'index': int(next(tokens))}, personality=int(next(tokens)), stacks=[])
    for _ in range(6):
        troop = int(next(tokens))
        r['stacks'].append(None if troop == -1 else {
            'troop': {'type': 'troop', 'index': troop}, 'min_count': int(next(tokens)),
            'max_count': int(next(tokens)), 'flags': int(next(tokens)),
        })


def parse_document(content):
    return parse_table(content, kind='party_templates', filename='party_templates.txt',
                       header='partytemplatesfile', prefix='pt_', version=1,
                       read_record=read_record, validate=validate_record, parse_operations=skip_operations)


def scan_ids(content):
    return [record['name'] for record in parse_document(content).records]


class PartyTemplatesDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        document = parse_document(content)
        names = self.lookup.operation_entity_ids() if self.lookup else {}
        for record in document.records:
            values = [record['icon'], record['menu'], record['faction'],
                      *(s['troop'] for s in record['stacks'] if s is not None)]
            for value in values:
                table = names.get(value['type'], [])
                index = value['index']
                if 0 <= index < len(table) and not (value['type'] == 'menu' and index == 0):
                    value['id'] = table[index]
                    del value['index']
        return document
