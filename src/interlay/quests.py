"""Declarative quests source records."""

from .owners import EntityDefinition


class Quest(EntityDefinition):
    display_name = None
    flags = 0
    description = '.'
    _reference_type = 'quest'
