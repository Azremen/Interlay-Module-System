"""
Interlay Runtime Package

Provides the runtime environment for transpiled scripts:
- ops: All 1423 operations as callable functions
- vars: l (locals), g (globals), reg (registers)
- refs: Entity reference managers (item, troop, etc.)
"""

from .vars import l, g, reg, L, G, VarRef
from .text import String, QuickString
from .script import OperationBlock, Script
from .triggers import SimpleTrigger, Trigger
from .logic import (
    n, this_or_next, try_begin, else_try,
    try_for_range, try_for_range_backwards, try_for_parties,
    try_for_agents, try_for_prop_instances, try_for_players,
    try_for_dict_keys
)
from .refs import (
    EntityRef,
    string, str_, item, troop, faction, quest,
    party_template, party, scene, mission_template,
    menu, script, particle, scene_prop, sound,
    map_icon, skill, mesh, presentation,
    quick_string, qstr, track, tableau, animation
)

__all__ = [
    'OperationBlock', 'Script', 'SimpleTrigger', 'Trigger',
    'String', 'QuickString',
    # Logic helpers
    'n', 'this_or_next', 'try_begin', 'else_try',
    'try_for_range', 'try_for_range_backwards', 'try_for_parties',
    'try_for_agents', 'try_for_prop_instances', 'try_for_players',
    'try_for_dict_keys',
    # Variable managers (lowercase preferred)
    'l', 'g', 'reg',
    # Uppercase aliases for compatibility
    'L', 'G',
    'VarRef',
    # Entity managers
    'EntityRef',
    'string', 'str_', 'item', 'troop', 'faction', 'quest',
    'party_template', 'party', 'scene', 'mission_template',
    'menu', 'script', 'particle', 'scene_prop', 'sound',
    'map_icon', 'skill', 'mesh', 'presentation',
    'quick_string', 'qstr', 'track', 'tableau', 'animation',
]
