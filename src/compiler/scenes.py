"""Scene metadata, passage sentinels, and chest troop links."""

from src.compiler.owners import ordered_owners
from src.compiler.references import reference, resolve_reference
from src.compiler.validation import token, inline_text, integer, numeric_token, numeric_vector
from src.ir0 import ModuleDocument, encode_text_value


def validate_record(record):
    token(record['name'], 'scene name')
    if 'identifier' in record:
        token(record['identifier'], 'scene TXT identifier')
    inline_text(record['display_name'], 'scene display name')
    integer(record['flags'], 'scene flags')
    for field in ('mesh', 'body', 'terrain_code', 'outer_terrain'):
        token(record[field], 'scene ' + field)
    for field in ('min_pos', 'max_pos'):
        numeric_vector(record[field], 2, field)
    numeric_token(record['water_level'], 'water level')
    for field, kind in (('passages', 'scene'), ('chest_troops', 'troop')):
        if not isinstance(record[field], (list, tuple)):
            raise ValueError(f'Scene {field} must be an ordered list')
        for value in record[field]:
            reference(value, kind, True)


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'scene'):
        cls = definitions[base['name']]
        if not isinstance(cls.passages, (list, tuple)) or not isinstance(cls.chest_troops, (list, tuple)):
            raise ValueError('Scene passages and chest troops must be ordered lists')
        record = dict(base)
        if cls.identifier is not None:
            record['identifier'] = cls.identifier
        record.update(display_name=cls.display_name if cls.display_name is not None else base['name'],
                  flags=cls.flags, mesh=cls.mesh, body=cls.body,
                  min_pos=numeric_vector(cls.min_pos, 2, 'minimum position'),
                  max_pos=numeric_vector(cls.max_pos, 2, 'maximum position'),
                  water_level=numeric_token(cls.water_level, 'water level'), terrain_code=cls.terrain_code,
                  passages=[reference(100000 if v == 'exit' else 0 if v == '' else v, 'scene', True) for v in cls.passages],
                  chest_troops=[reference(v, 'troop', True) for v in cls.chest_troops], outer_terrain=cls.outer_terrain)
        validate_record(record)
        records.append(record)
    return ModuleDocument('scenes', 'scenes.txt', 1, 'scenesfile version 1', records,
                          dict(previous.metadata) if previous else {})


def metadata_references(document):
    for record in document.records:
        for value in record['passages']:
            yield value, 'scene'
        for value in record['chest_troops']:
            yield value, 'troop'


def operation_blocks(document):
    return iter(())


class ScenesCompiler:
    def __init__(self, operations=None, maps=None):
        self.maps = maps if maps is not None else operations.reference_maps() if operations else {}

    def compile(self, document):
        if document.kind != 'scenes' or document.version != 1:
            raise ValueError('Unsupported scenes IR')
        records = ordered_owners(document.records, 'scene')
        lines = ['scenesfile version 1', str(len(records))]
        for record in records:
            validate_record(record)
            lines.append(' '.join(['scn_' + record.get('identifier', record['name']), encode_text_value(record['display_name']), str(record['flags']),
                record['mesh'], record['body'], *(numeric_token(v, 'scene position') for f in ('min_pos', 'max_pos') for v in record[f]),
                numeric_token(record['water_level'], 'water level'), record['terrain_code']]))
            for field, kind in (('passages', 'scene'), ('chest_troops', 'troop')):
                lines.append(' '.join([str(len(record[field])), *(str(resolve_reference(v, kind, self.maps)) for v in record[field])]))
            lines.append(record['outer_terrain'])
        return '\n'.join(lines) + '\n'
