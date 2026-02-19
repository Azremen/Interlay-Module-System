"""
Entity Reference Managers

Provides managers for all entity types (items, troops, factions, etc.).
Each manager creates EntityRef objects that can be serialized back to IR0.
"""

from typing import Dict, Union, Any
from .base import Entity


class EntityRef(Entity):
    """Reference to a game entity.
    
    Stores the entity type and index, can be serialized back to IR0.
    """
    
    def __init__(self, etype: str, index: Union[int, str]):
        self.type = etype
        self.index = index
    
    def __repr__(self) -> str:
        if isinstance(self.index, str):
            return f"{self.type}[{self.index!r}]"
        return f'{self.type}[{self.index}]'
    
    def to_ir0(self) -> dict:
        """Convert to IR0 parameter format."""
        if isinstance(self.index, str):
            return {'type': self.type, 'id': self.index}
        return {'type': self.type, 'index': self.index}
    
    def __eq__(self, other) -> bool:
        if isinstance(other, EntityRef):
            return self.type == other.type and self.index == other.index
        return False
    
    def __hash__(self) -> int:
        return hash((self.type, self.index))


class EntityManager:
    """Manager for entity references of a specific type."""
    
    def __init__(self, entity_type: str):
        self._type = entity_type
        self._cache: Dict[Any, EntityRef] = {}
    
    def __getitem__(self, index: Union[int, str]) -> EntityRef:
        if index not in self._cache:
            self._cache[index] = EntityRef(self._type, index)
        return self._cache[index]
    
    def __repr__(self) -> str:
        return f'<EntityManager:{self._type}>'


# Entity reference managers - all 25 types
string = EntityManager('string')
item = EntityManager('item')
troop = EntityManager('troop')
faction = EntityManager('faction')
quest = EntityManager('quest')
party_template = EntityManager('party_tpl')
party = EntityManager('party')
scene = EntityManager('scene')
mission_template = EntityManager('mission_tpl')
menu = EntityManager('menu')
script = EntityManager('script')
particle = EntityManager('particle')
scene_prop = EntityManager('scene_prop')
sound = EntityManager('sound')
map_icon = EntityManager('map_icon')
skill = EntityManager('skill')
mesh = EntityManager('mesh')
presentation = EntityManager('presentation')
quick_string = EntityManager('qstr')
track = EntityManager('track')
tableau = EntityManager('tableau')
animation = EntityManager('animation')

# Aliases for common shorthand
str_ = string  # Avoid conflict with builtin str
qstr = quick_string
