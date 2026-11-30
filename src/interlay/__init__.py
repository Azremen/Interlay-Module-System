"""
Interlay Runtime Package

Provides the runtime environment for transpiled scripts:
- ops: All 1423 operations as callable functions
- vars: l (locals), g (globals), reg (registers)
- refs: Entity reference managers (item, troop, etc.)
"""

from .vars import l, g, reg, L, G, VarRef, GlobalVariable
from .text import String, QuickString
from .script import OperationBlock, Script
from .triggers import SimpleTrigger, Trigger
from .mission_templates import MissionTemplate, SpawnRecord
from .presentations import Presentation
from .scene_props import SceneProp
from .troops import Troop, Attributes, WeaponProficiencies, InventorySlot
from .items import Item, ItemMesh, ItemStats
from .sounds import Sound, SoundFile, SoundSample
from .animations import Action, Animation
from .quests import Quest
from .info_pages import InfoPage
from .meshes import Mesh
from .postfx import PostFX
from .music import Track
from .party_templates import PartyTemplate, TroopStack
from .factions import Faction
from .skills import Skill
from .parties import Party, PartyStack
from .scenes import Scene
from .particle_systems import ParticleSystem
from .skins import Skin, FaceKey, FaceTexture, SkinVoice, FaceConstraint
from .map import MapGeometry, MapFace
from .map_icons import MapIcon
from .tableau_materials import Tableau
from .menus import Menu, MenuOption
from .dialogues import Dialogue, DialogueState, Speaker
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
    'MissionTemplate', 'SpawnRecord', 'Presentation', 'SceneProp',
    'Troop', 'Attributes', 'WeaponProficiencies', 'InventorySlot',
    'Quest', 'InfoPage', 'Mesh', 'PostFX', 'Track', 'PartyTemplate', 'TroopStack',
    'Faction', 'Skill',
    'Party', 'PartyStack', 'Scene', 'ParticleSystem',
    'Skin', 'FaceKey', 'FaceTexture', 'SkinVoice', 'FaceConstraint', 'MapGeometry', 'MapFace',
    'Action', 'Animation',
    'Sound', 'SoundFile', 'SoundSample',
    'Item', 'ItemMesh', 'ItemStats', 'MapIcon', 'Tableau', 'Menu', 'MenuOption',
    'Dialogue', 'DialogueState', 'Speaker',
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
    'GlobalVariable',
    # Entity managers
    'EntityRef',
    'string', 'str_', 'item', 'troop', 'faction', 'quest',
    'party_template', 'party', 'scene', 'mission_template',
    'menu', 'script', 'particle', 'scene_prop', 'sound',
    'map_icon', 'skill', 'mesh', 'presentation',
    'quick_string', 'qstr', 'track', 'tableau', 'animation',
]
