# Sounds

`sounds.txt` contains two independent ordered tables: audio files and named sound
events. Both are declared explicitly in source. Compilation never deduplicates
files by filename, flags, or contents, and never generates file declarations from
strings used inside an event.

```python
from interlay.sounds import SoundFile, Sound, SoundSample
from interlay.header_sounds import sf_2d, sf_priority_9, sf_vol_3


class drum(SoundFile):
    id = 0
    filename = "drum_3.ogg"
    flags = sf_2d | sf_priority_9 | sf_vol_3


class click(Sound):
    id = 0
    flags = sf_2d | sf_priority_9 | sf_vol_3
    files = [drum]


class repeated_drum(Sound):
    files = [drum, SoundSample(drum, flags=7), drum]
```

`Sound` is the game-addressable event: `play_sound(click)` or
`play_sound(sound['click'])`. `SoundFile` has no operation parameter tag and cannot
be played directly. `snd_` is added on export, not included in the logical name.

There are three separate flag fields: file flags, event flags, and flags on each
file attachment. None is inferred from another. Bare file classes in `files`
mean attachment flags zero. `SoundSample` preserves an explicit attachment flag.
File/event flags use readable SDK constants while retaining unknown bits.
Attachment flags are emitted as integers without assigning additional semantics.

## IDs and identity

Both classes support optional numeric `id` and logical `name`. Their default name
is the class name. File IDs and event IDs use separate instances of the common
vacant-slot allocator. Imported classes do not become duplicate declarations.
Multiple declarations may share a source file.

Two `SoundFile` classes with the same filename remain two rows, even when all
their fields match. Referencing one file from several events shares that explicit
row. Repeated attachments retain their order. Unused declarations are exported.
Empty events are retained as events with zero files.

Decompilation pins both tables' original numeric positions. File rows have no
textual IDs in TXT, so their source identities are generated from filenames with
collision suffixes. These identities are organizational; filenames and numeric
IDs are preserved independently. No event role is inferred from its name.

## Source layout and IR

Both tables live under `src/sounds/`, independently grouped alphabetically near
200 declarations per file:

- `files_*.py`: explicit `SoundFile` classes.
- `sounds_*.py`: `Sound` classes importing their file declarations directly.

No declaration list, re-export facade, or deduplication registry is generated.

`ir0/sounds.json` is a `ModuleDocument`, kind `sounds`, version 3. Its `records`
contain events; the required `metadata.files` table contains file rows with
`id`, `name`, `filename`, and `flags`. Each event has ordered `files` attachments,
each containing a `sound_file` metadata reference and its flags. `sound_file` is
not a new operation tag; tag 16 continues to reference events only.

All source declarations rebuild both tables together. An absent sounds package
preserves imported sound IR; an empty package clears both tables, subject to
reference validation. Invalid declarations or file references fail before any
canonical IR is published. Python compilation updates IR; TXT export is separate.

## Verification

PK supplies 246 events and 386 file declarations. Generic fixtures additionally
cover duplicate filenames with different flags, unused files, repeated/shared
attachments, empty events, unknown flag bits, imported aliases, automatic IDs,
fresh builds without imported IR, malformed input, and failure recovery.
