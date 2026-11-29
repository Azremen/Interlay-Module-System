"""Troop definitions; numeric table IDs are independent of source organization."""

from dataclasses import dataclass
from .owners import EntityDefinition


@dataclass(frozen=True)
class Attributes:
    strength: int = 0
    agility: int = 0
    intelligence: int = 0
    charisma: int = 0
    level: int = 0


@dataclass(frozen=True)
class WeaponProficiencies:
    one_handed: int = 0
    two_handed: int = 0
    polearm: int = 0
    archery: int = 0
    crossbow: int = 0
    throwing: int = 0
    firearm: int = 0


@dataclass(frozen=True)
class InventorySlot:
    item: object = -1
    modifier: int = 0


class Troop(EntityDefinition):
    display_name = None
    plural_name = None
    image = '0'
    flags = 0
    scene_entry = 0
    reserved = 0
    faction = 0
    upgrade_troops = (0, 0)
    inventory = ()
    attributes = Attributes()
    proficiencies = WeaponProficiencies()
    skills = 0
    face_1 = 0
    face_2 = 0
    _reference_type = 'troop'


tf_male = 0
tf_female = 1
tf_undead = 2
troop_type_mask = 0xf
tf_hero = 0x10
tf_inactive = 0x20
tf_unkillable = 0x40
tf_allways_fall_dead = 0x80
tf_no_capture_alive = 0x100
tf_mounted = 0x400
tf_is_merchant = 0x1000
tf_randomize_face = 0x8000
tf_guarantee_boots = 0x100000
tf_guarantee_armor = 0x200000
tf_guarantee_helmet = 0x400000
tf_guarantee_gloves = 0x800000
tf_guarantee_horse = 0x1000000
tf_guarantee_shield = 0x2000000
tf_guarantee_ranged = 0x4000000
tf_guarantee_polearm = 0x8000000
tf_unmoveable_in_party_window = 0x10000000


def entry(value):
    return (value << 16) & 0xff0000
