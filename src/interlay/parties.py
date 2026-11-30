"""Map parties and their ordered member stacks."""

from dataclasses import dataclass
from .owners import EntityDefinition


@dataclass(frozen=True)
class PartyStack:
    troop: object
    count: int = 1
    wounded: int = 0
    flags: int = 0


class Party(EntityDefinition):
    display_name = None
    icon = 0
    flags = 0
    menu = 0
    template = 0
    faction = 0
    personality = 0
    current_personality = None
    ai_behavior = 0
    ai_target = 0
    current_ai_target = None
    position = (0, 0)
    current_position = None
    target_position = None
    position_z = 0
    direction = 0
    direction_radians = None
    stacks = ()
    enabled = 1
    record_number = None
    runtime_id = None
    _reference_type = 'party'
