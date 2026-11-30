"""Nested skin records, named voice tokens, and particle references."""

from src.compiler.owners import ordered_owners
from src.compiler.references import reference, resolve_reference
from src.compiler.validation import token, integer, inline_text, numeric_token
from src.ir0 import ModuleDocument, Param, encode_text_value

RESOURCES = ('body', 'calf', 'hand', 'head', 'skeleton')
RESOURCE_LISTS = ('hair_meshes', 'beard_meshes', 'hair_textures', 'beard_textures')


def ordered(value, label):
    if not isinstance(value, (list, tuple)):
        raise ValueError(label + ' requires an ordered list')
    return value


def validate_record(record):
    token(record['name'], 'skin name')
    integer(record['flags'], 'skin flags')
    for field in RESOURCES:
        token(record[field], field)
    for field in RESOURCE_LISTS:
        for value in ordered(record[field], field):
            token(value, field)
    for key in ordered(record['face_keys'], 'face keys'):
        token(key['localization'], 'face key localization')
        integer(key['index'], 'face key index')
        integer(key['flags'], 'face key flags')
        numeric_token(key['min_value'], 'face key minimum')
        numeric_token(key['max_value'], 'face key maximum')
        inline_text(key['text'], 'face key text')
    for face in ordered(record['face_textures'], 'face textures'):
        token(face['texture'], 'face texture')
        integer(face['color'], 'face color')
        for texture in ordered(face['hair_textures'], 'face hair textures'):
            token(texture, 'face hair texture')
        for color in ordered(face['hair_colors'], 'face hair colors'):
            integer(color, 'hair color')
    for voice in ordered(record['voices'], 'voices'):
        integer(voice['kind'], 'voice kind')
        if isinstance(voice['sound'], str):
            token(voice['sound'], 'voice sound token')
        else:
            reference(voice['sound'], 'sound', True)
    numeric_token(record['scale'], 'skin scale')
    for field in ('blood_1', 'blood_2'):
        reference(record[field], 'particle', True)
    for constraint in ordered(record['constraints'], 'face constraints'):
        numeric_token(constraint['value'], 'constraint value')
        integer(constraint['comparison'], 'constraint comparison')
        for term in ordered(constraint['terms'], 'constraint terms'):
            if not isinstance(term, (list, tuple)) or len(term) != 2:
                raise ValueError('Face constraints require weight/key-index pairs')
            numeric_token(term[0], 'constraint weight')
            integer(term[1], 'constraint face-key index')


def validate_document(document):
    if len(ordered_owners(document.records, 'skin')) > 16:
        raise ValueError('The engine supports at most sixteen skin slots')
    for record in document.records:
        validate_record(record)


