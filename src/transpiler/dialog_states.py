"""Optional dialogue-state source declarations."""
from src.transpiler.files import group_alphabetically
from src.transpiler.owners import python_name

def render_states(document):
    generated = {}
    states = document.metadata.get('states', [])
    state_symbols = set()
    declarations = []
    for state in states:
        symbol = python_name('state_' + state['name'])
        while symbol in state_symbols:
            symbol += '_'
        state_symbols.add(symbol)
        declarations.append(f"{symbol} = DialogueState(name={state['name']!r}, id={state['id']})")
    for filename, indices in group_alphabetically([r['name'] for r in states], 'states'):
        generated[filename] = 'from interlay.dialogues import DialogueState\n\n' + '\n'.join((declarations[i] for i in indices)) + '\n'
    return generated
