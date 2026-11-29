"""quick_strings.txt parser."""
from typing import List
import re
from src.ir0 import TextEntry, decode_text_value
from src.decompiler.text_tokens import _strip_prefix, _parse_count_line, _parse_text_line
_QSTRINGS_HEADER_RE = re.compile(r"^(qstrsfile|quick_stringsfile) version (\d+)$")

def parse(content):
    lines = [line.rstrip('\r\n') for line in content.splitlines() if line.strip()]
    if not lines:
        raise ValueError('Invalid quick_strings.txt (empty)')
    first = lines[0].strip()
    body_start = 1
    version = 1
    header_match = _QSTRINGS_HEADER_RE.match(first)
    if header_match:
        version = int(header_match.group(2))
        if len(lines) < 2:
            raise ValueError('Invalid quick_strings.txt (missing count)')
        expected_count = _parse_count_line(lines[1], 'quick_strings.txt')
        body_start = 2
    else:
        expected_count = _parse_count_line(first, 'quick_strings.txt')
    entries: List[TextEntry] = []
    for line in lines[body_start:]:
        qid, qval = _parse_text_line(line, 'quick_strings.txt')
        qid = _strip_prefix(qid, 'qstr_')
        entries.append(TextEntry(id=len(entries), localization=qid, value=decode_text_value(qval), kind='quick_string'))
    if len(entries) != expected_count:
        raise ValueError(f'quick strings count mismatch in quick_strings.txt: header={expected_count}, parsed={len(entries)}')
    return version, entries
