"""Standalone trigger tables, using the same operation parser as scripts."""

import json
import re
from pathlib import Path

from src.decompiler.operations import OperationDecompiler
from src.ir0 import ModuleDocument, TriggerDefinition


class TriggersDecompiler(OperationDecompiler):
    def parse(self, content, kind, script_ids):
        if kind not in ('simple_triggers', 'triggers'):
            raise ValueError(f'Unknown trigger table: {kind}')
        header_name = 'simple_triggers_file' if kind == 'simple_triggers' else 'triggersfile'
        lines = [line.strip() for line in content.splitlines() if line.strip()]
        if len(lines) < 2:
            raise ValueError(f'{kind}: missing header or count')
        match = re.fullmatch(rf'{header_name} version (\d+)', lines[0])
        if not match:
            raise ValueError(f'{kind}: invalid header {lines[0]!r}')
        count = int(lines[1])
        if count < 0:
            raise ValueError(f'{kind}: negative trigger count')
        tokens = iter(' '.join(lines[2:]).split())
        records = []
        for index in range(count):
            try:
                definition = TriggerDefinition(check=float(next(tokens)),
                                               shape='simple' if kind == 'simple_triggers' else 'full',
                                               name=f'trigger_{index:04d}')
                if kind == 'triggers':
                    definition.delay = float(next(tokens))
                    definition.rearm = float(next(tokens))
                    definition.conditions = self.parse_operations(tokens, script_ids)
                    definition.consequences = self.parse_operations(tokens, script_ids)
                else:
                    definition.operations = self.parse_operations(tokens, script_ids)
                records.append(definition.to_dict())
            except (StopIteration, ValueError) as exc:
                raise ValueError(f'{kind}[{index}]: invalid or truncated trigger: {exc}') from exc
        if next(tokens, None) is not None:
            raise ValueError(f'{kind}: trailing data after declared trigger count')
        return ModuleDocument(kind=kind, source_file=f'{kind}.txt', version=int(match.group(1)),
                              header=lines[0], records=records)

    def decompile_file(self, input_path, output_path, kind, script_ids):
        document = self.parse(Path(input_path).read_text(encoding='utf-8'), kind, script_ids)
        Path(output_path).write_text(json.dumps(document.to_dict(), indent=2), encoding='utf-8')
        return document
