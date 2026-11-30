"""Skill declarations; numeric positions also identify packed troop skill fields."""

from .owners import EntityDefinition


class Skill(EntityDefinition):
    display_name = None
    flags = 0
    max_level = 10
    description = '.'
    _reference_type = 'skill'
