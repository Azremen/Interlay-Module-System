"""Lossless actions.txt parsing, keeping action IDs and every sequence row."""

from src.compiler.animations import validate_document, INTEGER_FIELDS
from src.compiler.validation import numeric_token
from src.decompiler.tokens import DocumentWriter
from src.ir0 import ModuleDocument


def parse_document(content):
    tokens = iter(content.split())
    records, names = [], set()

    def count(label):
        value = int(next(tokens))
        if value < 0:
            raise ValueError(f'Negative {label} count')
        return value

    try:
        for index in range(count('action')):
            name, flags, master_flags = next(tokens), int(next(tokens)), int(next(tokens))
            if name in names:
                raise ValueError(f'Duplicate action name: {name}')
            names.add(name)
            sequences = []
            for _ in range(count('animation sequence')):
                sequence = {'duration': numeric_token(next(tokens), 'animation duration'), 'resource': next(tokens)}
                sequence.update({field: int(next(tokens)) for field in INTEGER_FIELDS})
                sequence['displacement'] = [numeric_token(next(tokens), 'animation displacement') for _ in range(3)]
                sequence['ragdoll_delay'] = numeric_token(next(tokens), 'animation ragdoll delay')
                sequences.append(sequence)
            records.append({'id': index, 'name': name, 'flags': flags,
                            'master_flags': master_flags, 'animations': sequences})
        if next(tokens, None) is not None:
            raise ValueError('Trailing data after declared actions')
    except (StopIteration, ValueError) as exc:
        raise ValueError(f'Invalid or truncated actions.txt: {exc}') from exc
    document = ModuleDocument('animations', 'actions.txt', 1, '', records)
    validate_document(document)
    return document


def scan_ids(content):
    return [record['name'] for record in parse_document(content).records]


class AnimationsDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        return parse_document(content)
