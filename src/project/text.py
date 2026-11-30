"""Lossless module TXT I/O, including legacy bytes mixed with UTF-8 text."""

from pathlib import Path


def read_module_text(path):
    # Invalid UTF-8 bytes become escaped surrogates in JSON/Python literals.
    # The matching writer restores their original bytes without guessing a codec.
    return Path(path).read_text(encoding='utf-8', errors='surrogateescape')


def write_module_text(path, content):
    return Path(path).write_text(content, encoding='utf-8', errors='surrogateescape')
