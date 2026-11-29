"""Configurable operation blocks for menu options and dialogue lines."""

from .script import OperationBlock


class ConditionalBlock(OperationBlock):
    def __init__(self, *, conditions=None, run=None):
        for name, callback in [('conditions', conditions), ('run', run)]:
            if callback is not None:
                if not callable(callback):
                    raise ValueError(f'{name} must be callable')
                setattr(self, name, callback)

    def conditions(self):
        pass
