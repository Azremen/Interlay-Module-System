"""Typed metadata references shared by record codecs."""

from src.ir0 import Param


def reference(value, kind, symbolic=False):
    if hasattr(value, 'to_ir0'):
        value = value.to_ir0()
    if type(value) is int:
        return {'type': kind, 'index': value}
    if not isinstance(value, (dict, Param)):
        raise ValueError(f'Expected {kind} reference')
    param = value if isinstance(value, Param) else Param.from_dict(value)
    if param.type != kind or not (type(param.index) is int or symbolic and isinstance(param.index, str)):
        raise ValueError(f'Expected {kind} reference')
    return param.to_dict()


def numeric_reference(value, kind):
    return reference(value, kind)['index']


def resolve_reference(value, kind, maps):
    param = Param.from_dict(reference(value, kind, symbolic=True))
    if isinstance(param.index, str):
        table = maps.get(kind, {})
        if param.index not in table:
            raise ValueError(f'Unknown {kind} reference: {param.index}')
        return table[param.index]
    return param.index
