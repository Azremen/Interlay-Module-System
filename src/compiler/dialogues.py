"""conversation.txt: source compilation, field validation, and TXT encoding."""
from src.ir0 import ModuleDocument, Operation, encode_text_value as text
from src.compiler.owners import ordered_owners
from src.compiler.validation import integer, token, inline_text, operations
from src.compiler.references import resolve_reference
from src.compiler.trigger_blocks import TriggerEncoder
from src.interlay import header_dialogs
from src.compiler.dialog_states import collect_states

def normalize_speaker(value, maps):
    if type(value) is int:
        return value
    if hasattr(value, 'troop') and hasattr(value, 'flags') and hasattr(value, 'other_troop'):
        flags = integer(value.flags, 'dialogue speaker flags')
        kind = 'party_tpl' if flags & header_dialogs.party_tpl else 'troop'
        partner = resolve_reference(value.troop, kind, maps)
        if value.other_troop is not None:
            flags &= ~header_dialogs.other
            partner |= resolve_reference(value.other_troop, 'troop', maps) << header_dialogs.other_bits
        elif flags & header_dialogs.other:
            raise ValueError('Speaker with the other flag requires other_troop')
        return partner | flags
    return resolve_reference(value, 'troop', maps)


def validate_record(record):
    token(record['name'], 'dialogues name')
    token(record['localization'], 'dialogue localization')
    for field in ('speaker', 'input_state', 'output_state'):
        integer(record[field], f'dialogue {field}')
    inline_text(record['text'], 'dialogue text', empty=True)
    token(record['voice'] or 'NO_VOICEOVER', 'dialogue voice')
    operations(record, 'conditions')
    operations(record, 'consequences')

def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    metadata = dict(previous.metadata) if previous else {}
    records = []
    states = collect_states(modules, metadata.get('states', []))
    state_by_name = {r['name']: r for r in states}
    raw_states = []
    def state(value):
        if type(value) is int:
            raw_states.append(value)
            return value
        if not isinstance(value, str) or value not in state_by_name:
            raise ValueError(f'Unknown dialogue state: {value!r}; declare DialogueState metadata')
        return value
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'dialogues'):
        name, index = base['name'], base['id']
        cls = definitions[name]
        owner = 'dialogues/' + name
        record = {'name': name, 'id': index}
        record.update(localization=cls.localization if cls.localization is not None else name,
                      speaker=normalize_speaker(cls.speaker, maps), input_state=state(cls.input_state),
                      output_state=state(cls.output_state), text=cls.text, voice=cls.voice)
        instance = cls()
        for role, method in [('conditions', instance.conditions), ('consequences', instance.run)]:
            record[role] = [op.to_dict() for op in recorder.record(method, owner + '/' + role, texts)]
        records.append(record)
    next_id = max([r['id'] for r in states if r['id'] is not None] + raw_states + [-1]) + 1
    for entry in sorted((r for r in states if r['id'] is None), key=lambda r: r['name']):
        entry['id'] = next_id
        next_id += 1
    for record in records:
        for field in ('input_state', 'output_state'):
            if isinstance(record[field], str):
                record[field] = state_by_name[record[field]]['id']
        validate_record(record)
    metadata['states'] = sorted(states, key=lambda r: r['id'])
    return ModuleDocument('dialogues', 'conversation.txt', 2, 'dialogsfile version 2', records, metadata)

class DialoguesCompiler:
    def __init__(self, operations, maps=None):
        self.operations = operations
        self.maps = operations.reference_maps() if maps is None else maps
        self.triggers = TriggerEncoder(operations)

    def block(self, operations):
        return self.operations.compile_operations([Operation.from_dict(op) for op in operations])

    def compile(self, document):
        if document.kind != 'dialogues' or document.version != 2:
            raise ValueError('Unsupported dialogues IR')
        records = ordered_owners(document.records, 'dialogues')
        lines = ['dialogsfile version 2'] + [str(len(records))]
        for r in records:
            validate_record(r)
            lines.append(' '.join(['dlga_' + r['localization'], str(r['speaker']), str(r['input_state']),
                                   self.block(r['conditions']), text(r['text']) if r['text'] else 'NO_TEXT',
                                   str(r['output_state']), self.block(r['consequences']), r['voice'] or 'NO_VOICEOVER']))
        return '\n'.join(lines) + '\n'

def metadata_references(document):
    return iter(())

def operation_blocks(document):
    for r in document.records:
        for role in ('conditions', 'consequences'):
            yield 'dialogues/' + r['name'] + '/' + role, [Operation.from_dict(op) for op in r[role]]
