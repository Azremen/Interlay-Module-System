"""Scene-prop owners and the original module-system flag helpers."""

from .owners import TriggerOwner


class SceneProp(TriggerOwner):
    flags = 0
    mesh = '0'
    physics = '0'
    # Usually derived from flags; only needed to preserve unusual imported TXT.
    header_hit_points = None
    _reference_type = 'scene_prop'


sokf_type_container = 0x05
sokf_type_ai_limiter = 0x08
sokf_type_barrier = 0x09
sokf_type_barrier_leave = 0x0a
sokf_type_ladder = 0x0b
sokf_type_barrier3d = 0x0c
sokf_type_player_limiter = 0x0d
sokf_type_ai_limiter3d = 0x0e
sokf_type_mask = 0xff
sokf_add_fire = 0x100
sokf_add_smoke = 0x200
sokf_add_light = 0x400
sokf_show_hit_point_bar = 0x800
sokf_place_at_origin = 0x1000
sokf_dynamic = 0x2000
sokf_invisible = 0x4000
sokf_destructible = 0x8000
sokf_moveable = 0x10000
sokf_face_player = 0x20000
sokf_dynamic_physics = 0x40000
sokf_missiles_not_attached = 0x80000
sokf_enforce_shadows = 0x100000
sokf_dont_move_agent_over = 0x200000
sokf_handle_as_flora = 0x1000000
sokf_static_movement = 0x2000000

spbf_hit_points_mask = 0xff
spbf_hit_points_bits = 20
spbf_init_use_time_mask = 0xff
spbf_use_time_bits = 28


def spr_hit_points(value):
    return (value & spbf_hit_points_mask) << spbf_hit_points_bits


def get_spr_hit_points(flags):
    return (flags >> spbf_hit_points_bits) & spbf_hit_points_mask


def spr_use_time(value):
    return (value & spbf_init_use_time_mask) << spbf_use_time_bits


def get_spr_use_time(flags):
    return (flags >> spbf_use_time_bits) & spbf_init_use_time_mask


spanim_linear = 0
spanim_loop_linear = 4


# WSE2 SDK additions.
sokf_weapon_knock_back_collision = 268435456
