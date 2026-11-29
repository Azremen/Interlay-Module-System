"""Alphabetical source grouping and tracked generated-file publication."""

import hashlib
import json


def group_alphabetically(names, prefix, target=200):
    """Alphabetical groups, keeping initials together near a soft size target."""
    buckets = {}
    for index, name in enumerate(names):
        letter = name[0].lower()
        if letter not in 'abcdefghijklmnopqrstuvwxyz0123456789':
            letter = 'other'
        buckets.setdefault(letter, []).append(index)
    groups = []
    pending = []
    letters = []

    def flush():
        if pending:
            label = letters[0] if len(letters) == 1 else f'{letters[0]}_{letters[-1]}'
            groups.append((f'{prefix}_{label}.py', list(pending)))
            pending.clear()
            letters.clear()

    for letter, indices in sorted(buckets.items()):
        indices.sort(key=lambda i: (names[i].casefold(), names[i]))
        if len(indices) > target * 1.25:
            flush()
            chunks = (len(indices) + target - 1) // target
            size, extra = divmod(len(indices), chunks)
            start = 0
            for chunk in range(chunks):
                end = start + size + (chunk < extra)
                groups.append((f'{prefix}_{letter}_{chunk + 1:02d}.py', indices[start:end]))
                start = end
        else:
            combined = len(pending) + len(indices)
            if pending and (combined > target * 1.25 or abs(combined - target) > abs(len(pending) - target)):
                flush()
            pending.extend(indices)
            letters.append(letter)
    flush()
    return groups


def publish_sources(directory, generated):
    """Remove only unchanged files listed by the previous generation."""
    manifest_path = directory / '.generated_files.json'
    previous = json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else {}
    stale = []
    for filename, digest in previous.items():
        path = directory / filename
        if path.name != filename or path.suffix != '.py' or path.resolve().parent != directory.resolve():
            raise ValueError('Invalid generated source-file manifest')
        if filename not in generated and path.exists():
            if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                raise ValueError(f'Previously generated file contains edits: {path}; regroup it before regenerating')
            stale.append(path)
    for filename, content in generated.items():
        (directory / filename).write_text(content, encoding='utf-8')
    for path in stale:
        path.unlink()
    manifest = {name: hashlib.sha256((directory / name).read_bytes()).hexdigest() for name in generated}
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')


