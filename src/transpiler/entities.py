"""Shared alphabetical publication and embedded-handler source layout mechanics."""
import importlib,json
from pathlib import Path
from src.compiler.owners import ordered_owners
from src.ir0 import ModuleDocument, TriggerDefinition
from src.transpiler.operations import ENTITY_MANAGERS, get_opcodes
from src.transpiler.files import combine_sources, group_alphabetically, publish_sources
from src.transpiler.owners import plan_trigger_sharing, python_name
from src.transpiler.trigger_blocks import TriggerTranspiler

class AlphabeticalTranspiler(TriggerTranspiler):
    kind: str
    version: int
    class_name: str
    has_triggers = False
    header_module = None
    reserved_names = ()

    @staticmethod
    def validate_record(record) -> None:
        raise NotImplementedError

    def format_fields(self, record, symbol, used, attributes, /) -> tuple[dict, list, set, set, set]:
        raise NotImplementedError

    def validate_document(self, document):
        pass

    def operation_methods(self, record):
        return []

    def extra_sources(self, document):
        return {}

    def transpile_document(self, path):
        document = ModuleDocument.from_dict(json.loads(Path(path).read_text(encoding='utf-8')))
    
        if document.kind != self.kind or document.version != self.version:
            raise ValueError(f'Unsupported {document.kind} version')
        self.document = document
        self.validate_document(document)
        records = ordered_owners(document.records, document.kind)
        for record in records:
            self.validate_record(record)
        directory = self.output_dir / self.kind
        directory.mkdir(parents=True, exist_ok=True)
        generated = {'__init__.py': ''}
        definitions, attachments, shared = ({}, [[] for _ in records], {})
        if self.has_triggers:
            definitions, attachments, shared = plan_trigger_sharing(records)
            if shared:
                generated['common_triggers.py'] = combine_sources(
                    self.transpile_definition(TriggerDefinition.from_dict(definitions[key]), symbol)
                    for key, symbol in shared.items())
        header = importlib.import_module('src.interlay.' + self.header_module) if self.header_module else None
        reserved = {'Item', 'ItemMesh', 'ItemStats', 'MapIcon', 'Tableau', 'Menu', 'MenuOption', 'Dialogue',
                    'DialogueState', 'Speaker', 'SimpleTrigger', 'Trigger', 'g', 'l', 'reg', 'n',
                    'this_or_next', 'try_begin', 'else_try', *self.LOOP_OPS, *ENTITY_MANAGERS.values(),
                    *(info['name'] for info in get_opcodes().values() if info.get('name')), *shared.values()}
        if header:
            reserved.update(vars(header))
        reserved.update((self.class_name, *self.reserved_names))
        used = set(reserved)
        symbols = []
        for r in records:
            symbol = python_name(r['name'], 'record_')
            while symbol in used:
                symbol += '_record'
            used.add(symbol)
            symbols.append(symbol)
        content = []
        local_count = 0
        for index, r in enumerate(records):
            symbol = symbols[index]
            attributes = {'id': repr(r['id'])}
            if symbol != r['name']:
                attributes['name'] = repr(r['name'])
            attributes, prefix, refs, header_imports, additional = self.format_fields(r, symbol, used, attributes)
            if self.has_triggers:
                local = {}
                references = []
                imports = []
                for trigger_index, key in enumerate(attachments[index]):
                    if key in shared:
                        name = shared[key]
                        if name not in imports:
                            imports.append(name)
                    elif key in local:
                        name = local[key]
                    else:
                        name = f'{symbol}_trigger_{trigger_index + 1}'
                        while name in used:
                            name += '_local'
                        used.add(name)
                        local[key] = name
                        prefix.append(self.transpile_definition(TriggerDefinition.from_dict(definitions[key]), name))
                        local_count += 1
                    references.append(name)
                if imports:
                    prefix.insert(0, 'from .common_triggers import ' + ', '.join(imports))
                attributes['triggers'] = '[' + ', '.join(references) + ']'
            if header_imports:
                prefix.insert(0, f'from interlay.{self.header_module} import ' + ', '.join(sorted(header_imports)))
            if refs:
                prefix.insert(0, 'from interlay.refs import ' + ', '.join(sorted(refs)))
            blocks = self.operation_methods(r)
            prefix.append(self.transpile_class(symbol, f'interlay.{self.kind}', self.class_name,
                                               attributes, blocks, extra_imports=sorted(additional), script_package='scripts.'))
            content.append('\n\n'.join(prefix))
        groups = group_alphabetically([r['name'] for r in records], self.kind)
        for filename, indices in groups:
            generated[filename] = combine_sources(content[i] for i in indices)
        generated.update(self.extra_sources(document))
        publish_sources(directory, generated)
        report = {'records': len(records), 'files': len(groups), 'shared_classes': len(shared), 'local_classes': local_count}
        print(f'Transpiled {self.kind} to {directory}: {report}')
        return report
