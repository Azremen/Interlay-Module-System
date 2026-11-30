"""Shared field validation; format rules belong to their compiler modules."""
from decimal import Decimal, InvalidOperation
import re
from src.ir0 import Operation

def integer(value, label):
    if type(value) is not int:
        raise ValueError(f'{label} must be an integer')
    return value

def token(value, label):
    if not isinstance(value, str) or not value or any(c.isspace() for c in value):
        raise ValueError(f'{label} must be a nonempty token')
    return value

def numeric_token(value, label):
    if type(value) not in (str, int, float):
        raise ValueError(f'{label} must be numeric')
    text = value if isinstance(value, str) else f'{value:.6f}'
    token(text, label)
    if not re.fullmatch(r'[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?', text):
        raise ValueError(f'{label} must be a numeric token')
    try:
        finite = Decimal(text).is_finite()
    except InvalidOperation as exc:
        raise ValueError(f'{label} must be numeric') from exc
    if not finite:
        raise ValueError(f'{label} must be finite')
    return text

def inline_text(value, label, empty=False):
    from src.ir0 import encode_text_value
    if not isinstance(value, str) or not empty and not value:
        raise ValueError(f'{label} must be text')
    if value:
        token(encode_text_value(value), label)
    return value


def numeric_vector(value, size, label):
    if not isinstance(value, (list, tuple)) or len(value) != size:
        raise ValueError(f'{label} requires {size} coordinates')
    return [numeric_token(component, label) for component in value]

def operations(record, field):
    if not isinstance(record[field], list):
        raise ValueError(f'{field} must be an operation list')
    for operation in record[field]:
        Operation.from_dict(operation)
