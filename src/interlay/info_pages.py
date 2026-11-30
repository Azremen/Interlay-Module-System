"""Declarative info_pages source records."""

from .owners import EntityDefinition


class InfoPage(EntityDefinition):
    title = None
    text = '.'
