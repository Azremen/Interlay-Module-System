"""Read generic troopsfile version 2 records without interpreting troop roles."""

import json
from pathlib import Path
import re

from src.project.text import read_module_text

from src.compiler.troops import ATTRIBUTE_FIELDS, PROFICIENCY_FIELDS, validate_record
from src.ir0 import ModuleDocument, decode_text_value


class TroopsDecompiler:
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=None):
        lines = [line.strip() for line in content.splitlines() if line.strip()]
        if not lines or not re.fullmatch(r'troopsfile version 2', lines[0]):
            raise ValueError('Expected troopsfile version 2')
        tokens = iter(' '.join(lines[1:]).split())
        records = []
        names = set()
        try:
            count = int(next(tokens))
            if count < 0:
                raise ValueError('Negative troop count')
            for index in range(count):
                identifier = next(tokens)
                if not identifier.startswith('trp_') or len(identifier) == 4:
                    raise ValueError(f'Invalid troop identifier: {identifier}')
                name = identifier[4:]
                if name in names:
                    raise ValueError(f'Duplicate troop name: {name}')
                names.add(name)
                record = {'id': index, 'name': name}
                record.update({f: decode_text_value(next(tokens)) for f in ('display_name', 'plural_name', 'image')})
                record.update({f: int(next(tokens)) for f in ('flags', 'scene_entry', 'reserved')})
                record['faction'] = {'type': 'faction', 'index': int(next(tokens))}
                record['upgrade_troops'] = [{'type': 'troop', 'index': int(next(tokens))} for _ in range(2)]
                record['inventory'] = [{'item': {'type': 'item', 'index': int(next(tokens))}, 'modifier': int(next(tokens))} for _ in range(64)]
                record['attributes'] = {f: int(next(tokens)) for f in ATTRIBUTE_FIELDS}
                record['proficiencies'] = {f: int(next(tokens)) for f in PROFICIENCY_FIELDS}
                record['skills'] = [int(next(tokens)) for _ in range(6)]
                for field in ('face_1', 'face_2'):
                    words = [int(next(tokens)) for _ in range(4)]
                    if any(not 0 <= word < 1 << 64 for word in words):
                        raise ValueError('Invalid troop face word')
                    record[field] = sum(word << shift for word, shift in zip(words, (192, 128, 64, 0)))
                validate_record(record)
                records.append(record)
            if next(tokens, None) is not None:
                raise ValueError('Trailing data after troop records')
        except (StopIteration, ValueError) as exc:
            raise ValueError(f'Invalid or truncated troops.txt: {exc}') from exc
        tables = self.lookup.operation_entity_ids() if self.lookup else {}
        item_names = tables.get('item', [])
        faction_names = tables.get('faction', [])
        for record in records:
            faction = record['faction']['index']
            if 0 <= faction < len(faction_names):
                record['faction'] = {'type': 'faction', 'id': faction_names[faction]}
            for slot in record['inventory']:
                index = slot['item']['index']
                if 0 <= index < len(item_names):
                    slot['item'] = {'type': 'item', 'id': item_names[index]}
            for target in record['upgrade_troops']:
                index = target['index']
                # Zero is the format's no-upgrade sentinel, not a named target.
                if 0 < index < len(records):
                    target['id'] = records[index]['name']
                    del target['index']
        return ModuleDocument('troops', 'troops.txt', 2, lines[0], records)

    def decompile_file(self, input_path, output_path, script_ids=()):
        document = self.parse(read_module_text(input_path))
        Path(output_path).write_text(json.dumps(document.to_dict(), indent=2), encoding='utf-8')
        return document


def scan_ids(content):
    import re
    pattern = re.compile('^trp_(\\S+)\\s+\\S+\\s+\\S+\\s+\\S+(?:\\s+-?\\d+){6}$')
    return [match.group(1) for line in content.splitlines() if (match := pattern.fullmatch(line.strip()))]
