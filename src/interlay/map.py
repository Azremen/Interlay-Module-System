"""World-map vertices and polygon faces, independent of scene geometry."""

from dataclasses import dataclass


@dataclass(frozen=True)
class MapFace:
    terrain: int
    flags: int
    vertices: tuple


class MapGeometry:
    vertices = ()
    faces = ()
