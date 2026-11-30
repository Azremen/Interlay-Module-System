"""item_kinds1.txt: source compilation, field validation, and TXT encoding."""
from src.ir0 import ModuleDocument, Operation, TriggerDefinition, encode_text_value as text
from src.compiler.owners import ordered_owners, compile_owner_triggers, embedded_blocks
from src.compiler.validation import integer, token, numeric_token, inline_text, operations
from src.compiler.references import reference, resolve_reference
from src.compiler.trigger_blocks import TriggerEncoder
from src.interlay import header_items
ITEM_STATS = ('weight', 'abundance', 'head_armor', 'body_armor', 'leg_armor', 'difficulty', 'hit_points', 'speed_rating', 'missile_speed', 'weapon_length', 'max_ammo', 'thrust_damage', 'swing_damage')

def normalize_item_stats(value):
    if type(value) is int:
        return {field: (header_items.get_weight(value) if field == 'weight' else getattr(header_items, 'get_' + field)(value))
                for field in ITEM_STATS}
    if isinstance(value, dict):
        if set(value) != set(ITEM_STATS):
            raise ValueError('Item stats require every named field')
        result = dict(value)
    else:
        try:
            result = {field: getattr(value, field) for field in ITEM_STATS}
        except AttributeError as exc:
            raise ValueError('Expected ItemStats, a stats dictionary, or packed header stats') from exc
    result['weight'] = numeric_token(result['weight'], 'item weight')
    for field in ITEM_STATS[1:]:
        integer(result[field], f'item {field}')
    return result


def validate_record(record):
    token(record['name'], 'items name')
    if 'identifier' in record:
        token(record['identifier'], 'item TXT identifier')
    for field in ('display_name', 'plural_name'):
        inline_text(record[field], field)
    for field in ('flags', 'capabilities', 'value', 'modifier_bits'):
        integer(record[field], field)
    if not isinstance(record['meshes'], (list, tuple)):
        raise ValueError('Item meshes must be ordered')
    for mesh in record['meshes']:
        token(mesh['resource'], 'item mesh')
        integer(mesh['modifier'], 'item mesh modifier')
    if not isinstance(record['stats'], dict):
        raise ValueError('Item IR stats must use named fields')
    normalize_item_stats(record['stats'])
    if not isinstance(record['factions'], (list, tuple)):
        raise ValueError('Item factions must be ordered')
    for value in record['factions']:
        reference(value, 'faction', True)
    if not isinstance(record["triggers"], (list, tuple)):
        raise ValueError("Triggers must be ordered")
    for trigger in record["triggers"]:
        if TriggerDefinition.from_dict(trigger).shape != "simple":
            raise ValueError("Expected SimpleTrigger attachments")

def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    metadata = dict(previous.metadata) if previous else {}
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'items'):
        name, index = base['name'], base['id']
        cls = definitions[name]
        owner = 'items/' + name
        record = {'name': name, 'id': index}
        if cls.identifier is not None:
            record['identifier'] = cls.identifier
        record.update(display_name=cls.display_name if cls.display_name is not None else name,
                      plural_name=cls.plural_name if cls.plural_name is not None else (cls.display_name if cls.display_name is not None else name),
                      flags=cls.flags, capabilities=cls.capabilities, value=cls.value, modifier_bits=cls.modifier_bits,
                      stats=normalize_item_stats(cls.stats), meshes=[], factions=[], triggers=[])
        if not isinstance(cls.meshes, (list, tuple)) or not isinstance(cls.factions, (list, tuple)):
            raise ValueError(f'{owner}: meshes/factions must be ordered')
        for mesh in cls.meshes:
            if isinstance(mesh, str):
                resource, modifier = mesh, 0
            elif isinstance(mesh, (list, tuple)) and len(mesh) == 2:
                resource, modifier = mesh
            else:
                try:
                    resource, modifier = mesh.resource, mesh.modifier
                except AttributeError as exc:
                    raise ValueError(f'{owner}: expected ItemMesh') from exc
            record['meshes'].append({'resource': resource, 'modifier': modifier})
        record['factions'] = [reference(v, 'faction', True) for v in cls.factions]
        validate_record(record)
        record['triggers'] = compile_owner_triggers(cls.triggers, 'simple', recorder, texts, owner)
        validate_record(record)
        records.append(record)
    return ModuleDocument('items', 'item_kinds1.txt', 3, 'itemsfile version 3', records, metadata)

class ItemsCompiler:
    def __init__(self, operations, maps=None):
        self.operations = operations
        self.maps = operations.reference_maps() if maps is None else maps
        self.triggers = TriggerEncoder(operations)

    def block(self, operations):
        return self.operations.compile_operations([Operation.from_dict(op) for op in operations])

    def compile(self, document):
        if document.kind != 'items' or document.version != 3:
            raise ValueError('Unsupported items IR')
        records = ordered_owners(document.records, 'items')
        lines = ['itemsfile version 3'] + [str(len(records))]
        for r in records:
            validate_record(r)
            parts = ['itm_' + r.get('identifier', r['name']), text(r['display_name']), text(r['plural_name']), str(len(r['meshes']))]
            parts.extend(str(value) for mesh in r['meshes'] for value in (mesh['resource'], mesh['modifier']))
            parts.extend(str(r[field]) for field in ('flags', 'capabilities', 'value', 'modifier_bits'))
            parts.extend(numeric_token(r['stats'][field], field) if field == 'weight' else str(r['stats'][field]) for field in ITEM_STATS)
            lines.append(' '.join(parts))
            lines.append(' '.join([str(len(r['factions'])), *(str(resolve_reference(v, 'faction', self.maps)) for v in r['factions'])]))
            lines.append(str(len(r['triggers'])))
            lines.extend(self.triggers.compile_definition(TriggerDefinition.from_dict(t)) for t in r['triggers'])
        return '\n'.join(lines) + '\n'

def metadata_references(document):
    for r in document.records:
        for value in r['factions']:
            yield value, 'faction'

def operation_blocks(document):
    return embedded_blocks(document)
