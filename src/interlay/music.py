"""Declarative music source records."""

from .owners import EntityDefinition


class Track(EntityDefinition):
    filename = ''
    flags = 0
    continue_flags = 0
    continuation_mask = None
    _reference_type = 'track'
