from typing import Tuple

def _strip_prefix(value: str, prefix: str) -> str:
    if value.startswith(prefix):
        return value[len(prefix):]
    return value

def _parse_count_line(line: str, source: str) -> int:
    try:
        return int(line.strip())
    except ValueError as exc:
        raise ValueError(f"Invalid record count in {source}: '{line}'") from exc

def _parse_text_line(line: str, source: str) -> Tuple[str, str]:
    parts = line.rstrip('\n').split(' ', 1)
    if len(parts) != 2:
        raise ValueError(f"Invalid text entry in {source}: '{line}'")
    return (parts[0], parts[1])
