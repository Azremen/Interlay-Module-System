"""strings.txt parser."""
from typing import List
import re
from src.ir0 import TextEntry, decode_text_value
from src.decompiler.text_tokens import _strip_prefix, _parse_count_line, _parse_text_line
_STRINGS_HEADER_RE = re.compile(r"^stringsfile version (\d+)$")

def parse(content):
    lines = [line.rstrip('\r\n') for line in content.splitlines() if line.strip()]
    if len(lines) < 2:
        raise ValueError('Invalid strings.txt (too short)')
    header_match = _STRINGS_HEADER_RE.match(lines[0].strip())
    if not header_match:
        raise ValueError(f"Invalid strings header: '{lines[0]}'")
    version = int(header_match.group(1))
    expected_count = _parse_count_line(lines[1], 'strings.txt')
    entries: List[TextEntry] = []
    for line in lines[2:]:
        sid, sval = _parse_text_line(line, 'strings.txt')
        sid = _strip_prefix(sid, 'str_')
        entries.append(TextEntry(id=len(entries), localization=sid, value=decode_text_value(sval)))
    if len(entries) != expected_count:
        raise ValueError(f'strings count mismatch in strings.txt: header={expected_count}, parsed={len(entries)}')
    return version, entries
