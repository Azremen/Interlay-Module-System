"""Embedded trigger sources, sharing the same operation-block base as scripts."""

from .script import OperationBlock

_UNSET = object()


class SimpleTrigger(OperationBlock):
    # Used only when this class is discovered in the standalone trigger package.
    id = None
    name = None
    check = None

    def __init__(self, *, check=_UNSET, run=_UNSET):
        if check is not _UNSET:
            self.check = check
        if run is not _UNSET:
            if not callable(run):
                raise ValueError('Trigger run callback must be callable')
            # Instance assignment keeps an external zero-argument function unbound.
            self.run = run


class Trigger(SimpleTrigger):
    delay = 0.0
    rearm = 0.0

    def __init__(self, *, check=_UNSET, delay=_UNSET, rearm=_UNSET,
                 conditions=_UNSET, run=_UNSET):
        super().__init__(check=check, run=run)
        if delay is not _UNSET:
            self.delay = delay
        if rearm is not _UNSET:
            self.rearm = rearm
        if conditions is not _UNSET:
            if not callable(conditions):
                raise ValueError('Trigger conditions callback must be callable')
            self.conditions = conditions

    def conditions(self) -> object:
        pass


# Event values from the original PK module-system header.
ti_once = 100000000.0
ti_simulate_battle = -5.0
ti_on_party_encounter = -6.0
ti_question_answered = -8.0
ti_server_player_joined = -15.0
ti_on_multiplayer_mission_end = -16.0
ti_before_mission_start = -19.0
ti_after_mission_start = -20.0
ti_tab_pressed = -21.0
ti_inventory_key_pressed = -22.0
ti_escape_pressed = -23.0
ti_battle_window_opened = -24.0
ti_on_agent_spawn = -25.0
ti_on_agent_killed_or_wounded = -26.0
ti_on_agent_knocked_down = -27.0
ti_on_agent_hit = -28.0
ti_on_player_exit = -29.0
ti_on_leave_area = -30.0
ti_on_scene_prop_init = -40.0
ti_on_scene_prop_hit = -42.0
ti_on_scene_prop_destroy = -43.0
ti_on_scene_prop_use = -44.0
ti_on_scene_prop_is_animating = -45.0
ti_on_scene_prop_animation_finished = -46.0
ti_on_scene_prop_start_use = -47.0
ti_on_scene_prop_cancel_use = -48.0
ti_scene_prop_deformation_finished = -76.0
ti_on_init_item = -50.0
ti_on_weapon_attack = -51.0
ti_on_missile_hit = -52.0
ti_on_shield_hit = -80.0
ti_on_item_picked_up = -53.0
ti_on_item_dropped = -54.0
ti_on_agent_mount = -55.0
ti_on_agent_dismount = -56.0
ti_on_item_wielded = -57.0
ti_on_item_unwielded = -58.0
ti_on_order_issued = -71.0
ti_on_presentation_load = -60.0
ti_on_presentation_run = -61.0
ti_on_presentation_event_state_change = -62.0
ti_on_presentation_mouse_enter_leave = -63.0
ti_on_presentation_mouse_press = -64.0
ti_on_init_map_icon = -70.0
ti_on_switch_to_map = -75.0

TRIGGER_NAMES = {value: name for name, value in list(globals().items())
                 if name.startswith("ti_") and isinstance(value, float)}


