"""Map geometry is one document, with explicit ordered vertices and faces."""

from src.compiler.owners import ordered_owners, discover_classes
from src.compiler.validation import token, integer, numeric_token, numeric_vector
from src.ir0 import ModuleDocument


def validate_record(record):
    token(record['name'], 'map geometry name')
    for field in ('vertices', 'faces'):
        if not isinstance(record[field], (list, tuple)):
            raise ValueError('Map geometry requires ordered vertices and faces')
    for vertex in record['vertices']:
        numeric_vector(vertex, 3, 'map vertex')
    for face in record['faces']:
        integer(face['terrain'], 'map face terrain')
        integer(face['flags'], 'map face flags')
        if not isinstance(face['vertices'], (list, tuple)) or len(face['vertices']) < 3:
            raise ValueError('Map faces require at least three vertex indices')
        for index in face['vertices']:
            if not 0 <= integer(index, 'map vertex index') < len(record['vertices']):
                raise ValueError('Map face vertex index is outside the vertex table')


def validate_document(document):
    records = ordered_owners(document.records, 'map geometry')
    if len(records) > 1:
        raise ValueError('A project has at most one world-map geometry declaration')
    for record in records:
        validate_record(record)


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    from interlay.map import MapFace, MapGeometry

    records = []
    classes = list(discover_classes(modules, MapGeometry))
    if len(classes) > 1:
        raise ValueError('A project has at most one world-map geometry declaration')
    for cls in classes:
        base = {'id': 0, 'name': cls.__name__}
        if not isinstance(cls.vertices, (list, tuple)) or not isinstance(cls.faces, (list, tuple)):
            raise ValueError('Map geometry requires ordered vertices and faces')
        if any(not isinstance(face, MapFace) for face in cls.faces):
            raise ValueError('Map faces require MapFace declarations')
        if any(not isinstance(face.vertices, (list, tuple)) for face in cls.faces):
            raise ValueError('Map face vertices require an ordered index list')
        record = {**base, 'vertices': [numeric_vector(v, 3, 'map vertex') for v in cls.vertices],
                  'faces': [{'terrain': f.terrain, 'flags': f.flags, 'vertices': list(f.vertices)} for f in cls.faces]}
        records.append(record)
    document = ModuleDocument('map', 'map.txt', 1, '', records, dict(previous.metadata) if previous else {})
    validate_document(document)
    return document


def metadata_references(document):
    return iter(())


def operation_blocks(document):
    return iter(())


class MapCompiler:
    def __init__(self, operations=None, maps=None):
        pass

    def compile(self, document):
        if document.kind != 'map' or document.version != 1:
            raise ValueError('Unsupported map IR')
        validate_document(document)
        record = document.records[0] if document.records else {'vertices': [], 'faces': []}
        lines = [str(len(record['vertices']))]
        lines.extend(' '.join(numeric_token(v, 'map vertex') for v in vertex) for vertex in record['vertices'])
        lines.append(str(len(record['faces'])))
        lines.extend(' '.join(map(str, [f['terrain'], f['flags'], len(f['vertices']), *f['vertices']])) for f in record['faces'])
        return '\n'.join(lines) + '\n'
