"""Generate explicit animation definitions and their ordered action groups."""

import json
from pathlib import Path

from src.compiler.animations import validate_document
from src.interlay import header_animations as header
from src.ir0 import ModuleDocument
from src.transpiler.files import group_alphabetically, publish_sources
from src.transpiler.numbers import header_number
from src.transpiler.owners import python_name


def action_flags(value):
    if value < 0:
        return str(value), set()
    length = (value & header.acf_anim_length_mask) >> header.acf_anim_length_bits
    remaining = value & ~header.acf_anim_length_mask
    text, imports = header_number(remaining, header, ('acf_',), [(header.acf_rot_vertical_mask, 'acf_rot_vertical_')])
    if length:
        text = (text + ' | ' if remaining else '') + f'acf_anim_length({length})'
        imports.add('acf_anim_length')
    return text, imports


class AnimationsTranspiler:
    def __init__(self, output_dir):
        self.output_dir = Path(output_dir)

    def transpile_document(self, path):
        document = ModuleDocument.from_dict(json.loads(Path(path).read_text(encoding='utf-8')))
        records = validate_document(document)
        directory = self.output_dir / 'animations'
        directory.mkdir(parents=True, exist_ok=True)
        generated = {'__init__.py': ''}
        used = {'Action', 'Animation', *vars(header)}

        def symbol(name):
            result = python_name(name, 'action_')
            while result in used:
                result += '_animation'
            used.add(result)
            return result

        action_symbols = [symbol(record['name']) for record in records]
        rendered = []
        for index, record in enumerate(records):
            imports, declarations, references = set(), [], []
            flags, names = action_flags(record['flags'])
            imports.update(names)
            master, names = header_number(record['master_flags'], header, ('amf_',),
                                          [(header.amf_priority_mask, 'amf_priority_'), (0xf000, 'amf_rider_rot_')])
            imports.update(names)
            for sequence_index, sequence in enumerate(record['animations']):
                name = symbol(f'{action_symbols[index]}_sequence_{sequence_index + 1}')
                references.append(name)
                sequence_flags, names = header_number(sequence['flags'], header, ('arf_',), [(0xff, 'arf_blend_in_')])
                imports.update(names)
                declarations.append('\n'.join([
                    f'class {name}(Animation):',
                    f'    duration = {sequence["duration"]!r}', f'    resource = {sequence["resource"]!r}',
                    f'    start_frame = {sequence["start_frame"]}', f'    end_frame = {sequence["end_frame"]}',
                    f'    flags = {sequence_flags}', f'    sound_timing = {sequence["sound_timing"]}',
                    f'    displacement = {tuple(sequence["displacement"])!r}',
                    f'    ragdoll_delay = {sequence["ragdoll_delay"]!r}',
                ]))
            lines = [f'class {action_symbols[index]}(Action):', f'    id = {record["id"]}']
            if action_symbols[index] != record['name']:
                lines.append(f'    name = {record["name"]!r}')
            lines.extend([f'    flags = {flags}', f'    master_flags = {master}',
                          '    animations = [' + ', '.join(references) + ']'])
            declarations.append('\n'.join(lines))
            rendered.append((imports, '\n\n\n'.join(declarations)))
        groups = group_alphabetically([record['name'] for record in records], 'animations')
        for filename, indices in groups:
            imports = set().union(*(rendered[index][0] for index in indices))
            lines = ['from interlay.animations import Action, Animation']
            if imports:
                lines.append('from interlay.header_animations import ' + ', '.join(sorted(imports)))
            generated[filename] = '\n'.join(lines) + '\n\n\n' + '\n\n\n'.join(rendered[index][1] for index in indices) + '\n'
        publish_sources(directory, generated)
        report = {'actions': len(records), 'sequences': sum(len(record['animations']) for record in records),
                  'files': len(groups)}
        print(f'Transpiled animations to {directory}: {report}')
        return report