# WSE2 SDK additions.
ti_on_scene_prop_stepped_on = -100.0
ti_on_scene_prop_intersect_with_agent = -100.0
ti_on_init_missile = -101.0
ti_on_agent_turn = -102.0
ti_on_agent_blocked = -103.0
ti_on_missile_dive = -104.0
ti_on_agent_start_reloading = -105.0
ti_on_agent_end_reloading = -106.0
ti_on_shield_penetrated = -107.0
ti_on_scene_prop_is_deforming = -108.0
ti_on_agent_fill_collision_capsule = -109.0
ti_on_agent_fill_movement_capsule = -110.0
ti_on_agent_block_crushed = -111.0
ti_on_agent_routed = -112.0
ti_on_agent_footstep_sound_played = -113.0
ti_on_cheat_detected = -114.0
acd_aim_snap = 10
acd_time_skew = 11
acd_spread_luck = 12
acd_attack_cadence = 13
acd_auto_block = 14
acd_auto_attack = 15
acd_seed_mismatch = 16
acd_aim_lead = 17
acd_module_report = 100
acs_detections = 0
acs_seed_mismatches = 1
acs_time_skew_ratio = 2
acs_time_skew_windows = 3
acs_max_aim_speed = 4
acs_aim_snaps = 5
acs_spread_mean = 6
acs_spread_shots = 7
acs_melee_attacks_in_window = 8
acs_ranged_attacks_in_window = 9
acs_autoblock_samples = 10
acs_autoblock_match = 11
acs_autoblock_reaction_ms = 12
acs_autoblock_feint_follows = 13
acs_autoblock_offscreen = 14
acs_autoattack_samples = 15
acs_autoattack_open_rate = 16
acs_autoattack_reaction_ms = 17
acs_autoattack_feint_follows = 18
acs_autoattack_chambers = 19
acs_autoattack_chamber_rate = 20
acs_aimlead_hard_shots = 21
acs_aimlead_err_deg = 22
acs_aimlead_flat_ratio = 23
acs_time_skew_max = 24
acs_time_skew_stall = 25
aco_mode = 0
aco_kick_on_detection = 1
aco_exempt_admins = 2
aco_auto_temp_ban_seconds = 3
aco_report_cooldown = 4
aco_validate_seed = 10
aco_server_authoritative_seed = 11
aco_seed_mismatch_max = 12
aco_detect_aim_snap = 20
aco_aim_snap_deg_per_sec = 21
aco_aim_snap_correlation_ms = 22
aco_aim_snap_max_count = 23
aco_aim_snap_window = 24
aco_detect_time_skew = 30
aco_max_time_skew_ratio = 31
aco_time_skew_windows = 32
aco_time_skew_window_span = 33
aco_detect_spread_luck = 40
aco_spread_window_shots = 41
aco_spread_luck_mean = 42
aco_detect_attack_cadence = 50
aco_max_melee_attacks = 51
aco_max_ranged_attacks = 52
aco_attack_cadence_window = 53
aco_detect_auto_block = 60
aco_auto_block_samples = 61
aco_auto_block_match_rate = 62
aco_auto_block_reaction_ms = 63
aco_auto_block_feint_window_ms = 64
aco_auto_block_feint_follows = 65
aco_auto_block_view_cone = 66
aco_auto_block_offscreen_min = 67
aco_detect_auto_attack = 70
aco_auto_attack_samples = 71
aco_auto_attack_open_rate = 72
aco_auto_attack_reaction_ms = 73
aco_auto_attack_feint_window_ms = 74
aco_auto_attack_feint_follows = 75
aco_auto_attack_chamber_rate = 76
aco_auto_attack_chamber_min = 77
aco_detect_aim_lead = 80
aco_aim_lead_cone = 81
aco_aim_lead_max_range = 82
aco_aim_lead_hard_shots = 83
aco_aim_lead_hard_difficulty = 84
aco_aim_lead_max_err = 85
aco_aim_lead_flat_ratio = 86
acm_off = 0
acm_silent = 1
acm_enforce = 2
gk_walk = 52
gk_walk_toggle = 53
gk_rear_horse = 54
gk_hide_ui = 55
gk_hide_tooltips = 56
gk_sheath_secondary_weapon = 57
gk_drop_secondary_weapon = 58
gk_dismount = 59
gk_command_line = 60
gk_camera_closer = 61
gk_camera_farther = 62
gk_spectator_camera_move_forward = 63
gk_spectator_camera_move_backward = 64
gk_spectator_camera_move_left = 65
gk_spectator_camera_move_right = 66
gk_spectator_camera_faster = 67
gk_spectator_camera_slower = 68
gk_map_move_forward = 69
gk_map_move_backward = 70
gk_map_move_left = 71
gk_map_move_right = 72
gk_map_wait = 73
gk_take_screenshot = 74
gk_custom_1 = 75
gk_custom_2 = 76
gk_custom_3 = 77
gk_custom_4 = 78
gk_custom_5 = 79
gk_custom_6 = 80
gk_custom_7 = 81
gk_custom_8 = 82
gk_custom_9 = 83
gk_custom_10 = 84
gk_custom_11 = 85
gk_custom_12 = 86
gk_custom_13 = 87
gk_custom_14 = 88
gk_custom_15 = 89
gk_custom_16 = 90
gk_custom_17 = 91
gk_custom_18 = 92
gk_custom_19 = 93
gk_custom_20 = 94

def _register_trigger_names():
    for name, value in list(globals().items()):
        if name.startswith("ti_") and isinstance(value, float):
            TRIGGER_NAMES.setdefault(value, name)


_register_trigger_names()
del _register_trigger_names
