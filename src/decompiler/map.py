"""World-map coordinates retain lexical precision; polygon indices stay ordered."""

from src.compiler.map import validate_document
from src.decompiler.tokens import DocumentWriter
from src.ir0 import ModuleDocument


def parse_document(content):
    tokens = iter(content.split())
    def count():
        value = int(next(tokens))
        if value < 0:
            raise ValueError('Negative map count')
        return value
    try:
        vertices = [[next(tokens) for _ in range(3)] for _ in range(count())]
        faces = []
        for _ in range(count()):
            terrain, flags = int(next(tokens)), int(next(tokens))
            faces.append({'terrain': terrain, 'flags': flags, 'vertices': [int(next(tokens)) for _ in range(count())]})
        if next(tokens, None) is not None:
            raise ValueError('Trailing map geometry data')
        document = ModuleDocument('map', 'map.txt', 1, '', [
            {'id': 0, 'name': 'world_map', 'vertices': vertices, 'faces': faces}])
        validate_document(document)
        return document
    except (StopIteration, ValueError) as exc:
        raise ValueError(f'Invalid or truncated map.txt: {exc}') from exc


def scan_ids(content):
    return [r['name'] for r in parse_document(content).records]


class MapDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        return parse_document(content)
