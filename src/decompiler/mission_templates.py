"""Parse mission metadata and its ordered, full-shape trigger records."""

import json
from pathlib import Path
import re

from src.project.text import read_module_text

from src.compiler.mission_templates import SPAWN_FIELDS, validate_record
from src.decompiler.operations import OperationDecompiler
from src.ir0 import ModuleDocument, TriggerDefinition, decode_text_value


MISSION_HEADER = re.compile(r'^mst_(\S+)\s+(\S+)\s+(-?\d+)\s+(-?\d+)\s*$')


class MissionTemplatesDecompiler(OperationDecompiler):
    def parse(self, content, script_ids):
        lines = content.splitlines()
        first = next((i for i, line in enumerate(lines) if line.strip()), None)
        match = re.fullmatch(r'missionsfile version (\d+)', lines[first].strip()) if first is not None else None
        if not match:
            raise ValueError('Invalid mission_templates.txt header')
        count_line = next((i for i in range(first + 1, len(lines)) if lines[i].strip()), None)
        if count_line is None:
            raise ValueError('Missing mission-template count')
        count = int(lines[count_line].strip())
        if count < 0:
            raise ValueError('Negative mission-template count')
        starts = [i for i in range(count_line + 1, len(lines)) if MISSION_HEADER.fullmatch(lines[i].strip())]
        if len(starts) != count:
            raise ValueError(f'Mission count mismatch: declared {count}, found {len(starts)}')
        if any(line.strip() for line in lines[count_line + 1:starts[0] if starts else len(lines)]):
            raise ValueError('Unexpected data before mission records')
        records = []
        names = set()
        for index, start in enumerate(starts):
            header = MISSION_HEADER.fullmatch(lines[start].strip())
            name, header_name = header.group(1, 2)
            if name in names:
                raise ValueError(f'Duplicate mission name: {name}')
            names.add(name)
            end = starts[index + 1] if index + 1 < len(starts) else len(lines)
            if start + 1 >= end:
                raise ValueError(f'{name}: missing description')
            tokens = iter(' '.join(lines[start + 2:end]).split())
            try:
                spawn_count = int(next(tokens))
                if spawn_count < 0:
                    raise ValueError('negative spawn count')
                spawns = []
                for _ in range(spawn_count):
                    spawn = {field: int(next(tokens)) for field in SPAWN_FIELDS}
                    item_count = int(next(tokens))
                    if not 0 <= item_count <= 8:
                        raise ValueError('spawn item count must be between zero and eight')
                    spawn['items'] = [{'type': 'item', 'index': int(next(tokens))} for _ in range(item_count)]
                    item_names = self._additional_ids.get('item', [])
                    for item in spawn['items']:
                        if 0 <= item['index'] < len(item_names):
                            item['id'] = item_names[item.pop('index')]
                    spawns.append(spawn)
                trigger_count = int(next(tokens))
                if trigger_count < 0:
                    raise ValueError('negative trigger count')
                triggers = []
                for trigger_index in range(trigger_count):
                    definition = TriggerDefinition(
                        check=float(next(tokens)), delay=float(next(tokens)), rearm=float(next(tokens)),
                        shape='full', name=f'{name}_trigger_{trigger_index + 1}',
                        conditions=self.parse_operations(tokens, script_ids),
                        consequences=self.parse_operations(tokens, script_ids),
                    )
                    triggers.append(definition.to_dict())
                if next(tokens, None) is not None:
                    raise ValueError('trailing data after mission record')
            except (StopIteration, ValueError) as exc:
                raise ValueError(f'Mission {name}: invalid or truncated record: {exc}') from exc
            record = {'id': index, 'name': name, 'flags': int(header.group(3)),
                      'mission_type': int(header.group(4)), 'description': decode_text_value(lines[start + 1].strip()),
                      'spawn_records': spawns, 'triggers': triggers}
            if header_name != name:
                record['header_name'] = header_name
            validate_record(record)
            records.append(record)
        return ModuleDocument(kind='mission_templates', source_file='mission_templates.txt', version=int(match.group(1)),
                              header=lines[first].strip(), records=records)

    def decompile_file(self, input_path, output_path, script_ids):
        document = self.parse(read_module_text(input_path), script_ids)
        Path(output_path).write_text(json.dumps(document.to_dict(), indent=2), encoding='utf-8')
        return document


def scan_ids(content):
    import re
    pattern = re.compile('^mst_(\\S+)\\s+\\S+\\s+-?\\d+\\s+-?\\d+$')
    return [match.group(1) for line in content.splitlines() if (match := pattern.fullmatch(line.strip()))]
