"""Generate mission owners with local and exact-shared trigger classes."""

import json
from pathlib import Path

from src.compiler.mission_templates import ordered_missions, validate_record, SPAWN_FIELDS
from src.ir0 import ModuleDocument, TriggerDefinition, Param
from src.transpiler.owners import plan_trigger_sharing, python_name
from src.transpiler.trigger_blocks import TriggerTranspiler


class MissionTemplatesTranspiler(TriggerTranspiler):
    def transpile_document(self, path):
        document = ModuleDocument.from_dict(json.loads(Path(path).read_text(encoding='utf-8')))
        if document.kind != 'mission_templates':
            raise ValueError('Expected mission_templates IR')
        records = ordered_missions(document.records)
        for record in records:
            validate_record(record)
        definitions, attachments, shared = plan_trigger_sharing(records)
        directory = self.output_dir / 'mission_templates'
        directory.mkdir(parents=True, exist_ok=True)
        (directory / '__init__.py').write_text('', encoding='utf-8')
        common = [self.transpile_definition(TriggerDefinition.from_dict(definitions[key]), symbol)
                  for key, symbol in shared.items()]
        (directory / 'common_triggers.py').write_text('\n\n'.join(common), encoding='utf-8')
        used_symbols = set()
        used_files = {'__init__', 'common_triggers'}
        local_count = 0
        for owner_index, record in enumerate(records):
            base = python_name(record['name'], 'mission_')
            symbol = base
            while symbol in used_symbols or symbol in {'MissionTemplate', 'SpawnRecord', 'item', *shared.values()}:
                symbol += '_mission'
            used_symbols.add(symbol)
            filename = symbol
            while filename in used_files:
                filename += '_mission'
            used_files.add(filename)
            local = {}
            reserved = {symbol, 'MissionTemplate', 'SpawnRecord', 'item', *shared.values()}
            for index, key in enumerate(attachments[owner_index]):
                if key not in shared and key not in local:
                    name = f'{symbol}_trigger_{index + 1}'
                    while name in reserved:
                        name += '_local'
                    local[key] = name
                    reserved.add(name)
            local_count += len(local)
            content = ['from interlay.mission_templates import MissionTemplate, SpawnRecord']
            if any(spawn['items'] for spawn in record['spawn_records']):
                content.append('from interlay.refs import item')
            imports = list(dict.fromkeys(shared[key] for key in attachments[owner_index] if key in shared))
            if imports:
                content.append('from .common_triggers import (\n' + ''.join(f'    {name},\n' for name in imports) + ')')
            for key, name in local.items():
                content.extend(['', self.transpile_definition(TriggerDefinition.from_dict(definitions[key]), name)])
            content.extend(['', '', f'class {symbol}(MissionTemplate):', f'    id = {record["id"]}'])
            if symbol != record['name']:
                content.append(f'    name = {record["name"]!r}')
            if 'header_name' in record:
                content.append(f'    header_name = {record["header_name"]!r}')
            content.extend([
                f'    flags = {record["flags"]}', f'    mission_type = {record["mission_type"]}',
                f'    description = {record["description"]!r}', '    spawn_records = [',
            ])
            for spawn in record['spawn_records']:
                args = ', '.join(f'{field}={spawn[field]}' for field in SPAWN_FIELDS)
                items = ', '.join(f'item[{Param.from_dict(value).index!r}]' for value in spawn['items'])
                content.append(f'        SpawnRecord({args}, items=[{items}]),')
            content.extend(['    ]', '    triggers = ['])
            for key in attachments[owner_index]:
                content.append(f'        {shared[key] if key in shared else local[key]},')
            content.extend(['    ]', ''])
            (directory / f'{filename}.py').write_text('\n'.join(content), encoding='utf-8')
        report = {'missions': len(records), 'attachments': sum(map(len, attachments)),
                  'shared_classes': len(shared), 'local_classes': local_count}
        print(f'Transpiled mission templates to {directory}: {report}')
        return report
