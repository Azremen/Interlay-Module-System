"""Read every directed faction relation and preserve its original numeric token."""

from src.compiler.factions import validate_document
from src.decompiler.tokens import DocumentWriter
from src.ir0 import ModuleDocument, decode_text_value


def parse_document(content):
    tokens = iter(content.split())
    records, names = [], set()
    try:
        if [next(tokens) for _ in range(3)] != ['factionsfile', 'version', '1']:
            raise ValueError('Expected factionsfile version 1')
        count = int(next(tokens))
        if count < 0:
            raise ValueError('Negative faction count')
        for index in range(count):
            identifier = next(tokens)
            if not identifier.startswith('fac_') or len(identifier) == 4 or identifier in names:
                raise ValueError(f'Invalid or duplicate faction identifier: {identifier}')
            names.add(identifier)
            record = {'id': index, 'name': identifier[4:], 'display_name': decode_text_value(next(tokens)),
                      'flags': int(next(tokens)), 'color': int(next(tokens)),
                      'relations': [next(tokens) for _ in range(count)]}
            ranks = int(next(tokens))
            if ranks < 0:
                raise ValueError('Negative faction rank count')
            record['ranks'] = [decode_text_value(next(tokens)) for _ in range(ranks)]
            records.append(record)
        if next(tokens, None) is not None:
            raise ValueError('Trailing data after factions')
        document = ModuleDocument('factions', 'factions.txt', 1, 'factionsfile version 1', records)
        validate_document(document)
        return document
    except (StopIteration, ValueError) as exc:
        raise ValueError(f'Invalid or truncated factions.txt: {exc}') from exc


def scan_ids(content):
    return [record['name'] for record in parse_document(content).records]


class FactionsDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        return parse_document(content)
