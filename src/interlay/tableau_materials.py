"""Tableau metadata and a script-backed drawing operation block."""

from .owners import EntityDefinition
from .script import OperationBlock


class Tableau(EntityDefinition, OperationBlock):
    flags = 0
    material = '0'
    width = 0
    height = 0
    min_x = 0
    min_y = 0
    max_x = 0
    max_y = 0
    _reference_type = 'tableau'
