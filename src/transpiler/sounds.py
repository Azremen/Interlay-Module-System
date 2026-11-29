"""Generate separate, explicit sound-file declarations and sound event classes."""

import json
from pathlib import Path

from src.compiler.sounds import file_index, validate_document
from src.interlay import header_sounds
from src.ir0 import ModuleDocument
from src.transpiler.files import group_alphabetically, publish_sources
from src.transpiler.numbers import header_number
from src.transpiler.owners import python_name


def sound_flags(value):
    return header_number(value, header_sounds, ('sf_',),
                         [(0xf0, 'sf_priority_'), (0xf00, 'sf_vol_')])


class SoundsTranspiler:
    def __init__(self, output_dir):
        self.output_dir = Path(output_dir)

    def transpile_document(self, path):
        document = ModuleDocument.from_dict(json.loads(Path(path).read_text(encoding='utf-8')))
        files, records = validate_document(document)
        directory = self.output_dir / 'sounds'
        directory.mkdir(parents=True, exist_ok=True)
        generated = {'__init__.py': ''}
        used = {'Sound', 'SoundFile', 'SoundSample', *vars(header_sounds)}

        def symbol(name, prefix):
            result = python_name(name, prefix)
            while result in used:
                result += '_sound'
            used.add(result)
            return result

        event_symbols = [symbol(r['name'], 'sound_') for r in records]
        file_symbols = [symbol('file_' + r['name'], 'sound_file_') for r in files]
        file_refs = {}
        file_groups = group_alphabetically([r['name'] for r in files], 'files')
        for filename, indices in file_groups:
            imports, declarations = set(), []
            for index in indices:
                record = files[index]
                flags, names = sound_flags(record['flags'])
                imports.update(names)
                declarations.append('\n'.join([
                    f'class {file_symbols[index]}(SoundFile):',
                    f'    id = {record["id"]}', f'    name = {record["name"]!r}',
                    f'    filename = {record["filename"]!r}', f'    flags = {flags}',
                ]))
                file_refs[index] = (Path(filename).stem, file_symbols[index])
            header = ['from interlay.sounds import SoundFile']
            if imports:
                header.append('from interlay.header_sounds import ' + ', '.join(sorted(imports)))
            generated[filename] = '\n'.join(header) + '\n\n\n' + '\n\n\n'.join(declarations) + '\n'

        event_groups = group_alphabetically([r['name'] for r in records], 'sounds')
        for filename, indices in event_groups:
            imports, declarations, refs = set(), [], set()
            needs_sample = False
            for index in indices:
                record = records[index]
                flags, names = sound_flags(record['flags'])
                imports.update(names)
                lines = [f'class {event_symbols[index]}(Sound):', f'    id = {record["id"]}']
                if event_symbols[index] != record['name']:
                    lines.append(f'    name = {record["name"]!r}')
                lines.append(f'    flags = {flags}')
                samples = []
                for sample in record['files']:
                    module, name = file_refs[file_index(sample['file'], files)]
                    refs.add((module, name))
                    if sample['flags']:
                        samples.append(f'SoundSample({name}, flags={sample["flags"]!r})')
                        needs_sample = True
                    else:
                        samples.append(name)
                lines.append('    files = [' + ', '.join(samples) + ']')
                declarations.append('\n'.join(lines))
            header = ['from interlay.sounds import Sound' + (', SoundSample' if needs_sample else '')]
            if imports:
                header.append('from interlay.header_sounds import ' + ', '.join(sorted(imports)))
            modules = sorted({module for module, _ in refs})
            for module in modules:
                names = sorted(name for current, name in refs if current == module)
                header.append(f'from .{module} import ' + ', '.join(names))
            generated[filename] = '\n'.join(header) + '\n\n\n' + '\n\n\n'.join(declarations) + '\n'
        publish_sources(directory, generated)
        report = {'sounds': len(records), 'sound_files': len(files),
                  'event_source_files': len(event_groups), 'file_source_files': len(file_groups)}
        print(f'Transpiled sounds to {directory}: {report}')
        return report
