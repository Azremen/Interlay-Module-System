"""Party source conversion and preservation of duplicated serialized state fields."""

from src.compiler.owners import ordered_owners
from src.compiler.party_templates import ICON_MASK
from src.compiler.references import reference, resolve_reference
from src.compiler.validation import token, inline_text, integer, numeric_token, numeric_vector
from src.ir0 import ModuleDocument, Param, encode_text_value

REFERENCES = (('icon', 'map_icon'), ('menu', 'menu'), ('template', 'party_tpl'), ('faction', 'faction'),
              ('ai_target', 'party'), ('current_ai_target', 'party'))
INTEGERS = ('enabled', 'record_number', 'runtime_id', 'flags', 'personality', 'current_personality', 'ai_behavior')
POSITIONS = ('position', 'current_position', 'target_position')


def validate_record(record):
    token(record['name'], 'party name')
    inline_text(record['display_name'], 'party display name')
    for field in INTEGERS:
        integer(record[field], 'party ' + field)
    if record['flags'] & ICON_MASK:
        raise ValueError('Party flags must leave the low icon bits clear; use icon')
    for field, kind in REFERENCES:
        value = Param.from_dict(reference(record[field], kind, True)).index
        if field == 'icon' and type(value) is int and not 0 <= value <= ICON_MASK:
            raise ValueError('Party icon index must fit eight bits')
    for field in POSITIONS:
        numeric_vector(record[field], 2, field)
    for field in ('position_z', 'direction_radians'):
        numeric_token(record[field], field)
    if not isinstance(record['stacks'], (list, tuple)):
        raise ValueError('Party stacks must be ordered')
    for stack in record['stacks']:
        value = Param.from_dict(reference(stack['troop'], 'troop', True)).index
        if type(value) is int and value < 0:
            raise ValueError('Party stack troop index cannot be negative')
        for field in ('count', 'wounded', 'flags'):
            integer(stack[field], 'party stack ' + field)
        if not 0 <= stack['wounded'] <= stack['count']:
            raise ValueError('Party stacks require 0 <= wounded <= count')


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    from interlay.parties import PartyStack

    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'party'):
        cls = definitions[base['name']]
        record = {**base, 'display_name': cls.display_name if cls.display_name is not None else base['name']}
        record.update({field: getattr(cls, field) for field in INTEGERS})
        for field in ('record_number', 'runtime_id'):
            if record[field] is None:
                record[field] = base['id']
        if record['current_personality'] is None:
            record['current_personality'] = cls.personality
        for field, kind in REFERENCES:
            value = getattr(cls, field)
            if field == 'current_ai_target' and value is None:
                value = cls.ai_target
            record[field] = reference(value, kind, True)
        for field in POSITIONS:
            value = getattr(cls, field)
            record[field] = numeric_vector(cls.position if value is None else value, 2, field)
        record['position_z'] = numeric_token(cls.position_z, 'position z')
        direction = cls.direction_radians
        if direction is None:
            direction = float(numeric_token(cls.direction, 'direction degrees')) * (3.1415926 / 180.0)
        record['direction_radians'] = numeric_token(direction, 'direction radians')
        if not isinstance(cls.stacks, (list, tuple)) or any(not isinstance(v, PartyStack) for v in cls.stacks):
            raise ValueError('Party stacks require ordered PartyStack values')
        record['stacks'] = [{'troop': reference(s.troop, 'troop', True), 'count': s.count,
                             'wounded': s.wounded, 'flags': s.flags} for s in cls.stacks]
        validate_record(record)
        if not 0 <= resolve_reference(record['icon'], 'map_icon', maps) <= ICON_MASK:
            raise ValueError('Party icon index must fit eight bits')
        records.append(record)
    return ModuleDocument('parties', 'parties.txt', 1, 'partiesfile version 1', records,
                          dict(previous.metadata) if previous else {})


def metadata_references(document):
    for record in document.records:
        for field, kind in REFERENCES:
            yield record[field], kind
        for stack in record['stacks']:
            yield stack['troop'], 'troop'


def operation_blocks(document):
    return iter(())


class PartiesCompiler:
    def __init__(self, operations=None, maps=None):
        self.maps = maps if maps is not None else operations.reference_maps() if operations else {}

    def compile(self, document):
        if document.kind != 'parties' or document.version != 1:
            raise ValueError('Unsupported parties IR')
        records = ordered_owners(document.records, 'party')
        lines = ['partiesfile version 1', f'{len(records)} {len(records)}']
        for record in records:
            validate_record(record)
            icon = resolve_reference(record['icon'], 'map_icon', self.maps)
            if not 0 <= icon <= ICON_MASK:
                raise ValueError('Party icon index must fit eight bits')
            row = [str(record[field]) for field in ('enabled', 'record_number', 'runtime_id')]
            row.extend(['p_' + record['name'], encode_text_value(record['display_name']), str(icon | record['flags'])])
            row.extend(str(resolve_reference(record[field], kind, self.maps)) for field, kind in REFERENCES[1:4])
            row.extend(str(record[field]) for field in ('personality', 'current_personality', 'ai_behavior'))
            row.extend(str(resolve_reference(record[field], 'party', self.maps)) for field in ('ai_target', 'current_ai_target'))
            row.extend(numeric_token(value, field) for field in POSITIONS for value in record[field])
            row.extend([numeric_token(record['position_z'], 'position z'), str(len(record['stacks']))])
            for stack in record['stacks']:
                row.extend([str(resolve_reference(stack['troop'], 'troop', self.maps)),
                            *(str(stack[field]) for field in ('count', 'wounded', 'flags'))])
            lines.extend([' '.join(row), numeric_token(record['direction_radians'], 'direction radians')])
        return '\n'.join(lines) + '\n'
