"""Party-template packed icon fields and six ordered troop-stack slots."""

from src.compiler.owners import ordered_owners
from src.compiler.references import reference, resolve_reference
from src.compiler.validation import integer, token, inline_text
from src.ir0 import ModuleDocument, Param, encode_text_value


ICON_MASK = 0xff


def validate_record(record):
    token(record['name'], 'party template name')
    inline_text(record['display_name'], 'party template display name')
    for field in ('flags', 'personality'):
        integer(record[field], field)
    if record['flags'] & ICON_MASK:
        raise ValueError('Party-template flags must keep the low icon bits clear; use icon')
    for field, kind in (('icon', 'map_icon'), ('menu', 'menu'), ('faction', 'faction')):
        reference(record[field], kind, symbolic=True)
    icon = Param.from_dict(record['icon']).index
    if type(icon) is int and not 0 <= icon <= ICON_MASK:
        raise ValueError('Party-template icon index must fit its eight-bit field')
    if not isinstance(record['stacks'], (list, tuple)) or len(record['stacks']) != 6:
        raise ValueError('Party-template IR requires six ordered stack slots')
    for stack in record['stacks']:
        if stack is None:
            continue
        troop = Param.from_dict(reference(stack['troop'], 'troop', symbolic=True)).index
        if type(troop) is int and troop < 0:
            raise ValueError('Use None for an empty party-template stack')
        for field in ('min_count', 'max_count', 'flags'):
            integer(stack[field], 'stack ' + field)
        if not 0 <= stack['min_count'] <= stack['max_count']:
            raise ValueError('Troop stack counts require 0 <= min_count <= max_count')


def metadata_references(document):
    for record in document.records:
        for field, kind in (('icon', 'map_icon'), ('menu', 'menu'), ('faction', 'faction')):
            yield record[field], kind
        for stack in record['stacks']:
            if stack is not None:
                yield stack['troop'], 'troop'


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    from interlay.party_templates import TroopStack

    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'party template'):
        cls = definitions[base['name']]
        if not isinstance(cls.stacks, (list, tuple)) or len(cls.stacks) > 6:
            raise ValueError(f'{base["name"]}: at most six ordered stack slots are allowed')
        stacks = []
        for stack in cls.stacks:
            if stack is None:
                stacks.append(None)
            elif isinstance(stack, TroopStack):
                stacks.append({'troop': reference(stack.troop, 'troop', True),
                               'min_count': stack.min_count, 'max_count': stack.max_count, 'flags': stack.flags})
            else:
                raise ValueError(f'{base["name"]}: expected TroopStack or None')
        stacks.extend([None] * (6 - len(stacks)))
        record = {**base, 'display_name': cls.display_name if cls.display_name is not None else base['name'],
                  'flags': cls.flags, 'personality': cls.personality, 'stacks': stacks,
                  'icon': reference(cls.icon, 'map_icon', True), 'menu': reference(cls.menu, 'menu', True),
                  'faction': reference(cls.faction, 'faction', True)}
        validate_record(record)
        icon = resolve_reference(record['icon'], 'map_icon', maps)
        if not 0 <= icon <= ICON_MASK:
            raise ValueError('Party-template icon index must fit its eight-bit field')
        records.append(record)
    return ModuleDocument('party_templates', 'party_templates.txt', 1, 'partytemplatesfile version 1', records,
                          dict(previous.metadata) if previous else {})


def operation_blocks(document):
    return iter(())


class PartyTemplatesCompiler:
    def __init__(self, operations=None, maps=None):
        self.maps = maps if maps is not None else operations.reference_maps() if operations else {}

    def compile(self, document):
        if document.kind != 'party_templates' or document.version != 1:
            raise ValueError('Unsupported party template IR')
        records = ordered_owners(document.records, 'party template')
        lines = ['partytemplatesfile version 1', str(len(records))]
        for record in records:
            validate_record(record)
            icon = resolve_reference(record['icon'], 'map_icon', self.maps)
            if not 0 <= icon <= ICON_MASK:
                raise ValueError('Party-template icon index must fit its eight-bit field')
            row = ['pt_' + record['name'], encode_text_value(record['display_name']), str(icon | record['flags']),
                   str(resolve_reference(record['menu'], 'menu', self.maps)),
                   str(resolve_reference(record['faction'], 'faction', self.maps)), str(record['personality'])]
            for stack in record['stacks']:
                if stack is None:
                    row.append('-1')
                else:
                    row.extend([str(resolve_reference(stack['troop'], 'troop', self.maps)),
                                str(stack['min_count']), str(stack['max_count']), str(stack['flags'])])
            lines.append(' '.join(row))
        return '\n'.join(lines) + '\n'
