"""Shared declaration naming and alphabetical text-source layout."""
from pathlib import Path
from collections import Counter
import re
from src.transpiler.files import group_alphabetically


def render_declarations(document, kind, filename, class_name, prefix):
    generated, references = {}, {}
    used = set()
    entries = [entry for entry in document.entries if entry.kind == kind]
    counts = Counter(entry.key for entry in entries)
    declarations = []
    symbols = []
    for entry in entries:
        stem = re.sub(r'[^a-zA-Z0-9_]', '_', entry.localization)
        stem = re.sub(r'_+', '_', stem).strip('_') or 'text'
        symbol = prefix + stem
        number = 2
        while symbol in used:
            symbol = f'{prefix}{stem}_{number}'
            number += 1
        used.add(symbol)
        symbols.append(symbol)
        declarations.append('\n'.join([
            '', f'{symbol} = {class_name}(',
            f'    id={entry.id!r},',
            f'    localization={entry.localization!r},',
            f'    value={entry.value!r},', ')',
        ]))
    for group_file, indices in group_alphabetically([e.localization or 'text' for e in entries], filename):
        module = Path(group_file).stem
        generated[group_file] = f'from interlay.text import {class_name}\n' + '\n'.join(declarations[i] for i in indices) + '\n'
        for i in indices:
            if counts[entries[i].key] == 1:
                references[entries[i].key] = (f'texts.{module}', symbols[i])
    return generated, references
