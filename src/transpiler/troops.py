"""Alphabetically grouped troop classes, retaining explicit numeric slots."""

import json
from pathlib import Path

from src.compiler.troops import ATTRIBUTE_FIELDS, PROFICIENCY_FIELDS, ordered_troops, validate_record
from src.interlay import troops as header
from src.ir0 import ModuleDocument, Param
from src.transpiler.files import group_alphabetically, publish_sources
from src.transpiler.owners import python_name


def format_troop_flags(flags):
    if flags <= 0:
        return str(flags), set()
    parts, imports = [], set()
    remaining = flags
    kind = flags & 0xf
    if kind:
        name = {1: 'tf_female', 2: 'tf_undead'}.get(kind)
        parts.append(name if name else str(kind))
        if name:
            imports.add(name)
        remaining &= ~0xf
    for name, value in vars(header).items():
        if name.startswith('tf_') and value >= 0x10 and remaining & value:
            parts.append(name)
            imports.add(name)
            remaining &= ~value
    if remaining:
        parts.append(hex(remaining))
    return ' | '.join(parts), imports


class TroopsTranspiler:
    def __init__(self, output_dir):
        self.output_dir = Path(output_dir)

    def transpile_document(self, path):
        document = ModuleDocument.from_dict(json.loads(Path(path).read_text(encoding='utf-8')))
        if document.kind != 'troops' or document.version != 2:
            raise ValueError('Expected troopsfile version 2 IR')
        records = ordered_troops(document.records)
        skills_path = Path(path).parent / 'skills.json'
        skill_names = {}
        if skills_path.exists():
            from src.compiler.owners import ordered_owners
            skills = ModuleDocument.from_dict(json.loads(skills_path.read_text(encoding='utf-8')))
            if skills.kind != 'skills' or skills.version != 1:
                raise ValueError('Expected skills IR')
            skill_names = {r['id']: r['name'] for r in ordered_owners(skills.records, 'skill')}
        for record in records:
            validate_record(record)
        directory = self.output_dir / 'troops'
        directory.mkdir(parents=True, exist_ok=True)
        generated = {'__init__.py': ''}
        used = {name for name in vars(header) if not name.startswith('_')} | {'item', 'faction', 'skill', 'troop'}
        classes = []
        for record in records:
            symbol = python_name(record['name'], 'troop_')
            while symbol in used:
                symbol += '_troop'
            used.add(symbol)
            flags, imports = format_troop_flags(record['flags'])
            lines = [f'class {symbol}(Troop):', f'    id = {record["id"]}']
            if symbol != record['name']:
                lines.append(f'    name = {record["name"]!r}')
            for field in ('display_name', 'plural_name', 'image'):
                lines.append(f'    {field} = {record[field]!r}')
            lines.append(f'    flags = {flags}')
            lines.extend(f'    {field} = {record[field]}' for field in ('scene_entry', 'reserved'))
            lines.append(f'    faction = faction[{Param.from_dict(record["faction"]).index!r}]')
            targets = []
            for target in record['upgrade_troops']:
                value = Param.from_dict(target).index
                targets.append(f'troop[{value!r}]' if value != 0 else '0')
            lines.append('    upgrade_troops = [' + ', '.join(targets) + ']')
            slots = list(record['inventory'])
            while slots and Param.from_dict(slots[-1]['item']).index == -1 and slots[-1]['modifier'] == 0:
                slots.pop()
            inventory = []
            for slot in slots:
                index = Param.from_dict(slot['item']).index
                value = f'item[{index!r}]' if index != -1 else '-1'
                if slot['modifier']:
                    value = f'InventorySlot({value}, modifier={slot["modifier"]})'
                inventory.append(value)
            lines.append('    inventory = [' + ', '.join(inventory) + ']')
            for field, cls, fields in [('attributes', 'Attributes', ATTRIBUTE_FIELDS),
                                       ('proficiencies', 'WeaponProficiencies', PROFICIENCY_FIELDS)]:
                values = ', '.join(f'{f}={record[field][f]}' for f in fields)
                lines.append(f'    {field} = {cls}({values})')
            levels = [(index, (record['skills'][index // 8] >> ((index % 8) * 4)) & 0xf) for index in range(48)]
            lines.append('    skills = {' + ', '.join(f'skill[{skill_names.get(i, i)!r}]: {level}' for i, level in levels if level) + '}')
            lines.extend(f'    {field} = 0x{record[field]:064x}' for field in ('face_1', 'face_2'))
            classes.append((imports, '\n'.join(lines)))
        groups = group_alphabetically([r['name'] for r in records], 'troops')
        for filename, indices in groups:
            imports = set().union(*(classes[i][0] for i in indices))
            content = ['from interlay.troops import ' + ', '.join(['Troop', 'Attributes', 'WeaponProficiencies', 'InventorySlot', *sorted(imports)]),
                       'from interlay.refs import item, faction, skill, troop', '', '']
            generated[filename] = '\n'.join(content) + '\n\n\n'.join(classes[i][1] for i in indices) + '\n'
        publish_sources(directory, generated)
        report = {'troops': len(records), 'files': len(groups)}
        print(f'Transpiled troops to {directory}: {report}')
        return report
