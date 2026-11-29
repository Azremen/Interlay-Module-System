"""Declared animation sequences and engine-addressable action groups."""

from .base import Entity
from .owners import EntityDefinition


class Animation(Entity):
    """One resource/frame sequence, expanded at every ordered action attachment."""

    duration = 0.0
    resource = ''
    start_frame = 0
    end_frame = 0
    flags = 0
    sound_timing = 0
    displacement = (0.0, 0.0, 0.0)
    ragdoll_delay = 0.0

    @classmethod
    def to_ir0(cls):
        raise ValueError('Animation is a sequence; pass an Action group to game operations')


class Action(EntityDefinition):
    """A named actions.txt group, referenced by the animation operation tag."""

    flags = 0
    master_flags = 0
    animations = ()
    _reference_type = 'animation'
