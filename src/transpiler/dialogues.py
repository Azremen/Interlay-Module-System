"""Generate dialogues source classes with their established layout."""
import importlib
from src.compiler.dialogues import validate_record
from src.ir0 import Param
from src.transpiler.operations import ENTITY_MANAGERS
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number

class DialoguesTranspiler(AlphabeticalTranspiler):
    kind = 'dialogues'
    class_name = 'Dialogue'
    version = 2
    header_module = 'header_dialogs'
    has_triggers = False
    validate_record = staticmethod(validate_record)

    def format_fields(self, r, symbol, used, attributes):
        prefix = []
        refs, header_imports, additional = set(), set(), set()
        header = importlib.import_module('src.interlay.' + self.header_module) if self.header_module else None
        state_names = {r['id']: r['name'] for r in self.document.metadata.get('states', [])}
        def ref(value):
            param = Param.from_dict(value)
            manager = ENTITY_MANAGERS[param.type]
            refs.add(manager)
            return f'{manager}[{param.index!r}]'
        def flag(value, prefixes, packed=()):
            text, names = header_number(value, header, prefixes, packed)
            header_imports.update(names)
            return text
        speaker = flag(r['speaker'], ('anyone', 'repeat_for_', 'plyr', 'party_tpl', 'auto_proceed', 'multi_line'),
                       [(0xfff, 'anyone'), (0xf000, 'repeat_for_')])
        attributes.update(localization=repr(r['localization']), speaker=speaker,
                          input_state=repr(state_names.get(r['input_state'], r['input_state'])),
                          output_state=repr(state_names.get(r['output_state'], r['output_state'])),
                          text=repr(r['text']), voice=repr(r['voice']))
        return attributes, prefix, refs, header_imports, additional

    def operation_methods(self, record):
        return [('conditions', record['conditions']), ('run', record['consequences'])]

    def extra_sources(self, document):
        from src.transpiler.dialog_states import render_states
        return render_states(document)
