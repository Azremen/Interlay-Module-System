"""Export project text IR into Warband's two text tables."""

import argparse
from pathlib import Path

from src.ir0 import TextResourcesDocument, encode_text_value
from src.project.text import write_module_text


class TextResourcesCompiler:
    def compile(self, document: TextResourcesDocument):
        document.allocate_ids()
        from src.compiler.strings import export_txt as strings
        from src.compiler.quick_strings import export_txt as quick_strings
        return {'strings.txt': strings(document), 'quick_strings.txt': quick_strings(document)}

    def compile_file(self, input_path: str, output_dir: str):
        document = TextResourcesDocument.load(input_path)
        tables = self.compile(document)
        directory = Path(output_dir)
        directory.mkdir(parents=True, exist_ok=True)
        for filename, content in tables.items():
            write_module_text(directory / filename, content)
        print(f'Exported {len(document.entries)} texts to {directory}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('texts_json')
    parser.add_argument('output_dir')
    args = parser.parse_args()
    TextResourcesCompiler().compile_file(args.texts_json, args.output_dir)


if __name__ == '__main__':
    main()



def register_declarations(modules, document):
    from interlay.text import TextDefinition
    declarations = []
    seen = set()

    def collect(value):
        if id(value) in seen:
            return
        seen.add(id(value))
        if isinstance(value, TextDefinition):
            declarations.append(value)
        elif isinstance(value, (list, tuple, dict)):
            for item in (value.values() if isinstance(value, dict) else value):
                collect(item)

    for module in modules:
        for name, value in sorted(vars(module).items()):
            if not name.startswith('_'):
                collect(value)
    # Explicit names take precedence over automatically generated candidates.
    for declaration in sorted(declarations, key=lambda item: item.localization is None):
        declaration.register(document)
