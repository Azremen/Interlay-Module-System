"""Parties retain initialization/state copies and exact coordinate tokens."""

from src.compiler.parties import validate_record, POSITIONS, REFERENCES
from src.compiler.party_templates import ICON_MASK
from src.decompiler.tokens import DocumentWriter
from src.ir0 import ModuleDocument, decode_text_value


def parse_document(content):
    tokens = iter(content.split())
    records, names = [], set()
    try:
        if [next(tokens) for _ in range(3)] != ['partiesfile', 'version', '1']:
            raise ValueError('Expected partiesfile version 1')
        count, repeated_count = int(next(tokens)), int(next(tokens))
        if count < 0 or repeated_count != count:
            raise ValueError('Party header counts must be equal and nonnegative')
        for index in range(count):
            record = {'id': index}
            record.update({field: int(next(tokens)) for field in ('enabled', 'record_number', 'runtime_id')})
            identifier = next(tokens)
            if not identifier.startswith('p_') or len(identifier) == 2 or identifier in names:
                raise ValueError('Invalid or duplicate party identifier')
            names.add(identifier)
            record.update(name=identifier[2:], display_name=decode_text_value(next(tokens)))
            packed = int(next(tokens))
            record.update(flags=packed & ~ICON_MASK, icon={'type': 'map_icon', 'index': packed & ICON_MASK})
            record.update({field: {'type': kind, 'index': int(next(tokens))} for field, kind in REFERENCES[1:4]})
            record.update({field: int(next(tokens)) for field in ('personality', 'current_personality', 'ai_behavior')})
            record.update({field: {'type': 'party', 'index': int(next(tokens))} for field in ('ai_target', 'current_ai_target')})
            record.update({field: [next(tokens) for _ in range(2)] for field in POSITIONS})
            record['position_z'] = next(tokens)
            stacks = int(next(tokens))
            if stacks < 0:
                raise ValueError('Negative party stack count')
            record['stacks'] = [{'troop': {'type': 'troop', 'index': int(next(tokens))},
                                 **{field: int(next(tokens)) for field in ('count', 'wounded', 'flags')}} for _ in range(stacks)]
            record['direction_radians'] = next(tokens)
            validate_record(record)
            records.append(record)
        if next(tokens, None) is not None:
            raise ValueError('Trailing party data')
    except (StopIteration, ValueError) as exc:
        raise ValueError(f'Invalid or truncated parties.txt: {exc}') from exc
    return ModuleDocument('parties', 'parties.txt', 1, 'partiesfile version 1', records)


def scan_ids(content):
    return [r['name'] for r in parse_document(content).records]


class PartiesDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        document = parse_document(content)
        tables = self.lookup.operation_entity_ids() if self.lookup else {}
        for record in document.records:
            refs = [(record[field], field) for field, _ in REFERENCES]
            refs.extend((s['troop'], 'troop') for s in record['stacks'])
            for value, field in refs:
                index = value['index']
                names = tables.get(value['type'], [])
                if 0 <= index < len(names) and not (field in ('menu', 'ai_target', 'current_ai_target') and index == 0):
                    value['id'] = names[index]
                    del value['index']
        return document
