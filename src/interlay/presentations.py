"""Presentation metadata; event handlers use ordinary SimpleTrigger classes."""

from .owners import TriggerOwner


class Presentation(TriggerOwner):
    flags = 0
    background_mesh = None
    _reference_type = 'presentation'


prsntf_read_only = 0x00000001
prsntf_manual_end_only = 0x00000002
