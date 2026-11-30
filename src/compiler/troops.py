"""Generic troopsfile version 2 source compilation and TXT encoding."""

from src.compiler.owners import ordered_owners
from src.compiler.references import reference, resolve_reference
from src.ir0 import ModuleDocument, Param, allocate_slots, encode_text_value


ATTRIBUTE_FIELDS = ('strength', 'agility', 'intelligence', 'charisma', 'level')
PROFICIENCY_FIELDS = ('one_handed', 'two_handed', 'polearm', 'archery', 'crossbow', 'throwing', 'firearm')


def integer(value, field, low=None, high=None):
    if type(value) is not int or (low is not None and value < low) or (high is not None and value > high):
        raise ValueError(f'Invalid troop {field}: {value!r}')
    return value


def stats(value, fields, bits):
    if type(value) is int:
        integer(value, 'packed stats', 0, (1 << (len(fields) * bits)) - 1)
        result = {field: (value >> (i * bits)) & ((1 << bits) - 1) for i, field in enumerate(fields)}
    elif isinstance(value, dict):
        if set(value) != set(fields):
            raise ValueError('Troop stats require all named fields')
        result = dict(value)
    else:
        try:
            result = {field: getattr(value, field) for field in fields}
        except AttributeError as exc:
            raise ValueError('Invalid troop stats declaration') from exc
    for field, number in result.items():
        integer(number, field, 0, (1 << bits) - 1)
    return result


