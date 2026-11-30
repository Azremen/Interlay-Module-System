"""Faction relation-matrix construction and lossless factions.txt encoding."""

from collections.abc import Mapping

from src.compiler.owners import ordered_owners
from src.compiler.references import resolve_reference
from src.compiler.validation import token, integer, inline_text, numeric_token
from src.ir0 import ModuleDocument, encode_text_value


def validate_record(record):
    token(record['name'], 'faction name')
    inline_text(record['display_name'], 'faction display name')
    integer(record['flags'], 'faction flags')
    integer(record['color'], 'faction color')
    if not isinstance(record['relations'], (list, tuple)):
        raise ValueError('Faction IR relations require an ordered row')
    for value in record['relations']:
        numeric_token(value, 'faction relation')
    if not isinstance(record['ranks'], (list, tuple)):
        raise ValueError('Faction ranks require an ordered list')
    for rank in record['ranks']:
        inline_text(rank, 'faction rank')


def validate_document(document):
    records = ordered_owners(document.records, 'faction')
    for record in records:
        validate_record(record)
        if len(record['relations']) != len(records):
            raise ValueError('Faction relation matrix must have one column per faction')


def relation_entries(value, maps, size):
    if isinstance(value, Mapping):
        value = list(value.items())
    if not isinstance(value, (list, tuple)):
        raise ValueError('Faction relations require a mapping or ordered target/value pairs')
    seen = set()
    for entry in value:
        if not isinstance(entry, (list, tuple)) or len(entry) != 2:
            raise ValueError('Faction relations require target/value pairs')
        index = resolve_reference(entry[0], 'faction', maps)
        if not 0 <= index < size:
            raise ValueError('Faction relation target is outside the faction table')
        if index in seen:
            raise ValueError('Duplicate faction relation target')
        seen.add(index)
        yield index, numeric_token(entry[1], 'faction relation')


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    records = ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'faction')
    size = len(records)
    matrix = [['0.000000'] * size for _ in records]
    # Follow SDK precedence: later table rows overwrite earlier symmetric declarations.
    for record in records:
        cls = definitions[record['name']]
        index = record['id']
        matrix[index][index] = numeric_token(cls.coherence, 'faction coherence')
        for target, value in relation_entries(cls.relations, maps, size):
            matrix[index][target] = matrix[target][index] = value
    # A decompiled row overrides only this direction, preserving arbitrary matrices.
    for record in records:
        cls = definitions[record['name']]
        index = record['id']
        if cls.relation_row is not None:
            for target, value in relation_entries(cls.relation_row, maps, size):
                matrix[index][target] = value
        if not isinstance(cls.ranks, (list, tuple)):
            raise ValueError('Faction ranks require an ordered list')
        record.update(display_name=cls.display_name if cls.display_name is not None else record['name'],
                      flags=cls.flags, color=cls.color, relations=matrix[index], ranks=list(cls.ranks))
    document = ModuleDocument('factions', 'factions.txt', 1, 'factionsfile version 1', records,
                              dict(previous.metadata) if previous else {})
    validate_document(document)
    return document


def metadata_references(document):
    return iter(())


def operation_blocks(document):
    return iter(())


class FactionsCompiler:
    def __init__(self, operations=None, maps=None):
        pass

    def compile(self, document):
        if document.kind != 'factions' or document.version != 1:
            raise ValueError('Unsupported factions IR')
        validate_document(document)
        records = ordered_owners(document.records, 'faction')
        lines = ['factionsfile version 1', str(len(records))]
        for record in records:
            lines.append(' '.join(['fac_' + record['name'], encode_text_value(record['display_name']),
                                   str(record['flags']), str(record['color'])]))
            lines.append(' '.join(numeric_token(value, 'faction relation') for value in record['relations']))
            lines.append(' '.join([str(len(record['ranks'])), *(encode_text_value(rank) for rank in record['ranks'])]))
        return '\n'.join(lines) + '\n'