def voice_token(value, maps):
    if isinstance(value, str):
        return token(value, 'voice sound token')
    param = Param.from_dict(reference(value, 'sound', True))
    index = resolve_reference(value, 'sound', maps)
    name = param.index if isinstance(param.index, str) else next(
        (name for name, number in maps.get('sound', {}).items() if number == index), None)
    if name is None:
        raise ValueError('Numeric skin voice references require the sound table; use a raw sound token otherwise')
    return 'snd_' + name


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    from interlay.skins import FaceKey, FaceTexture, SkinVoice, FaceConstraint

    records = []
    for base in ordered_owners([{'name': n, 'id': cls.id} for n, cls in definitions.items()], 'skin'):
        cls = definitions[base['name']]
        record = {**base, 'flags': cls.flags, **{field: getattr(cls, field) for field in RESOURCES},
                  **{field: list(ordered(getattr(cls, field), field)) for field in RESOURCE_LISTS},
                  'scale': numeric_token(cls.scale, 'skin scale')}
        record['face_keys'] = []
        for key in ordered(cls.face_keys, 'face keys'):
            if not isinstance(key, FaceKey):
                raise ValueError('face_keys requires FaceKey values')
            localization = key.localization
            if localization is None:
                inline_text(key.text, 'face key text')
                localization = key.text.translate(str.maketrans(" '`()-\t", '_______', ',|')).lower()
            record['face_keys'].append({'localization': localization, 'index': key.index, 'flags': key.flags,
                'min_value': numeric_token(key.min_value, 'face key minimum'),
                'max_value': numeric_token(key.max_value, 'face key maximum'), 'text': key.text})
        record['face_textures'] = []
        for face in ordered(cls.face_textures, 'face textures'):
            if not isinstance(face, FaceTexture):
                raise ValueError('face_textures requires FaceTexture values')
            record['face_textures'].append({'texture': face.texture, 'color': face.color,
                'hair_textures': list(ordered(face.hair_textures, 'face hair textures')),
                'hair_colors': list(ordered(face.hair_colors, 'face hair colors'))})
        record['voices'] = []
        for voice in ordered(cls.voices, 'voices'):
            if not isinstance(voice, SkinVoice):
                raise ValueError('voices requires SkinVoice values')
            sound = voice.sound if isinstance(voice.sound, str) else reference(voice.sound, 'sound', True)
            voice_token(sound, maps)
            record['voices'].append({'kind': voice.kind, 'sound': sound})
        record.update({field: reference(getattr(cls, field), 'particle', True) for field in ('blood_1', 'blood_2')})
        record['constraints'] = []
        for constraint in ordered(cls.constraints, 'face constraints'):
            if not isinstance(constraint, FaceConstraint):
                raise ValueError('constraints requires FaceConstraint values')
            terms = ordered(constraint.terms, 'constraint terms')
            if any(not isinstance(term, (list, tuple)) or len(term) != 2 for term in terms):
                raise ValueError('Face constraints require weight/key-index pairs')
            record['constraints'].append({'value': numeric_token(constraint.value, 'constraint value'),
                'comparison': constraint.comparison,
                'terms': [[numeric_token(weight, 'constraint weight'), index] for weight, index in terms]})
        records.append(record)
    document = ModuleDocument('skins', 'skins.txt', 1, 'skins_file version 1', records,
                              dict(previous.metadata) if previous else {})
    validate_document(document)
    return document


def metadata_references(document):
    for record in document.records:
        for field in ('blood_1', 'blood_2'):
            yield record[field], 'particle'
        for voice in record['voices']:
            if not isinstance(voice['sound'], str):
                yield voice['sound'], 'sound'


def operation_blocks(document):
    return iter(())


class SkinsCompiler:
    def __init__(self, operations=None, maps=None):
        self.maps = maps if maps is not None else operations.reference_maps() if operations else {}

    def compile(self, document):
        if document.kind != 'skins' or document.version != 1:
            raise ValueError('Unsupported skins IR')
        validate_document(document)
        records = ordered_owners(document.records, 'skin')
        lines = ['skins_file version 1', str(len(records))]
        for record in records:
            row = [record['name'], str(record['flags']), *(record[f] for f in RESOURCES[:4]), str(len(record['face_keys']))]
            for key in record['face_keys']:
                row.extend(['skinkey_' + key['localization'], str(key['index']), str(key['flags']),
                            numeric_token(key['min_value'], 'key minimum'), numeric_token(key['max_value'], 'key maximum'),
                            encode_text_value(key['text'])])
            for field in RESOURCE_LISTS:
                row.extend([str(len(record[field])), *record[field]])
            row.append(str(len(record['face_textures'])))
            for face in record['face_textures']:
                row.extend([face['texture'], str(face['color']), str(len(face['hair_textures'])), str(len(face['hair_colors'])),
                            *face['hair_textures'], *(str(v) for v in face['hair_colors'])])
            row.append(str(len(record['voices'])))
            for voice in record['voices']:
                row.extend([str(voice['kind']), voice_token(voice['sound'], self.maps)])
            row.extend([record['skeleton'], numeric_token(record['scale'], 'skin scale'),
                        *(str(resolve_reference(record[f], 'particle', self.maps)) for f in ('blood_1', 'blood_2')),
                        str(len(record['constraints']))])
            for constraint in record['constraints']:
                row.extend([numeric_token(constraint['value'], 'constraint value'), str(constraint['comparison']), str(len(constraint['terms']))])
                row.extend(v for weight, index in constraint['terms'] for v in (numeric_token(weight, 'constraint weight'), str(index)))
            lines.append(' '.join(row))
        return '\n'.join(lines) + '\n'
