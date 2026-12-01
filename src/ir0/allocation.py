from typing import Dict, Optional, List

def allocate_slots(requested: Dict[str, Optional[int]]) -> List[str]:
    """Preserve requested slots; assign remaining symbols to vacancies by name."""
    slots: List[Optional[str]] = [None] * len(requested)
    unassigned = []
    for key, index in sorted(requested.items()):
        if index is None or (type(index) is int and index == -1):
            unassigned.append(key)
        elif type(index) is not int or not 0 <= index < len(slots):
            raise ValueError(f"Invalid numeric ID {index!r} for {key}")
        elif slots[index] is not None:
            raise ValueError(f"Duplicate numeric ID {index}: {slots[index]} and {key}")
        else:
            slots[index] = key
    vacancies = (i for i, key in enumerate(slots) if key is None)
    for key, index in zip(unassigned, vacancies):
        slots[index] = key
    result: List[str] = []
    for slot in slots:
        if slot is None:
            raise RuntimeError("Failed to allocate all slots")
        result.append(slot)
    return result
