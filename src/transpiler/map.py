"""Publish world-map geometry as explicit rows, suitable for build-time macros."""

import json
from pathlib import Path

from src.compiler.map import validate_document
from src.ir0 import ModuleDocument
from src.transpiler.files import publish_sources


class MapTranspiler:
    def __init__(self, output_dir):
        self.output_dir = Path(output_dir)

    def transpile_document(self, path):
        document = ModuleDocument.from_dict(json.loads(Path(path).read_text(encoding='utf-8')))
        if document.kind != 'map' or document.version != 1:
            raise ValueError('Unsupported map IR')
        validate_document(document)
        directory = self.output_dir / 'map'
        directory.mkdir(parents=True, exist_ok=True)
        generated = {'__init__.py': ''}
        if not document.records:
            publish_sources(directory, generated)
            return {'vertices': 0, 'faces': 0}
        record = document.records[0]
        vertices = '[\n' + ''.join(f'        {tuple(v)!r},\n' for v in record['vertices']) + '    ]'
        faces = '[\n' + ''.join(
            f'        MapFace(terrain={f["terrain"]}, flags={f["flags"]}, vertices={tuple(f["vertices"])!r}),\n'
            for f in record['faces']) + '    ]'
        generated['geometry.py'] = ('from interlay.map import MapGeometry, MapFace\n\n\n'
            f'class world_map(MapGeometry):\n    vertices = {vertices}\n    faces = {faces}\n')
        publish_sources(directory, generated)
        return {'vertices': len(record['vertices']), 'faces': len(record['faces'])}
