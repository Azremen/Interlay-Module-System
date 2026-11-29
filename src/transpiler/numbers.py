"""Render SDK constants while retaining unknown numeric bits."""
def header_number(value, module, prefixes, packed=()):
    """Use exact SDK names/atomic bits, retaining every unrecognized bit."""
    if value <= 0:
        return str(value), set()
    choices = [(name, n) for name, n in vars(module).items()
               if name.startswith(prefixes) and type(n) is int and n > 0
               and not name.endswith(('_mask', '_bits', '_min_val'))]
    for name, number in choices:
        if number == value:
            return name, {name}
    parts, imports = [], set()
    remaining = value
    for mask, starts in packed:
        field = remaining & mask
        if field:
            name = next((name for name, number in choices if name.startswith(starts) and number == field), None)
            if name:
                parts.append(name)
                imports.add(name)
            else:
                parts.append(hex(field))
            remaining &= ~mask
    for name, number in choices:
        if number & (number - 1) == 0 and remaining & number:
            parts.append(name)
            imports.add(name)
            remaining &= ~number
    if remaining:
        parts.append(hex(remaining))
    return ' | '.join(parts), imports
