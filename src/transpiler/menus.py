"""Generate menus source classes with their established layout."""
import importlib
from src.compiler.menus import validate_record
from src.ir0 import Param
from src.transpiler.operations import ENTITY_MANAGERS
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number

class MenusTranspiler(AlphabeticalTranspiler):
    kind = 'menus'
    class_name = 'Menu'
    version = 1
    header_module = 'header_game_menus'
    has_triggers = False
    validate_record = staticmethod(validate_record)

    def format_fields(self, r, symbol, used, attributes):
        prefix = []
        refs, header_imports, additional = set(), set(), set()
        header = importlib.import_module('src.interlay.' + self.header_module) if self.header_module else None
        def ref(value):
            param = Param.from_dict(value)
            manager = ENTITY_MANAGERS[param.type]
            refs.add(manager)
            return f'{manager}[{param.index!r}]'
        def flag(value, prefixes, packed=()):
            text, names = header_number(value, header, prefixes, packed)
            header_imports.update(names)
            return text
        attributes.update(flags=flag(r['flags'], ('mnf_',)), text=repr(r['text']), mesh=repr(r['mesh']))
        if r['flags'] >= 1 << 32:
            low = flag(r['flags'] & 0xffffffff, ('mnf_',))
            color = f'menu_text_color({hex(r["flags"] >> 32)})'
            attributes['flags'] = color if low == '0' else low + ' | ' + color
            header_imports.add('menu_text_color')
        options = []
        for option_index, option in enumerate(r['options']):
            name = f'{symbol}_option_{option_index + 1}'
            while name in used:
                name += '_option'
            used.add(name)
            options.append(name)
            blocks = [('conditions', option['conditions']), ('run', option['consequences'])]
            prefix.append(self.transpile_class(name, 'interlay.menus', 'MenuOption',
                {'name': repr(option['name']), 'text': repr(option['text']), 'door': repr(option['door'])},
                blocks, script_package='scripts.'))
        attributes['options'] = '[' + ', '.join(options) + ']'
        return attributes, prefix, refs, header_imports, additional

    def operation_methods(self, record):
        return [('run', record['operations'])]
