"""Explicit sound-file declarations and game-addressable sound events."""

from dataclasses import dataclass
from .owners import EntityDefinition


class SoundFile(EntityDefinition):
    """One row in the audio-file table; filenames are never deduplicated."""

    filename = ''
    flags = 0

    @classmethod
    def to_ir0(cls):
        raise ValueError('SoundFile is an audio asset; pass a Sound event to game operations')


@dataclass(frozen=True)
class SoundSample:
    """A file attachment with its own flags inside a sound event."""

    file: type[SoundFile]
    flags: int = 0


class Sound(EntityDefinition):
    """A named event referenced by operations such as play_sound."""

    flags = 0
    files = ()
    _reference_type = 'sound'