def skill_words(value, maps=None):
    if type(value) is int:
        integer(value, 'packed skills', 0, (1 << 192) - 1)
        result = [(value >> (i * 32)) & 0xffffffff for i in range(6)]
    elif isinstance(value, dict):
        result = [0] * 6
        seen = set()
        for key, level in value.items():
            index = resolve_reference(key, 'skill', maps or {})
            integer(index, 'skill index', 0, 47)
            integer(level, 'skill level', 0, 15)
            if index in seen:
                raise ValueError(f'Duplicate troop skill index: {index}')
            seen.add(index)
            result[index // 8] |= level << ((index % 8) * 4)
    elif isinstance(value, (list, tuple)) and len(value) == 6:
        result = list(value)
    else:
        raise ValueError('Troop skills require a skill-level mapping, packed integer, or six words')
    for number in result:
        integer(number, 'skill word', 0, 0xffffffff)
    return result


def ordered_troops(records):
    return ordered_owners(records, 'troop')


def validate_record(record):
    for field in ('display_name', 'plural_name', 'image'):
        if not isinstance(record[field], str) or not record[field] or any(c.isspace() for c in encode_text_value(record[field])):
            raise ValueError(f'Troop {field} must encode to a nonempty token')
    for field in ('flags', 'scene_entry', 'reserved'):
        integer(record[field], field)
    reference(record['faction'], 'faction', symbolic=True)
    for field in ('face_1', 'face_2'):
        integer(record[field], field, 0, (1 << 256) - 1)
    if not isinstance(record['attributes'], dict) or not isinstance(record['proficiencies'], dict):
        raise ValueError('Troop IR stats require named field dictionaries')
    if not isinstance(record['skills'], (list, tuple)) or len(record['skills']) != 6:
        raise ValueError('Troop IR skills require six ordered words')
    stats(record['attributes'], ATTRIBUTE_FIELDS, 8)
    stats(record['proficiencies'], PROFICIENCY_FIELDS, 10)
    skill_words(record['skills'])
    if not isinstance(record['inventory'], (list, tuple)) or len(record['inventory']) != 64:
        raise ValueError('Troop IR inventory requires 64 ordered slots')
    for slot in record['inventory']:
        value = Param.from_dict(reference(slot['item'], 'item', True)).index
        if type(value) is int:
            integer(value, 'inventory item', -1)
        integer(slot['modifier'], 'inventory modifier')
    if not isinstance(record['upgrade_troops'], (list, tuple)) or len(record['upgrade_troops']) != 2:
        raise ValueError('Troop IR requires two upgrade targets')
    for target in record['upgrade_troops']:
        reference(target, 'troop', symbolic=True)


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    version = 2
    from interlay.troops import InventorySlot
    if version != 2:
        raise ValueError('Only troopsfile version 2 is supported')
    records = []
    for index, name in enumerate(allocate_slots({name: cls.id for name, cls in definitions.items()})):
        cls = definitions[name]
        if not isinstance(cls.inventory, (list, tuple)) or len(cls.inventory) > 64:
            raise ValueError(f'{name}: troop inventory allows at most 64 ordered slots')
        inventory = []
        for value in cls.inventory:
            slot = value if isinstance(value, InventorySlot) else InventorySlot(value)
            inventory.append({'item': reference(slot.item, 'item', True), 'modifier': slot.modifier})
        inventory.extend({'item': {'type': 'item', 'index': -1}, 'modifier': 0} for _ in range(64 - len(inventory)))
        if not isinstance(cls.upgrade_troops, (list, tuple)) or len(cls.upgrade_troops) > 2:
            raise ValueError(f'{name}: troop upgrades allow at most two targets')
        upgrades = list(cls.upgrade_troops) + [0] * (2 - len(cls.upgrade_troops))
        record = {'id': index, 'name': name, 'display_name': cls.display_name if cls.display_name is not None else name,
                  'plural_name': cls.plural_name if cls.plural_name is not None else (cls.display_name if cls.display_name is not None else name),
                  'image': cls.image, 'flags': cls.flags, 'scene_entry': cls.scene_entry, 'reserved': cls.reserved,
                  'faction': reference(cls.faction, 'faction', True), 'upgrade_troops': [reference(v, 'troop', True) for v in upgrades],
                  'inventory': inventory, 'attributes': stats(cls.attributes, ATTRIBUTE_FIELDS, 8),
                  'proficiencies': stats(cls.proficiencies, PROFICIENCY_FIELDS, 10), 'skills': skill_words(cls.skills, maps),
                  'face_1': cls.face_1, 'face_2': cls.face_2}
        validate_record(record)
        records.append(record)
    names = set(definitions)
    for record in records:
        for target in record['upgrade_troops']:
            if 'id' in target and target['id'] not in names:
                raise ValueError(f'Unknown troop upgrade target: {target["id"]}')
    return ModuleDocument('troops', 'troops.txt', 2, 'troopsfile version 2', records)






class TroopsCompiler:
    def __init__(self, operations=None, maps=None):
        self.maps = maps if maps is not None else operations.reference_maps() if operations else {}
        self.item_map = self.maps.get("item", {})

    def item_index(self, value):
        index = Param.from_dict(reference(value, 'item', True)).index
        if isinstance(index, str):
            if index not in self.item_map:
                raise ValueError(f'Unknown inventory item: {index}')
            return self.item_map[index]
        return index

    def compile(self, document):
        if document.kind != 'troops' or document.version != 2:
            raise ValueError('Expected troopsfile version 2 IR')
        records = ordered_troops(document.records)
        indices = {r['name']: r['id'] for r in records}
        lines = ['troopsfile version 2', str(len(records))]
        for record in records:
            validate_record(record)
            targets = []
            for raw in record['upgrade_troops']:
                value = Param.from_dict(reference(raw, 'troop', True)).index
                if isinstance(value, str):
                    if value not in indices:
                        raise ValueError(f'Unknown troop upgrade target: {value}')
                    value = indices[value]
                targets.append(str(value))
            lines.append(' '.join([f'trp_{record["name"]}', *(encode_text_value(record[f]) for f in ('display_name', 'plural_name', 'image')),
                                   *(str(record[f]) for f in ('flags', 'scene_entry', 'reserved')),
                                   str(resolve_reference(record['faction'], 'faction', self.maps)), *targets]))
            lines.append(' '.join(str(v) for slot in record['inventory'] for v in (self.item_index(slot['item']), slot['modifier'])))
            lines.append(' '.join(str(record['attributes'][f]) for f in ATTRIBUTE_FIELDS))
            lines.append(' '.join(str(record['proficiencies'][f]) for f in PROFICIENCY_FIELDS))
            lines.append(' '.join(map(str, record['skills'])))
            lines.append(' '.join(str((record[f] >> shift) & ((1 << 64) - 1)) for f in ('face_1', 'face_2') for shift in (192, 128, 64, 0)))
        return '\n'.join(lines) + '\n'


def metadata_references(document):
    for r in document.records:
        yield r['faction'], 'faction'
        for slot in r['inventory']:
            yield slot['item'], 'item'
        for target in r['upgrade_troops']:
            yield target, 'troop'

def operation_blocks(document):
    from src.compiler.owners import embedded_blocks
    return embedded_blocks(document)
