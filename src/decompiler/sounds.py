"""Lossless soundsfile version 3 parsing, including the independent file table."""

from src.compiler.sounds import validate_document
from src.decompiler.tokens import DocumentWriter
from src.ir0 import ModuleDocument


def parse_document(content):
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    if not lines or lines[0] != 'soundsfile version 3':
        raise ValueError('Expected soundsfile version 3')
    tokens = iter(' '.join(lines[1:]).split())
    files, records, used_files, used_events = [], [], set(), set()

    def count(label):
        value = int(next(tokens))
        if value < 0:
            raise ValueError(f'Negative {label} count')
        return value

    try:
        for index in range(count('sound file')):
            filename, flags = next(tokens), int(next(tokens))
            name = filename
            while name in used_files:
                name += '_file'
            used_files.add(name)
            files.append({'id': index, 'name': name, 'filename': filename, 'flags': flags})
        for index in range(count('sound event')):
            identifier, flags = next(tokens), int(next(tokens))
            if not identifier.startswith('snd_') or len(identifier) == 4:
                raise ValueError(f'Invalid sound event identifier: {identifier}')
            name = identifier[4:]
            if name in used_events:
                raise ValueError(f'Duplicate sound event name: {name}')
            used_events.add(name)
            samples = []
            for _ in range(count('sound sample')):
                file_id, sample_flags = int(next(tokens)), int(next(tokens))
                if not 0 <= file_id < len(files):
                    raise ValueError(f'Invalid sound file index: {file_id}')
                samples.append({'file': {'type': 'sound_file', 'id': files[file_id]['name']}, 'flags': sample_flags})
            records.append({'id': index, 'name': name, 'flags': flags, 'files': samples})
        if next(tokens, None) is not None:
            raise ValueError('Trailing data after sound events')
    except (StopIteration, ValueError) as exc:
        raise ValueError(f'Invalid or truncated sounds.txt: {exc}') from exc
    document = ModuleDocument('sounds', 'sounds.txt', 3, 'soundsfile version 3', records, {'files': files})
    validate_document(document)
    return document


def scan_ids(content):
    return [r['name'] for r in parse_document(content).records]


class SoundsDecompiler(DocumentWriter):
    def __init__(self, lookup=None):
        self.lookup = lookup

    def parse(self, content, script_ids=()):
        return parse_document(content)
