"""Map-icon metadata and simple event attachments."""

from .owners import TriggerOwner


class MapIcon(TriggerOwner):
    flags = 0
    mesh = '0'
    scale = 1.0
    sound = 0
    offset = (0.0, 0.0, 0.0)
    _reference_type = 'map_icon'
