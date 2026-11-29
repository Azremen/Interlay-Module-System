"""Mission-template metadata; embedded code uses ordinary Trigger classes."""

from dataclasses import dataclass
from .owners import TriggerOwner


@dataclass
class SpawnRecord:
    entry_point: int
    spawn_flags: int = 0
    alter_flags: int = 0
    ai_flags: int = 0
    troop_count: int = 1
    items: tuple | list = ()


class MissionTemplate(TriggerOwner):
    flags = 0
    mission_type = -1
    description = ''
    spawn_records = ()
    header_name = None
    _reference_type = 'mission_tpl'


mtf_battle_mode = 0x00000002
mtef_visitor_source = 0x00000010
aif_start_alarmed = 0x00000010
