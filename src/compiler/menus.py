"""menus.txt: source compilation, field validation, and TXT encoding."""
from src.ir0 import ModuleDocument, Operation, encode_text_value as text
from src.compiler.owners import ordered_owners
from src.compiler.validation import integer, token, inline_text, operations
from src.compiler.trigger_blocks import TriggerEncoder


def validate_record(record):
    token(record['name'], 'menus name')
    integer(record['flags'], 'menu flags')
    inline_text(record['text'], 'menu text')
    token(record['mesh'], 'menu mesh')
    operations(record, 'operations')
    if not isinstance(record['options'], (list, tuple)):
        raise ValueError('Menu options must be ordered')
    for option in record['options']:
        token(option['name'], 'menu option name')
        inline_text(option['text'], 'menu option text')
        inline_text(option['door'], 'menu option door')
        operations(option, 'conditions')
        operations(option, 'consequences')

def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    metadata = dict(previous.metadata) if previous else {}
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'menus'):
        name, index = base['name'], base['id']
        cls = definitions[name]
        owner = 'menus/' + name
        record = {'name': name, 'id': index}
        from interlay.menus import MenuOption
        record.update(flags=cls.flags, text=cls.text, mesh=cls.mesh, operations=[], options=[])
        validate_record(record)
        if not isinstance(cls.options, (list, tuple)):
            raise ValueError(f'{owner}: options must be ordered')
        record['operations'] = [op.to_dict() for op in recorder.record(cls().run, owner + '/run', texts)]
        for i, definition in enumerate(cls.options):
            option = definition() if isinstance(definition, type) else definition
            if not isinstance(option, MenuOption):
                raise ValueError(f'{owner}/options[{i}]: expected MenuOption')
            option_name = option.name if option.name is not None else type(option).__name__
            block = {'name': option_name, 'text': option.text, 'door': option.door}
            for role, method in [('conditions', option.conditions), ('consequences', option.run)]:
                block[role] = [op.to_dict() for op in recorder.record(method, f'{owner}/options[{i}]/{role}', texts)]
            record['options'].append(block)
        validate_record(record)
        records.append(record)
    return ModuleDocument('menus', 'menus.txt', 1, 'menusfile version 1', records, metadata)

class MenusCompiler:
    def __init__(self, operations, maps=None):
        self.operations = operations
        self.maps = operations.reference_maps() if maps is None else maps
        self.triggers = TriggerEncoder(operations)

    def block(self, operations):
        return self.operations.compile_operations([Operation.from_dict(op) for op in operations])

    def compile(self, document):
        if document.kind != 'menus' or document.version != 1:
            raise ValueError('Unsupported menus IR')
        records = ordered_owners(document.records, 'menus')
        lines = ['menusfile version 1'] + [str(len(records))]
        for r in records:
            validate_record(r)
            lines.append(' '.join(['menu_' + r['name'], str(r['flags']), text(r['text']), r['mesh'], self.block(r['operations']), str(len(r['options']))]))
            for option in r['options']:
                lines.append(' '.join(['mno_' + option['name'], self.block(option['conditions']), text(option['text']),
                                       self.block(option['consequences']), text(option['door'])]))
        return '\n'.join(lines) + '\n'

def metadata_references(document):
    return iter(())

def operation_blocks(document):
    for r in document.records:
        owner = 'menus/' + r['name']
        yield owner + '/run', [Operation.from_dict(op) for op in r['operations']]
        for index, option in enumerate(r['options']):
            for role in ('conditions', 'consequences'):
                yield f'{owner}/options[{index}]/{role}', [Operation.from_dict(op) for op in option[role]]
