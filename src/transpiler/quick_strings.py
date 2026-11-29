"""Generate quick_strings declarations in the shared texts source package."""
from src.transpiler.text_declarations import render_declarations


def render(document):
    return render_declarations(document, 'quick_string', 'quick_strings', 'QuickString', 'quick_string_')
