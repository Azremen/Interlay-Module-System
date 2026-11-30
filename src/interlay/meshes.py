"""Declarative meshes source records."""

from .owners import EntityDefinition


class Mesh(EntityDefinition):
    flags = 0
    resource = ''
    translation = (0.0, 0.0, 0.0)
    rotation = (0.0, 0.0, 0.0)
    scale = (1.0, 1.0, 1.0)
    _reference_type = 'mesh'
