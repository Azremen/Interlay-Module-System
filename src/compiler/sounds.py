"""sounds.txt: two explicit ID spaces, field validation, and TXT encoding."""

from src.compiler.owners import discover_owners, ordered_owners
from src.compiler.references import reference
from src.compiler.validation import integer, token
from src.ir0 import ModuleDocument, Param


def validate_file(record):
    token(record['name'], 'sound file name')
    token(record['filename'], 'sound filename')
    integer(record['flags'], 'sound file flags')


def validate_record(record):
    token(record['name'], 'sound event name')
    integer(record['flags'], 'sound event flags')
    if not isinstance(record['files'], (list, tuple)):
        raise ValueError('Sound files must be an ordered list or tuple')
    for sample in record['files']:
        reference(sample['file'], 'sound_file', symbolic=True)
        integer(sample['flags'], 'sound sample flags')


def file_index(value, files):
    index = Param.from_dict(reference(value, 'sound_file', symbolic=True)).index
    if isinstance(index, str):
        by_name = {r['name']: r['id'] for r in files}
        if index not in by_name:
            raise ValueError(f'Unknown declared sound file: {index}')
        index = by_name[index]
    if type(index) is not int or not 0 <= index < len(files):
        raise ValueError(f'Invalid sound file index: {index}')
    return index


def validate_document(document):
    if document.kind != 'sounds' or document.version != 3:
        raise ValueError('Expected soundsfile version 3 IR')
    if not isinstance(document.metadata.get('files'), list):
        raise ValueError('Sound IR requires an explicit files table')
    files = ordered_owners(document.metadata['files'], 'sound file')
    for record in files:
        validate_file(record)
    records = ordered_owners(document.records, 'sound')
    for record in records:
        validate_record(record)
        for sample in record['files']:
            file_index(sample['file'], files)
    return files, records


def compile_source(definitions, recorder, texts, maps, previous=None, modules=()):
    from interlay.sounds import SoundFile, SoundSample

    declarations = discover_owners(modules, SoundFile)
    files = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in declarations.items()], 'sound file'):
        cls = declarations[base['name']]
        record = {**base, 'filename': cls.filename, 'flags': cls.flags}
        validate_file(record)
        files.append(record)
    by_class = {cls: name for name, cls in declarations.items()}
    records = []
    for base in ordered_owners([{'name': name, 'id': cls.id} for name, cls in definitions.items()], 'sound'):
        cls = definitions[base['name']]
        if not isinstance(cls.files, (list, tuple)):
            raise ValueError(f'{base["name"]}.files must be ordered')
        samples = []
        for value in cls.files:
            sample = value if isinstance(value, SoundSample) else SoundSample(value)
            if not isinstance(sample.file, type) or sample.file not in by_class:
                raise ValueError(f'{base["name"]}: reference a declared SoundFile class')
            samples.append({'file': {'type': 'sound_file', 'id': by_class[sample.file]}, 'flags': sample.flags})
        record = {**base, 'flags': cls.flags, 'files': samples}
        validate_record(record)
        records.append(record)
    metadata = dict(previous.metadata) if previous else {}
    metadata['files'] = files
    document = ModuleDocument('sounds', 'sounds.txt', 3, 'soundsfile version 3', records, metadata)
    validate_document(document)
    return document


def metadata_references(document):
    # Internal file references use their own table, not operation parameter tags.
    validate_document(document)
    return iter(())


def operation_blocks(document):
    return iter(())


class SoundsCompiler:
    def __init__(self, operations=None, maps=None):
        pass

    def compile(self, document):
        files, records = validate_document(document)
        lines = ['soundsfile version 3', str(len(files))]
        lines.extend(f'{r["filename"]} {r["flags"]}' for r in files)
        lines.append(str(len(records)))
        for record in records:
            row = ['snd_' + record['name'], str(record['flags']), str(len(record['files']))]
            for sample in record['files']:
                row.extend((str(file_index(sample['file'], files)), str(sample['flags'])))
            lines.append(' '.join(row))
        return '\n'.join(lines) + '\n'
