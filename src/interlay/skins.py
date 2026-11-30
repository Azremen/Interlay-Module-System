"""Skin resources and reusable face, texture, voice, and constraint declarations."""

from dataclasses import dataclass
from .owners import EntityDefinition


@dataclass(frozen=True)
class FaceKey:
    index: int
    flags: int = 0
    min_value: object = 0
    max_value: object = 1
    text: str = '.'
    localization: str | None = None


@dataclass(frozen=True)
class FaceTexture:
    texture: str
    color: int = 0
    hair_textures: tuple = ()
    hair_colors: tuple = ()


@dataclass(frozen=True)
class SkinVoice:
    kind: int
    sound: object


@dataclass(frozen=True)
class FaceConstraint:
    value: object
    comparison: int
    terms: tuple = ()


class Skin(EntityDefinition):
    flags = 0
    body = 'none'
    calf = 'none'
    hand = 'none'
    head = 'none'
    face_keys = ()
    hair_meshes = ()
    beard_meshes = ()
    hair_textures = ()
    beard_textures = ()
    face_textures = ()
    voices = ()
    skeleton = 'none'
    scale = 1
    blood_1 = 0
    blood_2 = 0
    constraints = ()
