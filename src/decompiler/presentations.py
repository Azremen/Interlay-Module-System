"""Parse presentation metadata and ordered simple-shape event handlers."""

import json
from pathlib import Path
import re

from src.project.text import read_module_text

from src.compiler.presentations import validate_record
from src.decompiler.operations import OperationDecompiler
from src.ir0 import ModuleDocument, TriggerDefinition


class PresentationsDecompiler(OperationDecompiler):
    def parse(self, content, script_ids):
        lines = [line.strip() for line in content.splitlines() if line.strip()]
        match = re.fullmatch(r'presentationsfile version (\d+)', lines[0]) if lines else None
        if not match:
            raise ValueError('Invalid presentations.txt header')
        tokens = iter(' '.join(lines[1:]).split())
        records = []
        names = set()
        try:
            count = int(next(tokens))
            if count < 0:
                raise ValueError('Negative presentation count')
            for index in range(count):
                identifier = next(tokens)
                if not identifier.startswith('prsnt_') or len(identifier) == 6:
                    raise ValueError(f'Invalid presentation identifier: {identifier}')
                name = identifier[6:]
                if name in names:
                    raise ValueError(f'Duplicate presentation name: {name}')
                names.add(name)
                flags, background_mesh, trigger_count = [int(next(tokens)) for _ in range(3)]
                if trigger_count < 0:
                    raise ValueError(f'{name}: negative trigger count')
                triggers = []
                for trigger_index in range(trigger_count):
                    trigger = TriggerDefinition(
                        check=float(next(tokens)), shape='simple',
                        name=f'{name}_trigger_{trigger_index + 1}',
                        operations=self.parse_operations(tokens, script_ids),
                    )
                    triggers.append(trigger.to_dict())
                record = {'id': index, 'name': name, 'flags': flags,
                          'background_mesh': {'type': 'mesh', 'index': background_mesh},
                          'triggers': triggers}
                validate_record(record)
                mesh_names = self._additional_ids.get('mesh', [])
                if 0 <= background_mesh < len(mesh_names):
                    record['background_mesh'] = {'type': 'mesh', 'id': mesh_names[background_mesh]}
                records.append(record)
            if next(tokens, None) is not None:
                raise ValueError('Trailing data after presentation records')
        except (StopIteration, ValueError) as exc:
            raise ValueError(f'Invalid or truncated presentations.txt: {exc}') from exc
        return ModuleDocument(kind='presentations', source_file='presentations.txt',
                              version=int(match.group(1)), header=lines[0], records=records)

    def decompile_file(self, input_path, output_path, script_ids):
        document = self.parse(read_module_text(input_path), script_ids)
        Path(output_path).write_text(json.dumps(document.to_dict(), indent=2), encoding='utf-8')
        return document


def scan_ids(content):
    import re
    pattern = re.compile('^prsnt_(\\S+)\\s+-?\\d+\\s+-?\\d+\\s+\\d+$')
    return [match.group(1) for line in content.splitlines() if (match := pattern.fullmatch(line.strip()))]
