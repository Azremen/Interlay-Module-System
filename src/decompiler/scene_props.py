"""Parse original scene-prop records with ordered simple event handlers."""

import json
from pathlib import Path
import re

from src.project.text import read_module_text

from src.compiler.scene_props import validate_record
from src.decompiler.operations import OperationDecompiler
from src.ir0 import ModuleDocument, TriggerDefinition


class ScenePropsDecompiler(OperationDecompiler):
    def parse(self, content, script_ids):
        lines = [line.strip() for line in content.splitlines() if line.strip()]
        match = re.fullmatch(r'scene_propsfile version (\d+)', lines[0]) if lines else None
        if not match:
            raise ValueError('Invalid scene_props.txt header')
        tokens = iter(' '.join(lines[1:]).split())
        records = []
        names = set()
        try:
            count = int(next(tokens))
            if count < 0:
                raise ValueError('Negative scene-prop count')
            for index in range(count):
                identifier = next(tokens)
                if not identifier.startswith('spr_') or len(identifier) == 4:
                    raise ValueError(f'Invalid scene-prop identifier: {identifier}')
                name = identifier[4:]
                if name in names:
                    raise ValueError(f'Duplicate scene-prop name: {name}')
                names.add(name)
                flags, hit_points = [int(next(tokens)) for _ in range(2)]
                mesh, physics = next(tokens), next(tokens)
                trigger_count = int(next(tokens))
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
                record = {'id': index, 'name': name, 'flags': flags, 'hit_points': hit_points,
                          'mesh': mesh, 'physics': physics, 'triggers': triggers}
                validate_record(record)
                records.append(record)
            if next(tokens, None) is not None:
                raise ValueError('Trailing data after scene-prop records')
        except (StopIteration, ValueError) as exc:
            raise ValueError(f'Invalid or truncated scene_props.txt: {exc}') from exc
        return ModuleDocument(kind='scene_props', source_file='scene_props.txt',
                              version=int(match.group(1)), header=lines[0], records=records)

    def decompile_file(self, input_path, output_path, script_ids):
        document = self.parse(read_module_text(input_path), script_ids)
        Path(output_path).write_text(json.dumps(document.to_dict(), indent=2), encoding='utf-8')
        return document


def scan_ids(content):
    import re
    pattern = re.compile('^spr_(\\S+)\\s+-?\\d+\\s+-?\\d+\\s+\\S+\\s+\\S+\\s+\\d+$')
    return [match.group(1) for line in content.splitlines() if (match := pattern.fullmatch(line.strip()))]
