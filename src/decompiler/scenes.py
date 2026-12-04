"""Decode scene metadata and preserve zero/exit passage sentinels."""

from src.compiler.scenes import validate_record
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter
from src.ir0 import decode_text_value


def read_record(record, logical, tokens, count, block, parse_operations):
    record.update(display_name=decode_text_value(next(tokens)), flags=int(next(tokens)), mesh=next(tokens), body=next(tokens),
                  min_pos=[next(tokens) for _ in range(2)], max_pos=[next(tokens) for _ in range(2)],
                  water_level=next(tokens), terrain_code=next(tokens))
    for field, kind in (('passages', 'scene'), ('chest_troops', 'troop')):
        record[field] = [{'type': kind, 'index': int(next(tokens))} for _ in range(count(field))]
    record['outer_terrain'] = next(tokens)


def parse_document(content):
    return parse_table(content, kind='scenes', filename='scenes.txt', header='scenesfile', prefix='scn_', version=1,
                       read_record=read_record, validate=validate_record, parse_operations=skip_operations,
                       repeated_names=True, repeat_suffix='_record', identifier_field='identifier')


def scan_ids(content):
    return [r['name'] for r in parse_document(content).records]


class ScenesDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        document = parse_document(content)
        tables = self.lookup.operation_entity_ids() if self.lookup else {}
        for record in document.records:
            for field in ('passages', 'chest_troops'):
                for value in record[field]:
                    index = value['index']
                    names = tables.get(value['type'], [])
                    if 0 <= index < len(names) and not (field == 'passages' and index in (0, 100000)):
                        value['id'] = names[index]
                        del value['index']
        return document
