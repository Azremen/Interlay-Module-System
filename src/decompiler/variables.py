"""Optional variables.txt sidecar import."""
from pathlib import Path
from src.ir0.variables import GlobalVariablesTable


def read_names(path):
    path = Path(path)
    table = GlobalVariablesTable()
    if path.exists():
        seen = set()
        for index, line in enumerate(path.read_text(encoding='utf-8').splitlines()):
            name = line.strip()
            if name in seen:
                raise ValueError(f'Duplicate name in variables.txt: {name}')
            seen.add(name)
            table.declare(id=index, name=name)
        table.metadata['names_source'] = str(path.resolve())
    return table.to_document()
