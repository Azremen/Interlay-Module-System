"""Game-menu entry operations and explicitly ordered option attachments."""

from .owners import EntityDefinition
from .script import OperationBlock
from .blocks import ConditionalBlock


class MenuOption(ConditionalBlock):
    name = None
    text = '.'
    door = '.'


class Menu(EntityDefinition, OperationBlock):
    flags = 0
    text = '.'
    mesh = 'none'
    options = ()
    _reference_type = 'menu'
