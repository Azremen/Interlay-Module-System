"""Export project text IR into Warband's two text tables."""

import argparse
from pathlib import Path

from src.ir0 import TextResourcesDocument, encode_text_value


class TextResourcesCompiler:
    def compile(self, document: TextResourcesDocument):
        document.allocate_ids()
        strings = [entry for entry in document.entries if entry.kind == 'string']
        quick = [entry for entry in document.entries if entry.kind == 'quick_string']
        if document.quick_strings_header not in (None, 'qstrsfile', 'quick_stringsfile'):
            raise ValueError('Unknown quick-string table header')
        quick_header = ([f'{document.quick_strings_header} version {document.quick_strings_version}']
                        if document.quick_strings_header else [])
        return {
            'strings.txt': '\n'.join([
                f'stringsfile version {document.strings_version}', str(len(strings)),
                *(f'str_{entry.localization} {encode_text_value(entry.value)}' for entry in strings),
            ]) + '\n',
            'quick_strings.txt': '\n'.join([
                *quick_header, str(len(quick)),
                *(f'qstr_{entry.localization} {encode_text_value(entry.value)}' for entry in quick),
            ]) + '\n',
        }

    def compile_file(self, input_path: str, output_dir: str):
        document = TextResourcesDocument.load(input_path)
        tables = self.compile(document)
        directory = Path(output_dir)
        directory.mkdir(parents=True, exist_ok=True)
        for filename, content in tables.items():
            (directory / filename).write_text(content, encoding='utf-8')
        print(f'Exported {len(document.entries)} texts to {directory}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('texts_json')
    parser.add_argument('output_dir')
    args = parser.parse_args()
    TextResourcesCompiler().compile_file(args.texts_json, args.output_dir)


if __name__ == '__main__':
    main()
