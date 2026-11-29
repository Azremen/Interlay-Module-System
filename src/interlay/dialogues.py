"""Dialogue lines and optional state-name metadata."""

from dataclasses import dataclass
from .owners import EntityDefinition
from .blocks import ConditionalBlock


@dataclass(frozen=True)
class DialogueState:
    name: str
    id: int | None = None


class Dialogue(EntityDefinition, ConditionalBlock):
    localization = None
    speaker = 0xfff
    input_state = 0
    output_state = 0
    text = ''
    voice = ''


@dataclass(frozen=True)
class Speaker:
    troop: object = 0xfff
    flags: int = 0
    other_troop: object = None
