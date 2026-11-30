"""Alphabetical party_templates source declarations with explicit numeric IDs."""
from src.compiler.party_templates import validate_record
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.numbers import header_number
from src.transpiler.operations import ENTITY_MANAGERS
from src.ir0 import Param
from src.interlay import header_parties as header


class PartyTemplatesTranspiler(AlphabeticalTranspiler):
    kind = 'party_templates'
    class_name = 'PartyTemplate'
    version = 1
    header_module = 'header_parties'
    reserved_names = ('TroopStack',)
    validate_record = staticmethod(validate_record)

    def format_fields(self, r, symbol, used, attributes):
        refs, header_imports, additional = set(), set(), set()
        attributes['display_name'] = repr(r['display_name'])
        def ref(value):
            param = Param.from_dict(value)
            manager = ENTITY_MANAGERS[param.type]
            refs.add(manager)
            return f'{manager}[{param.index!r}]'
        for field in ('icon', 'menu', 'faction'):
            attributes[field] = ref(r[field])
        attributes['flags'], names = header_number(r['flags'], header, ('pf_',), [(0x3000, 'pf_label_')])
        header_imports.update(names)
        attributes['personality'], names = header_number(r['personality'], header, ('courage_', 'aggressiveness_', 'banditness'), [(0xf, 'courage_'), (0xf0, 'aggressiveness_')])
        header_imports.update(names)
        slots = list(r['stacks'])
        while slots and slots[-1] is None:
            slots.pop()
        stacks = []
        for stack in slots:
            if stack is None:
                stacks.append('None')
            else:
                flags, names = header_number(stack['flags'], header, ('pmf_',))
                header_imports.update(names)
                stacks.append('TroopStack(' + ref(stack['troop']) + f", min_count={stack['min_count']}, max_count={stack['max_count']}, flags={flags})")
        attributes['stacks'] = '[' + ', '.join(stacks) + ']'
        if stacks:
            additional.add('TroopStack')
        return attributes, [], refs, header_imports, additional
