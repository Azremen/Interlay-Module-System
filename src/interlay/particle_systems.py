"""Particle systems with paired time/magnitude keys and emission vectors."""

from .owners import EntityDefinition


class ParticleSystem(EntityDefinition):
    flags = 0
    mesh = 'none'
    number = 0
    life = 1
    damping = 0
    gravity = 0
    turbulence_size = 0
    turbulence_strength = 0
    alpha = ((1, 1), (1, 1))
    red = ((1, 1), (1, 1))
    green = ((1, 1), (1, 1))
    blue = ((1, 1), (1, 1))
    scale = ((1, 1), (1, 1))
    emit_box = (1, 1, 1)
    emit_velocity = (0, 0, 0)
    emit_direction_randomness = 0
    rotation_speed = 0
    rotation_damping = 0
    _reference_type = 'particle'
