"""Track names are absent from TXT; preserve row IDs and both masks exactly."""

from src.compiler.music import validate_record
from src.decompiler.tokens import DocumentWriter
from src.ir0 import ModuleDocument


def parse_document(content):
    tokens = iter(content.split())
    records, names = [], set()
    try:
        count = int(next(tokens))
        if count < 0:
            raise ValueError('Negative track count')
        for index in range(count):
            filename, flags, continuation = next(tokens), int(next(tokens)), int(next(tokens))
            name = filename.rsplit('.', 1)[0] or f'track_{index}'
            while name in names:
                name += '_track'
            names.add(name)
            record = {'id': index, 'name': name, 'filename': filename,
                      'flags': flags, 'continuation_mask': continuation}
            validate_record(record)
            records.append(record)
        if next(tokens, None) is not None:
            raise ValueError('Trailing data after tracks')
    except (StopIteration, ValueError) as exc:
        raise ValueError(f'Invalid or truncated music.txt: {exc}') from exc
    return ModuleDocument('music', 'music.txt', 1, '', records)


def scan_ids(content):
    return [record['name'] for record in parse_document(content).records]


class MusicDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        return parse_document(content)
