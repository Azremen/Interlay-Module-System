"""Generate strings declarations in the shared texts source package."""
from src.transpiler.text_declarations import render_declarations


def render(document):
    return render_declarations(document, 'string', 'strings', 'String', 'string_')
