"""Generate text declarations and a map for script-source references."""

from pathlib import Path
import re

from src.ir0 import TextResourcesDocument
from src.transpiler.files import group_alphabetically, publish_sources


class TextTranspiler:
    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)

    def transpile_file(self, input_path: str):
        document = TextResourcesDocument.load(input_path)
        document.allocate_ids()
        directory = self.output_dir / 'texts'
        directory.mkdir(parents=True, exist_ok=True)
        generated = {}
        if not (directory / '__init__.py').exists():
            generated['__init__.py'] = ''
        else:
            generated['__init__.py'] = (directory / '__init__.py').read_text(encoding='utf-8')
        references = {}
        from src.transpiler.strings import render as strings
        from src.transpiler.quick_strings import render as quick_strings
        for render in (strings, quick_strings):
            files, refs = render(document)
            generated.update(files)
            references.update(refs)
        publish_sources(directory, generated)
        print(f'Transpiled {len(document.entries)} texts to {directory}')
        return references
