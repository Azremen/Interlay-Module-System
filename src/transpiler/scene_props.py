"""Generate original-style prop fields and explicit local/shared handlers."""

import json
from pathlib import Path

from src.compiler.scene_props import ordered_scene_props, validate_record
from src.interlay import scene_props as header
from src.ir0 import ModuleDocument, TriggerDefinition
from src.transpiler.operations import ENTITY_MANAGERS, get_opcodes
from src.transpiler.files import group_alphabetically, publish_sources
from src.transpiler.owners import plan_trigger_sharing, python_name
from src.transpiler.trigger_blocks import TriggerTranspiler


TYPE_FLAGS = {value: name for name, value in vars(header).items()
              if name.startswith('sokf_type_') and name != 'sokf_type_mask'}
BIT_FLAGS = {value: name for name, value in vars(header).items()
             if name.startswith('sokf_') and not name.startswith('sokf_type_')
             and not value & (header.spbf_init_use_time_mask << header.spbf_use_time_bits)}


def group_plain_props(records, target=200):
    plain = [i for i, record in enumerate(records) if not record['triggers']]
    groups = group_alphabetically([records[i]['name'] for i in plain], 'props', target)
    return [(filename, [plain[i] for i in indices]) for filename, indices in groups]


def format_flags(flags):
    """Prefer original flag names; retain all unknown bits without guessing macros."""
    if flags <= 0:
        return str(flags), set()
    remaining = flags
    parts = []
    imports = set()
    kind = remaining & header.sokf_type_mask
    if kind:
        name = TYPE_FLAGS.get(kind)
        parts.append(name if name else str(kind))
        if name:
            imports.add(name)
        remaining &= ~header.sokf_type_mask
    # Some named flags overlap the legacy hit-point field: emit those first.
    for value, name in BIT_FLAGS.items():
        if remaining & value:
            parts.append(name)
            imports.add(name)
            remaining &= ~value
    for helper, getter in [('spr_hit_points', header.get_spr_hit_points),
                           ('spr_use_time', header.get_spr_use_time)]:
        value = getter(remaining)
        if value:
            parts.append(f'{helper}({value})')
            imports.add(helper)
            remaining &= ~getattr(header, helper)(value)
    if remaining:
        parts.append(hex(remaining))
    return ' | '.join(parts), imports


class ScenePropsTranspiler(TriggerTranspiler):
    def transpile_document(self, path):
        document = ModuleDocument.from_dict(json.loads(Path(path).read_text(encoding='utf-8')))
        if document.kind != 'scene_props':
            raise ValueError('Expected scene_props IR')
        records = ordered_scene_props(document.records)
        for record in records:
            validate_record(record)
        definitions, attachments, shared = plan_trigger_sharing(records)
        directory = self.output_dir / 'scene_props'
        directory.mkdir(parents=True, exist_ok=True)
        generated = {'__init__.py': ''}
        common = [self.transpile_definition(TriggerDefinition.from_dict(definitions[key]), symbol)
                  for key, symbol in shared.items()]
        generated['common_triggers.py'] = '\n\n'.join(common)
        plain_groups = group_plain_props(records)
        grouped = {index: filename for filename, indices in plain_groups for index in indices}
        plain_classes = {}
        reserved = {'SceneProp', 'SimpleTrigger', 'l', 'g', 'reg', 'n', 'this_or_next',
                    'try_begin', 'else_try', *self.LOOP_OPS, *ENTITY_MANAGERS.values(),
                    *shared.values(), *(info['name'] for info in get_opcodes().values() if info.get('name')),
                    *(name for name in vars(header) if not name.startswith('_'))}
        used_symbols = set()
        used_files = {'__init__', 'common_triggers', 'con', 'prn', 'aux', 'nul',
                      *(Path(filename).stem for filename, _ in plain_groups),
                      *(f'{prefix}{i}' for prefix in ('com', 'lpt') for i in range(1, 10))}
        local_count = 0
        for owner_index, record in enumerate(records):
            symbol = python_name(record['name'], 'prop_')
            while symbol in used_symbols or symbol in reserved:
                symbol += '_prop'
            used_symbols.add(symbol)
            filename = symbol
            while filename.casefold() in used_files:
                filename += '_prop'
            used_files.add(filename.casefold())
            local = {}
            local_reserved = reserved | {symbol}
            for index, key in enumerate(attachments[owner_index]):
                if key not in shared and key not in local:
                    name = f'{symbol}_trigger_{index + 1}'
                    while name in local_reserved:
                        name += '_local'
                    local[key] = name
                    local_reserved.add(name)
            local_count += len(local)
            flags, imports = format_flags(record['flags'])
            content = ['from interlay.scene_props import ' + ', '.join(['SceneProp', *sorted(imports)])]
            common_imports = list(dict.fromkeys(shared[key] for key in attachments[owner_index] if key in shared))
            if common_imports:
                content.append('from .common_triggers import (\n' + ''.join(f'    {name},\n' for name in common_imports) + ')')
            for key, name in local.items():
                content.extend(['', self.transpile_definition(TriggerDefinition.from_dict(definitions[key]), name)])
            content.extend(['', '', f'class {symbol}(SceneProp):', f'    id = {record["id"]}'])
            if symbol != record['name']:
                content.append(f'    name = {record["name"]!r}')
            content.extend([f'    flags = {flags}', f'    mesh = {record["mesh"]!r}',
                            f'    physics = {record["physics"]!r}'])
            if record['hit_points'] != header.get_spr_hit_points(record['flags']):
                content.append(f'    header_hit_points = {record["hit_points"]}')
            content.append('    triggers = [')
            for key in attachments[owner_index]:
                content.append(f'        {shared[key] if key in shared else local[key]},')
            content.extend(['    ]', ''])
            if owner_index in grouped:
                plain_classes[owner_index] = (imports, '\n'.join(content[1:]).strip())
            else:
                generated[f'{filename}.py'] = '\n'.join(content)
        for filename, indices in plain_groups:
            imports = set().union(*(plain_classes[index][0] for index in indices))
            content = 'from interlay.scene_props import ' + ', '.join(['SceneProp', *sorted(imports)])
            generated[filename] = content + '\n\n\n' + '\n\n\n'.join(plain_classes[index][1] for index in indices) + '\n'
        publish_sources(directory, generated)
        report = {'scene_props': len(records), 'attachments': sum(map(len, attachments)),
                  'shared_classes': len(shared), 'local_classes': local_count,
                  'triggered_prop_files': sum(bool(r['triggers']) for r in records),
                  'plain_prop_files': len(plain_groups)}
        print(f'Transpiled scene props to {directory}: {report}')
        return report
