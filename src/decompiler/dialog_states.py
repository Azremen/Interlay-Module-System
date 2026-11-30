"""Optional dialogue state names; numeric IDs are physical line positions."""
from src.project.text import read_module_text

from src.compiler.dialog_states import state_name


def read_metadata(lookup):
    if not lookup.path('dialog_states.txt').exists():
        return {'states': []}
    source = lookup.path('dialog_states.txt').resolve()
    names = [state_name(line) for line in read_module_text(source).splitlines()]
    if len(names) != len(set(names)):
        raise ValueError('Duplicate dialogue-state name')
    return {'states': [{'id': i, 'name': name} for i, name in enumerate(names)], 'states_source': str(source)}
