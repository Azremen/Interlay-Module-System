"""Declarative postfx source records."""

from .owners import EntityDefinition


class PostFX(EntityDefinition):
    flags = 0
    tonemap_operator = 0
    params1 = (0.0, 0.0, 0.0, 0.0)
    params2 = (0.0, 0.0, 0.0, 0.0)
    params3 = (0.0, 0.0, 0.0, 0.0)
