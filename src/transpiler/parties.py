"""Party declarations include distinct serialized state values when imported."""

from src.compiler.parties import validate_record, REFERENCES, INTEGERS, POSITIONS
from src.ir0 import Param
from src.transpiler.entities import AlphabeticalTranspiler
from src.transpiler.operations import ENTITY_MANAGERS
from src.transpiler.numbers import header_number
from src.interlay import header_parties as header


class PartiesTranspiler(AlphabeticalTranspiler):
    kind = 'parties'
    class_name = 'Party'
    version = 1
    header_module = 'header_parties'
    reserved_names = ('PartyStack',)
    validate_record = staticmethod(validate_record)

    def format_fields(self, record, symbol, used, attributes):
        refs, imports = set(), set()
        def ref(value):
            param = Param.from_dict(value)
            manager = ENTITY_MANAGERS[param.type]
            refs.add(manager)
            return f'{manager}[{param.index!r}]'
        attributes['display_name'] = repr(record['display_name'])
        for field in INTEGERS:
            attributes[field] = repr(record[field])
        attributes['flags'], names = header_number(record['flags'], header, ('pf_',), [(0x3000, 'pf_label_')])
        imports.update(names)
        attributes['ai_behavior'], names = header_number(record['ai_behavior'], header, ('ai_bhvr_',))
        imports.update(names)
        for field, _ in REFERENCES:
            attributes[field] = ref(record[field])
        for field in POSITIONS:
            attributes[field] = repr(tuple(record[field]))
        for field in ('position_z', 'direction_radians'):
            attributes[field] = repr(record[field])
        attributes['stacks'] = '[' + ', '.join(
            f'PartyStack({ref(s["troop"])}, count={s["count"]}, wounded={s["wounded"]}, flags={s["flags"]})'
            for s in record['stacks']) + ']'
        return attributes, [], refs, imports, {'PartyStack'} if record['stacks'] else set()
