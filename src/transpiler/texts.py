"""Generate text declarations and a map for script-source references."""

from pathlib import Path
import re

from src.ir0 import TextResourcesDocument


class TextTranspiler:
    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)

    def transpile_file(self, input_path: str):
        document = TextResourcesDocument.load(input_path)
        document.allocate_ids()
        directory = self.output_dir / 'texts'
        directory.mkdir(parents=True, exist_ok=True)
        init = directory / '__init__.py'
        if not init.exists():
            init.write_text('', encoding='utf-8')
        references = {}
        for kind, filename, class_name, prefix in (
            ('string', 'strings', 'String', 'string_'),
            ('quick_string', 'quick_strings', 'QuickString', 'quick_string_'),
        ):
            lines = [f'from interlay.text import {class_name}', '']
            used = set()
            for entry in document.entries:
                if entry.kind != kind:
                    continue
                stem = re.sub(r'[^a-zA-Z0-9_]', '_', entry.localization)
                stem = re.sub(r'_+', '_', stem).strip('_') or 'text'
                symbol = prefix + stem
                number = 2
                while symbol in used:
                    symbol = f'{prefix}{stem}_{number}'
                    number += 1
                used.add(symbol)
                references[entry.key] = (f'texts.{filename}', symbol)
                lines.extend([
                    '', f'{symbol} = {class_name}(',
                    f'    id={entry.id!r},',
                    f'    localization={entry.localization!r},',
                    f'    value={entry.value!r},', ')',
                ])
            (directory / f'{filename}.py').write_text('\n'.join(lines) + '\n', encoding='utf-8')
        print(f'Transpiled {len(document.entries)} texts to {directory}')
        return references
