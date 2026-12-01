"""Readable nested skin declarations, without inferred resource deduplication."""

from src.compiler.skins import RESOURCES, RESOURCE_LISTS, validate_record, validate_document
from src.ir0 import Param
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number
from src.interlay import header_skins as header


class SkinsTranspiler(AlphabeticalTranspiler):
    kind = 'skins'
    class_name = 'Skin'
    version = 1
    header_module = 'header_skins'
    reserved_names = ('FaceKey', 'FaceTexture', 'SkinVoice', 'FaceConstraint')
    validate_record = staticmethod(validate_record)

    def validate_document(self, document):
        validate_document(document)

    def format_fields(self, record, symbol, used, attributes):
        refs, additional = set(), set()
        attributes['flags'], imports = header_number(record['flags'], header, ('skf_',), [(0xf, 'skf_use_morph_key_')])
        attributes.update({field: repr(record[field]) for field in (*RESOURCES, *RESOURCE_LISTS, 'scale')})
        def ref(value, manager):
            refs.add(manager)
            return f'{manager}[{Param.from_dict(value).index!r}]'
        def declarations(field, base, expressions):
            expressions = list(expressions)
            if expressions:
                additional.add(base)
            attributes[field] = '[\n' + ''.join('        ' + value + ',\n' for value in expressions) + '    ]'
        declarations('face_keys', 'FaceKey', (
            f'FaceKey(index={k["index"]}, flags={k["flags"]}, min_value={k["min_value"]!r}, max_value={k["max_value"]!r}, '
            f'text={k["text"]!r}, localization={k["localization"]!r})' for k in record['face_keys']))
        declarations('face_textures', 'FaceTexture', (
            f'FaceTexture(texture={f["texture"]!r}, color={f["color"]}, hair_textures={tuple(f["hair_textures"])!r}, '
            f'hair_colors={tuple(f["hair_colors"])!r})' for f in record['face_textures']))
        declarations('voices', 'SkinVoice', (
            f'SkinVoice(kind={v["kind"]}, sound=' + (repr(v['sound']) if isinstance(v['sound'], str) else ref(v['sound'], 'sound')) + ')'
            for v in record['voices']))
        for field in ('blood_1', 'blood_2'):
            attributes[field] = ref(record[field], 'particle')
        declarations('constraints', 'FaceConstraint', (
            f'FaceConstraint(value={c["value"]!r}, comparison={c["comparison"]}, terms={tuple(tuple(t) for t in c["terms"])!r})'
            for c in record['constraints']))
        return attributes, [], refs, imports, additional
