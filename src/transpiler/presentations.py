"""Generate presentation owners with local and exact-shared handler classes."""

import json
from pathlib import Path

from src.compiler.presentations import ordered_presentations, validate_record, mesh_index
from src.ir0 import ModuleDocument, TriggerDefinition
from src.transpiler.owners import plan_trigger_sharing, python_name
from src.transpiler.trigger_blocks import TriggerTranspiler


class PresentationsTranspiler(TriggerTranspiler):
    def transpile_document(self, path):
        document = ModuleDocument.from_dict(json.loads(Path(path).read_text(encoding='utf-8')))
        if document.kind != 'presentations':
            raise ValueError('Expected presentations IR')
        records = ordered_presentations(document.records)
        for record in records:
            validate_record(record)
        definitions, attachments, shared = plan_trigger_sharing(records)
        directory = self.output_dir / 'presentations'
        directory.mkdir(parents=True, exist_ok=True)
        (directory / '__init__.py').write_text('', encoding='utf-8')
        common = [self.transpile_definition(TriggerDefinition.from_dict(definitions[key]), symbol)
                  for key, symbol in shared.items()]
        (directory / 'common_triggers.py').write_text('\n\n'.join(common), encoding='utf-8')
        used_symbols = set()
        used_files = {'__init__', 'common_triggers'}
        local_count = 0
        for owner_index, record in enumerate(records):
            symbol = python_name(record['name'], 'presentation_')
            while symbol in used_symbols or symbol in {'Presentation', 'mesh', *shared.values()}:
                symbol += '_presentation'
            used_symbols.add(symbol)
            filename = symbol
            while filename in used_files:
                filename += '_presentation'
            used_files.add(filename)
            local = {}
            reserved = {symbol, 'Presentation', 'mesh', *shared.values()}
            for index, key in enumerate(attachments[owner_index]):
                if key not in shared and key not in local:
                    name = f'{symbol}_trigger_{index + 1}'
                    while name in reserved:
                        name += '_local'
                    local[key] = name
                    reserved.add(name)
            local_count += len(local)
            content = ['from interlay.presentations import Presentation', 'from interlay.refs import mesh']
            imports = list(dict.fromkeys(shared[key] for key in attachments[owner_index] if key in shared))
            if imports:
                content.append('from .common_triggers import (\n' + ''.join(f'    {name},\n' for name in imports) + ')')
            for key, name in local.items():
                content.extend(['', self.transpile_definition(TriggerDefinition.from_dict(definitions[key]), name)])
            content.extend(['', '', f'class {symbol}(Presentation):', f'    id = {record["id"]}'])
            if symbol != record['name']:
                content.append(f'    name = {record["name"]!r}')
            content.extend([f'    flags = {record["flags"]}',
                            f'    background_mesh = mesh[{mesh_index(record["background_mesh"])!r}]',
                            '    triggers = ['])
            for key in attachments[owner_index]:
                content.append(f'        {shared[key] if key in shared else local[key]},')
            content.extend(['    ]', ''])
            (directory / f'{filename}.py').write_text('\n'.join(content), encoding='utf-8')
        report = {'presentations': len(records), 'attachments': sum(map(len, attachments)),
                  'shared_classes': len(shared), 'local_classes': local_count}
        print(f'Transpiled presentations to {directory}: {report}')
        return report
