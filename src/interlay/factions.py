"""Faction declarations with SDK-style symmetric relations and exact row overrides."""

from .owners import EntityDefinition


class Faction(EntityDefinition):
    display_name = None
    flags = 0
    color = 0xaaaaaa
    coherence = 0.0
    relations = ()
    relation_row = None
    ranks = ()
    _reference_type = 'faction'
