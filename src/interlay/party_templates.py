"""Declarative party_templates source records."""

from .owners import EntityDefinition


from dataclasses import dataclass


@dataclass(frozen=True)
class TroopStack:
    troop: object
    min_count: int = 1
    max_count: int = 1
    flags: int = 0


class PartyTemplate(EntityDefinition):
    display_name = None
    icon = 0
    flags = 0
    menu = 0
    faction = 0
    personality = 0
    stacks = ()
    _reference_type = 'party_tpl'
