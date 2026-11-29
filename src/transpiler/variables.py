"""Generate a portable source declaration table for global slots and aliases."""

import json
from pathlib import Path

from src.ir0 import ModuleDocument
from src.ir0.variables import GlobalVariablesTable


def transpile_variables(path, output_dir):
    document = ModuleDocument.from_dict(json.loads(Path(path).read_text(encoding='utf-8')))
    table = GlobalVariablesTable(document)
    table.allocate()
    lines = ['from interlay.vars import GlobalVariable', '', '', 'global_variables = [']
    for record in table.records:
        fields = [f'id={record["id"]}']
        if record['name'] is not None:
            fields.extend([f'name={record["name"]!r}', f'alias={record["alias"]!r}'])
        lines.append('    GlobalVariable(' + ', '.join(fields) + '),')
    lines.extend([']', ''])
    (Path(output_dir) / 'variables.py').write_text('\n'.join(lines), encoding='utf-8')
    return table.source_map()
