"""Item metadata and simple event attachments."""

from dataclasses import dataclass
from .owners import TriggerOwner


@dataclass(frozen=True)
class ItemMesh:
    resource: str
    modifier: int = 0


@dataclass(frozen=True)
class ItemStats:
    weight: str | float = 0.0
    abundance: int = 100
    head_armor: int = 0
    body_armor: int = 0
    leg_armor: int = 0
    difficulty: int = 0
    hit_points: int = 0
    speed_rating: int = 0
    missile_speed: int = 0
    weapon_length: int = 0
    max_ammo: int = 0
    thrust_damage: int = 0
    swing_damage: int = 0


class Item(TriggerOwner):
    identifier = None
    display_name = None
    plural_name = None
    meshes = ()
    flags = 0
    capabilities = 0
    value = 0
    modifier_bits = 0
    stats = ItemStats()
    factions = ()
    _reference_type = 'item'
