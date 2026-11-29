"""Declarative entities with ordered embedded trigger attachments."""

from .base import Entity


class EntityDefinition(Entity):
    id = None
    name = None
    _reference_type = None

    @classmethod
    def to_ir0(cls):
        name = cls.__dict__.get('_interlay_entity_name')
        if name is None:
            raise ValueError(f'Entity class {cls.__name__} was not discovered by the compiler')
        if cls._reference_type is None:
            raise ValueError(f'{cls.__name__} has no tagged operation reference type')
        return {'type': cls._reference_type, 'id': name}


class TriggerOwner(EntityDefinition):
    triggers = ()
