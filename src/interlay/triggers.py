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

    def conditions(self):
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
