"""Scene metadata; SceneObj geometry remains an external project asset."""

from .owners import EntityDefinition


class Scene(EntityDefinition):
    identifier = None
    display_name = None
    flags = 0
    mesh = 'none'
    body = 'none'
    min_pos = (0, 0)
    max_pos = (100, 100)
    water_level = 0
    terrain_code = '0'
    passages = ()
    chest_troops = ()
    outer_terrain = '0'
    _reference_type = 'scene'
