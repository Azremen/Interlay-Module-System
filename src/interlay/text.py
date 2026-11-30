"""Declarative text objects; registration occurs during compilation."""


class TextDefinition:
    kind = 'string'

    def __init__(self, value: str, *, id: int | None = None,
                 localization: str | None = None):
        self.id = id
        self.localization = localization
        self.value = value

    def register(self, document):
        return document.register_text(self.kind, self.value, self.localization, self.id)

    def to_ir0(self):
        from .context import get_current_context
        context = get_current_context()
        if context is None or context.texts is None:
            raise RuntimeError('Text references require an active compilation context')
        entry = self.register(context.texts)
        if sum(value.key == entry.key for value in context.texts.entries) > 1:
            return {'type': 'qstr' if entry.kind == 'quick_string' else 'string', 'index': entry.id}
        return {'type': 'string', 'id': entry.key}


class String(TextDefinition):
    """A declaration exported to strings.txt with the str_ prefix."""


class QuickString(TextDefinition):
    """An optional declaration exported to quick_strings.txt with qstr_."""

    kind = 'quick_string'
