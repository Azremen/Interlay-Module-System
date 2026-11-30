"""Every nested skin list remains ordered; voices retain their textual encoding."""

from src.compiler.skins import RESOURCES, RESOURCE_LISTS, validate_record, validate_document
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter
from src.ir0 import decode_text_value


def read_record(record, logical, tokens, count, block, parse_operations):
    record['flags'] = int(next(tokens))
    record.update({field: next(tokens) for field in RESOURCES[:4]})
    record['face_keys'] = []
    for _ in range(count('face keys')):
        name = next(tokens)
        if not name.startswith('skinkey_') or len(name) == 8:
            raise ValueError('Expected a skinkey_ localization identifier')
        record['face_keys'].append({'localization': name[8:], 'index': int(next(tokens)), 'flags': int(next(tokens)),
            'min_value': next(tokens), 'max_value': next(tokens), 'text': decode_text_value(next(tokens))})
    record.update({field: [next(tokens) for _ in range(count(field))] for field in RESOURCE_LISTS})
    record['face_textures'] = []
    for _ in range(count('face textures')):
        texture, color, hairs, colors = next(tokens), int(next(tokens)), count('hair textures'), count('hair colors')
        record['face_textures'].append({'texture': texture, 'color': color,
            'hair_textures': [next(tokens) for _ in range(hairs)], 'hair_colors': [int(next(tokens)) for _ in range(colors)]})
    record['voices'] = [{'kind': int(next(tokens)), 'sound': next(tokens)} for _ in range(count('voices'))]
    record.update(skeleton=next(tokens), scale=next(tokens))
    record.update({field: {'type': 'particle', 'index': int(next(tokens))} for field in ('blood_1', 'blood_2')})
    record['constraints'] = []
    for _ in range(count('constraints')):
        value, comparison, terms = next(tokens), int(next(tokens)), count('constraint terms')
        record['constraints'].append({'value': value, 'comparison': comparison,
            'terms': [[next(tokens), int(next(tokens))] for _ in range(terms)]})


def parse_document(content):
    document = parse_table(content, kind='skins', filename='skins.txt', header='skins_file', prefix='', version=1,
                       read_record=read_record, validate=validate_record, parse_operations=skip_operations)
    validate_document(document)
    return document


def scan_ids(content):
    return [r['name'] for r in parse_document(content).records]


class SkinsDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        document = parse_document(content)
        tables = self.lookup.operation_entity_ids() if self.lookup else {}
        particles, sounds = tables.get('particle', []), set(tables.get('sound', []))
        for record in document.records:
            for field in ('blood_1', 'blood_2'):
                index = record[field]['index']
                if 0 <= index < len(particles):
                    record[field] = {'type': 'particle', 'id': particles[index]}
            for voice in record['voices']:
                sound = voice['sound']
                if sound.startswith('snd_') and sound[4:] in sounds:
                    voice['sound'] = {'type': 'sound', 'id': sound[4:]}
        return document
