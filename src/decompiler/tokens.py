"""Token stream mechanics shared by format-specific TXT parsers."""
from pathlib import Path
from src.project.text import read_module_text

from src.ir0 import ModuleDocument

def skip_operations(tokens):
    count = int(next(tokens))
    if count < 0:
        raise ValueError('Negative operation count')
    for _ in range(count):
        int(next(tokens))
        arguments = int(next(tokens))
        if arguments < 0:
            raise ValueError('Negative operation argument count')
        for _ in range(arguments):
            int(next(tokens))
    return []

def parse_table(content, *, kind, filename, header, prefix, version, read_record, validate, parse_operations,
                metadata=None, repeated_names=False, repeat_suffix='_line', identifier_field=None):
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    if not lines:
        raise ValueError(f'Empty {filename}')
    if header:
        if lines[0] != f'{header} version {version}':
            raise ValueError(f'Expected {header} version {version}')
        lines = lines[1:]
    tokens = iter(' '.join(lines).split())
    records, names = [], set()
    def count(label):
        value = int(next(tokens))
        if value < 0:
            raise ValueError(f'Negative {label} count')
        return value
    def block():
        return [op.to_dict() for op in parse_operations(tokens)]
    try:
        for index in range(count(kind)):
            identifier = next(tokens)
            if prefix and (not identifier.startswith(prefix) or len(identifier) == len(prefix)):
                raise ValueError(f'Invalid {kind} identifier: {identifier}')
            logical = identifier[len(prefix):]
            name = logical
            if repeated_names:
                while name in names:
                    name += repeat_suffix
            elif name in names:
                raise ValueError(f'Duplicate {kind} identifier: {name}')
            names.add(name)
            record = {'id': index, 'name': name}
            if identifier_field is not None and name != logical:
                record[identifier_field] = logical
            read_record(record, logical, tokens, count, block, parse_operations)
            validate(record)
            records.append(record)
        if next(tokens, None) is not None:
            raise ValueError('Trailing data after declared records')
    except (StopIteration, ValueError) as exc:
        raise ValueError(f'Invalid or truncated {filename}: {exc}') from exc
    return ModuleDocument(kind, filename, version, f'{header} version {version}' if header else '', records, metadata or {})


class DocumentWriter:
    def decompile_file(self, input_path, output_path, script_ids=()):
        document = self.parse(read_module_text(input_path), script_ids)
        Path(output_path).write_text(document.to_json(), encoding='utf-8')
        return document
