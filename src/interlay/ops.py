"""
Operations Module

Auto-generated from opcodes.json.
Contains all 1423+ operations as callable functions.

Each operation is a stub that can be:
1. Used for code generation (transpiler output)
2. Traced for analysis
3. Executed in a runtime environment (future)
"""

from typing import Any, Union
from .vars import VarRef
from .refs import EntityRef
from .context import record_op


# Type alias for parameters
Param = Union[int, VarRef, EntityRef]


# --- Operations ---

def call_script(*args) -> None:
    """call_script, script_id, [script_param...]"""
    record_op('call_script', *args)

def try_end(*args) -> None:
    """try_end"""
    record_op('try_end', *args)

def try_begin(*args) -> None:
    """try_begin"""
    record_op('try_begin', *args)

def else_try(*args) -> None:
    """else_try"""
    record_op('else_try', *args)

def try_for_range(*args) -> None:
    """try_for_range, destination, lower_bound, upper_bound"""
    record_op('try_for_range', *args)

def try_for_range_backwards(*args) -> None:
    """try_for_range_backwards, destination, lower_bound, upper_bound"""
    record_op('try_for_range_backwards', *args)

def break_loop(*args) -> None:
    """break_loop"""
    record_op('break_loop', *args)

def continue_loop(*args) -> None:
    """continue_loop"""
    record_op('continue_loop', *args)

def try_for_parties(*args) -> None:
    """try_for_parties, destination"""
    record_op('try_for_parties', *args)

def try_for_agents(*args) -> None:
    """try_for_agents, cur_agent_no, [position_no], [radius_fixed_point], [use_mission_grid]"""
    record_op('try_for_agents', *args)

def try_for_prop_instances(*args) -> None:
    """try_for_prop_instances, destination, [object_id], [object_type]"""
    record_op('try_for_prop_instances', *args)

def try_for_players(*args) -> None:
    """try_for_players, destination, [skip_server]"""
    record_op('try_for_players', *args)

def try_for_dict_keys(*args) -> None:
    """try_for_dict_keys, cur_key_string_register, dict"""
    record_op('try_for_dict_keys', *args)

def store_script_param_1(*args) -> None:
    """store_script_param_1, destination"""
    record_op('store_script_param_1', *args)

def store_script_param_2(*args) -> None:
    """store_script_param_2, destination"""
    record_op('store_script_param_2', *args)

def store_script_param(*args) -> None:
    """store_script_param, destination, script_param_index"""
    record_op('store_script_param', *args)

def ge(*args) -> None:
    """ge, value1, value2"""
    record_op('ge', *args)

def eq(*args) -> None:
    """eq, value1, value2"""
    record_op('eq', *args)

def gt(*args) -> None:
    """gt, value1, value2"""
    record_op('gt', *args)

def is_between(*args) -> None:
    """is_between, value, lower_bound, upper_bound"""
    record_op('is_between', *args)

def entering_town(*args) -> None:
    """entering_town, town_id"""
    record_op('entering_town', *args)

def map_free(*args) -> None:
    """map_free"""
    record_op('map_free', *args)

def encountered_party_is_attacker(*args) -> None:
    """encountered_party_is_attacker"""
    record_op('encountered_party_is_attacker', *args)

def conversation_screen_is_active(*args) -> None:
    """conversation_screen_is_active"""
    record_op('conversation_screen_is_active', *args)

def in_meta_mission(*args) -> None:
    """in_meta_mission"""
    record_op('in_meta_mission', *args)

def set_player_troop(*args) -> None:
    """set_player_troop, troop_id"""
    record_op('set_player_troop', *args)

def store_repeat_object(*args) -> None:
    """store_repeat_object, destination"""
    record_op('store_repeat_object', *args)

def is_cheat_mode_enabled(*args) -> None:
    """is_cheat_mode_enabled"""
    record_op('is_cheat_mode_enabled', *args)

def get_operation_set_version(*args) -> None:
    """get_operation_set_version, destination"""
    record_op('get_operation_set_version', *args)

def set_physics_delta_time(*args) -> None:
    """set_physics_delta_time, fixed_value"""
    record_op('set_physics_delta_time', *args)

def set_result_string(*args) -> None:
    """set_result_string, string"""
    record_op('set_result_string', *args)

def is_camera_in_first_person(*args) -> None:
    """is_camera_in_first_person"""
    record_op('is_camera_in_first_person', *args)

def set_camera_in_first_person(*args) -> None:
    """set_camera_in_first_person, value"""
    record_op('set_camera_in_first_person', *args)

def game_key_get_mapped_key_name(*args) -> None:
    """game_key_get_mapped_key_name, string_register, game_key_no, [alternative]"""
    record_op('game_key_get_mapped_key_name', *args)

def key_is_down(*args) -> None:
    """key_is_down, key, [bypass_console_check]"""
    record_op('key_is_down', *args)

def key_clicked(*args) -> None:
    """key_clicked, key, [bypass_console_check]"""
    record_op('key_clicked', *args)

def game_key_is_down(*args) -> None:
    """game_key_is_down, game_key_no, [bypass_console_check]"""
    record_op('game_key_is_down', *args)

def game_key_clicked(*args) -> None:
    """game_key_clicked, game_key_no, [bypass_console_check]"""
    record_op('game_key_clicked', *args)

def mouse_get_position(*args) -> None:
    """mouse_get_position, position"""
    record_op('mouse_get_position', *args)

def omit_key_once(*args) -> None:
    """omit_key_once, key_code"""
    record_op('omit_key_once', *args)

def clear_omitted_keys(*args) -> None:
    """clear_omitted_keys"""
    record_op('clear_omitted_keys', *args)

def get_global_cloud_amount(*args) -> None:
    """get_global_cloud_amount, destination"""
    record_op('get_global_cloud_amount', *args)

def set_global_cloud_amount(*args) -> None:
    """set_global_cloud_amount, value"""
    record_op('set_global_cloud_amount', *args)

def get_global_haze_amount(*args) -> None:
    """get_global_haze_amount, destination"""
    record_op('get_global_haze_amount', *args)

def set_global_haze_amount(*args) -> None:
    """set_global_haze_amount, value"""
    record_op('set_global_haze_amount', *args)

def hero_can_join(*args) -> None:
    """hero_can_join, [party_id]"""
    record_op('hero_can_join', *args)

def hero_can_join_as_prisoner(*args) -> None:
    """hero_can_join_as_prisoner, [party_id]"""
    record_op('hero_can_join_as_prisoner', *args)

def party_can_join(*args) -> None:
    """party_can_join"""
    record_op('party_can_join', *args)

def party_can_join_as_prisoner(*args) -> None:
    """party_can_join_as_prisoner"""
    record_op('party_can_join_as_prisoner', *args)

def troops_can_join(*args) -> None:
    """troops_can_join, value"""
    record_op('troops_can_join', *args)

def troops_can_join_as_prisoner(*args) -> None:
    """troops_can_join_as_prisoner, value"""
    record_op('troops_can_join_as_prisoner', *args)

def party_can_join_party(*args) -> None:
    """party_can_join_party, joiner_party_id, host_party_id, [flip_prisoners]"""
    record_op('party_can_join_party', *args)

def party_end_battle(*args) -> None:
    """party_end_battle, party_no"""
    record_op('party_end_battle', *args)

def main_party_has_troop(*args) -> None:
    """main_party_has_troop, troop_id"""
    record_op('main_party_has_troop', *args)

def party_is_in_town(*args) -> None:
    """party_is_in_town, party_id, town_party_id"""
    record_op('party_is_in_town', *args)

def party_is_in_any_town(*args) -> None:
    """party_is_in_any_town, party_id"""
    record_op('party_is_in_any_town', *args)

def party_is_active(*args) -> None:
    """party_is_active, party_id"""
    record_op('party_is_active', *args)

def player_has_item(*args) -> None:
    """player_has_item, item_id"""
    record_op('player_has_item', *args)

def troop_has_item_equipped(*args) -> None:
    """troop_has_item_equipped, troop_id, item_id"""
    record_op('troop_has_item_equipped', *args)

def troop_is_mounted(*args) -> None:
    """troop_is_mounted, troop_id"""
    record_op('troop_is_mounted', *args)

def troop_is_guarantee_ranged(*args) -> None:
    """troop_is_guarantee_ranged, troop_id"""
    record_op('troop_is_guarantee_ranged', *args)

def troop_is_guarantee_horse(*args) -> None:
    """troop_is_guarantee_horse, troop_id"""
    record_op('troop_is_guarantee_horse', *args)

def check_quest_active(*args) -> None:
    """check_quest_active, quest_id"""
    record_op('check_quest_active', *args)

def check_quest_finished(*args) -> None:
    """check_quest_finished, quest_id"""
    record_op('check_quest_finished', *args)

def check_quest_succeeded(*args) -> None:
    """check_quest_succeeded, quest_id"""
    record_op('check_quest_succeeded', *args)

def check_quest_failed(*args) -> None:
    """check_quest_failed, quest_id"""
    record_op('check_quest_failed', *args)

def check_quest_concluded(*args) -> None:
    """check_quest_concluded, quest_id"""
    record_op('check_quest_concluded', *args)

def is_trial_version(*args) -> None:
    """is_trial_version"""
    record_op('is_trial_version', *args)

def is_edit_mode_enabled(*args) -> None:
    """is_edit_mode_enabled"""
    record_op('is_edit_mode_enabled', *args)

def options_get_damage_to_player(*args) -> None:
    """options_get_damage_to_player, destination, [percentage]"""
    record_op('options_get_damage_to_player', *args)

def options_set_damage_to_player(*args) -> None:
    """options_set_damage_to_player, value, [percentage]"""
    record_op('options_set_damage_to_player', *args)

def options_get_damage_to_friends(*args) -> None:
    """options_get_damage_to_friends, destination, [percentage]"""
    record_op('options_get_damage_to_friends', *args)

def options_set_damage_to_friends(*args) -> None:
    """options_set_damage_to_friends, value, [percentage]"""
    record_op('options_set_damage_to_friends', *args)

def options_get_combat_ai(*args) -> None:
    """options_get_combat_ai, destination"""
    record_op('options_get_combat_ai', *args)

def options_set_combat_ai(*args) -> None:
    """options_set_combat_ai, value"""
    record_op('options_set_combat_ai', *args)

def options_get_campaign_ai(*args) -> None:
    """options_get_campaign_ai, destination"""
    record_op('options_get_campaign_ai', *args)

def options_set_campaign_ai(*args) -> None:
    """options_set_campaign_ai, value"""
    record_op('options_set_campaign_ai', *args)

def options_get_combat_speed(*args) -> None:
    """options_get_combat_speed, destination"""
    record_op('options_get_combat_speed', *args)

def options_set_combat_speed(*args) -> None:
    """options_set_combat_speed, value"""
    record_op('options_set_combat_speed', *args)

def options_get_battle_size(*args) -> None:
    """options_get_battle_size, destination"""
    record_op('options_get_battle_size', *args)

def options_set_battle_size(*args) -> None:
    """options_set_battle_size, value"""
    record_op('options_set_battle_size', *args)

def profile_get_banner_id(*args) -> None:
    """profile_get_banner_id, destination"""
    record_op('profile_get_banner_id', *args)

def profile_set_banner_id(*args) -> None:
    """profile_set_banner_id, value"""
    record_op('profile_set_banner_id', *args)

def get_achievement_stat(*args) -> None:
    """get_achievement_stat, destination, achievement_id, stat_index"""
    record_op('get_achievement_stat', *args)

def set_achievement_stat(*args) -> None:
    """set_achievement_stat, achievement_id, stat_index, value"""
    record_op('set_achievement_stat', *args)

def unlock_achievement(*args) -> None:
    """unlock_achievement, achievement_id"""
    record_op('unlock_achievement', *args)

def send_message_to_url(*args) -> None:
    """send_message_to_url, string_id, encode_url"""
    record_op('send_message_to_url', *args)

def multiplayer_send_message_to_server(*args) -> None:
    """multiplayer_send_message_to_server, message_type"""
    record_op('multiplayer_send_message_to_server', *args)

def multiplayer_send_int_to_server(*args) -> None:
    """multiplayer_send_int_to_server, message_type, value"""
    record_op('multiplayer_send_int_to_server', *args)

def multiplayer_send_2_int_to_server(*args) -> None:
    """multiplayer_send_2_int_to_server, message_type, value, value"""
    record_op('multiplayer_send_2_int_to_server', *args)

def multiplayer_send_3_int_to_server(*args) -> None:
    """multiplayer_send_3_int_to_server, message_type, value, value, value"""
    record_op('multiplayer_send_3_int_to_server', *args)

def multiplayer_send_4_int_to_server(*args) -> None:
    """multiplayer_send_4_int_to_server, message_type, value, value, value, value"""
    record_op('multiplayer_send_4_int_to_server', *args)

def multiplayer_send_string_to_server(*args) -> None:
    """multiplayer_send_string_to_server, message_type, string_id"""
    record_op('multiplayer_send_string_to_server', *args)

def multiplayer_send_message_to_player(*args) -> None:
    """multiplayer_send_message_to_player, player_id, message_type"""
    record_op('multiplayer_send_message_to_player', *args)

def multiplayer_send_int_to_player(*args) -> None:
    """multiplayer_send_int_to_player, player_id, message_type, value"""
    record_op('multiplayer_send_int_to_player', *args)

def multiplayer_send_2_int_to_player(*args) -> None:
    """multiplayer_send_2_int_to_player, player_id, message_type, value, value"""
    record_op('multiplayer_send_2_int_to_player', *args)

def multiplayer_send_3_int_to_player(*args) -> None:
    """multiplayer_send_3_int_to_player, player_id, message_type, value, value, value"""
    record_op('multiplayer_send_3_int_to_player', *args)

def multiplayer_send_4_int_to_player(*args) -> None:
    """multiplayer_send_4_int_to_player, player_id, message_type, value, value, value, value"""
    record_op('multiplayer_send_4_int_to_player', *args)

def multiplayer_send_string_to_player(*args) -> None:
    """multiplayer_send_string_to_player, player_id, message_type, string_id"""
    record_op('multiplayer_send_string_to_player', *args)

def get_max_players(*args) -> None:
    """get_max_players, destination"""
    record_op('get_max_players', *args)

def player_is_active(*args) -> None:
    """player_is_active, player_id"""
    record_op('player_is_active', *args)

def player_get_team_no(*args) -> None:
    """player_get_team_no, destination, player_id"""
    record_op('player_get_team_no', *args)

def player_set_team_no(*args) -> None:
    """player_set_team_no, player_id, team_id"""
    record_op('player_set_team_no', *args)

def player_get_troop_id(*args) -> None:
    """player_get_troop_id, destination, player_id"""
    record_op('player_get_troop_id', *args)

def player_set_troop_id(*args) -> None:
    """player_set_troop_id, player_id, troop_id"""
    record_op('player_set_troop_id', *args)

def player_get_agent_id(*args) -> None:
    """player_get_agent_id, destination, player_id"""
    record_op('player_get_agent_id', *args)

def player_get_gold(*args) -> None:
    """player_get_gold, destination, player_id"""
    record_op('player_get_gold', *args)

def player_set_gold(*args) -> None:
    """player_set_gold, player_id, value, max_value"""
    record_op('player_set_gold', *args)

def player_spawn_new_agent(*args) -> None:
    """player_spawn_new_agent, player_id, entry_point"""
    record_op('player_spawn_new_agent', *args)

def player_add_spawn_item(*args) -> None:
    """player_add_spawn_item, player_id, item_slot_no, item_id"""
    record_op('player_add_spawn_item', *args)

def multiplayer_get_my_team(*args) -> None:
    """multiplayer_get_my_team, destination"""
    record_op('multiplayer_get_my_team', *args)

def multiplayer_get_my_troop(*args) -> None:
    """multiplayer_get_my_troop, destination"""
    record_op('multiplayer_get_my_troop', *args)

def multiplayer_set_my_troop(*args) -> None:
    """multiplayer_set_my_troop, destination"""
    record_op('multiplayer_set_my_troop', *args)

def multiplayer_get_my_gold(*args) -> None:
    """multiplayer_get_my_gold, destination"""
    record_op('multiplayer_get_my_gold', *args)

def multiplayer_get_my_player(*args) -> None:
    """multiplayer_get_my_player, destination"""
    record_op('multiplayer_get_my_player', *args)

def multiplayer_clear_scene(*args) -> None:
    """multiplayer_clear_scene"""
    record_op('multiplayer_clear_scene', *args)

def multiplayer_is_server(*args) -> None:
    """multiplayer_is_server"""
    record_op('multiplayer_is_server', *args)

def multiplayer_is_dedicated_server(*args) -> None:
    """multiplayer_is_dedicated_server"""
    record_op('multiplayer_is_dedicated_server', *args)

def game_in_multiplayer_mode(*args) -> None:
    """game_in_multiplayer_mode"""
    record_op('game_in_multiplayer_mode', *args)

def multiplayer_make_everyone_enemy(*args) -> None:
    """multiplayer_make_everyone_enemy"""
    record_op('multiplayer_make_everyone_enemy', *args)

def player_control_agent(*args) -> None:
    """player_control_agent, player_id, agent_id"""
    record_op('player_control_agent', *args)

def player_get_item_id(*args) -> None:
    """player_get_item_id, destination, player_id, item_slot_no"""
    record_op('player_get_item_id', *args)

def player_get_banner_id(*args) -> None:
    """player_get_banner_id, destination, player_id"""
    record_op('player_get_banner_id', *args)

def game_get_reduce_campaign_ai(*args) -> None:
    """game_get_reduce_campaign_ai, destination"""
    record_op('game_get_reduce_campaign_ai', *args)

def multiplayer_find_spawn_point(*args) -> None:
    """multiplayer_find_spawn_point, destination, team_no, examine_all_spawn_points, is_horseman"""
    record_op('multiplayer_find_spawn_point', *args)

def set_spawn_effector_scene_prop_kind(*args) -> None:
    """set_spawn_effector_scene_prop_kind, team_no, scene_prop_kind_no"""
    record_op('set_spawn_effector_scene_prop_kind', *args)

def set_spawn_effector_scene_prop_id(*args) -> None:
    """set_spawn_effector_scene_prop_id, team_no, scene_prop_id"""
    record_op('set_spawn_effector_scene_prop_id', *args)

def player_set_is_admin(*args) -> None:
    """player_set_is_admin, player_id, value"""
    record_op('player_set_is_admin', *args)

def player_is_admin(*args) -> None:
    """player_is_admin, player_id"""
    record_op('player_is_admin', *args)

def player_get_score(*args) -> None:
    """player_get_score, destination, player_id"""
    record_op('player_get_score', *args)

def player_set_score(*args) -> None:
    """player_set_score, player_id, value"""
    record_op('player_set_score', *args)

def player_get_kill_count(*args) -> None:
    """player_get_kill_count, destination, player_id"""
    record_op('player_get_kill_count', *args)

def player_set_kill_count(*args) -> None:
    """player_set_kill_count, player_id, value"""
    record_op('player_set_kill_count', *args)

def player_get_death_count(*args) -> None:
    """player_get_death_count, destination, player_id"""
    record_op('player_get_death_count', *args)

def player_set_death_count(*args) -> None:
    """player_set_death_count, player_id, value"""
    record_op('player_set_death_count', *args)

def player_get_ping(*args) -> None:
    """player_get_ping, destination, player_id"""
    record_op('player_get_ping', *args)

def player_is_busy_with_menus(*args) -> None:
    """player_is_busy_with_menus, player_id"""
    record_op('player_is_busy_with_menus', *args)

def player_get_is_muted(*args) -> None:
    """player_get_is_muted, destination, player_id"""
    record_op('player_get_is_muted', *args)

def player_set_is_muted(*args) -> None:
    """player_set_is_muted, player_id, value, [mute_for_everyone]"""
    record_op('player_set_is_muted', *args)

def player_get_unique_id(*args) -> None:
    """player_get_unique_id, destination, player_id"""
    record_op('player_get_unique_id', *args)

def player_get_gender(*args) -> None:
    """player_get_gender, destination, player_id"""
    record_op('player_get_gender', *args)

def team_get_bot_kill_count(*args) -> None:
    """team_get_bot_kill_count, destination, team_id"""
    record_op('team_get_bot_kill_count', *args)

def team_set_bot_kill_count(*args) -> None:
    """team_get_bot_kill_count, destination, team_id"""
    record_op('team_set_bot_kill_count', *args)

def team_get_bot_death_count(*args) -> None:
    """team_get_bot_death_count, destination, team_id"""
    record_op('team_get_bot_death_count', *args)

def team_set_bot_death_count(*args) -> None:
    """team_get_bot_death_count, destination, team_id"""
    record_op('team_set_bot_death_count', *args)

def team_get_kill_count(*args) -> None:
    """team_get_kill_count, destination, team_id"""
    record_op('team_get_kill_count', *args)

def team_get_score(*args) -> None:
    """team_get_score, destination, team_id"""
    record_op('team_get_score', *args)

def team_set_score(*args) -> None:
    """team_set_score, team_id, value"""
    record_op('team_set_score', *args)

def team_set_faction(*args) -> None:
    """team_set_faction, team_id, faction_id"""
    record_op('team_set_faction', *args)

def team_get_faction(*args) -> None:
    """team_get_faction, destination, team_id"""
    record_op('team_get_faction', *args)

def player_save_picked_up_items_for_next_spawn(*args) -> None:
    """player_save_picked_up_items_for_next_spawn, player_id"""
    record_op('player_save_picked_up_items_for_next_spawn', *args)

def player_get_value_of_original_items(*args) -> None:
    """player_get_value_of_original_items, destination, player_id"""
    record_op('player_get_value_of_original_items', *args)

def player_item_slot_is_picked_up(*args) -> None:
    """player_item_slot_is_picked_up, player_id, item_slot_no"""
    record_op('player_item_slot_is_picked_up', *args)

def kick_player(*args) -> None:
    """kick_player, player_id"""
    record_op('kick_player', *args)

def ban_player(*args) -> None:
    """ban_player, player_id, value, player_id"""
    record_op('ban_player', *args)

def save_ban_info_of_player(*args) -> None:
    """save_ban_info_of_player, player_id"""
    record_op('save_ban_info_of_player', *args)

def ban_player_using_saved_ban_info(*args) -> None:
    """ban_player_using_saved_ban_info"""
    record_op('ban_player_using_saved_ban_info', *args)

def start_multiplayer_mission(*args) -> None:
    """start_multiplayer_mission, mission_template_id, scene_id, started_manually"""
    record_op('start_multiplayer_mission', *args)

def server_add_message_to_log(*args) -> None:
    """server_add_message_to_log, string_id"""
    record_op('server_add_message_to_log', *args)

def server_get_renaming_server_allowed(*args) -> None:
    """server_get_renaming_server_allowed, destination"""
    record_op('server_get_renaming_server_allowed', *args)

def server_get_changing_game_type_allowed(*args) -> None:
    """server_get_changing_game_type_allowed, destination"""
    record_op('server_get_changing_game_type_allowed', *args)

def server_set_anti_cheat(*args) -> None:
    """server_set_anti_cheat, value"""
    record_op('server_set_anti_cheat', *args)

def server_get_combat_speed(*args) -> None:
    """server_get_combat_speed, destination"""
    record_op('server_get_combat_speed', *args)

def server_set_combat_speed(*args) -> None:
    """server_set_combat_speed, value"""
    record_op('server_set_combat_speed', *args)

def server_get_friendly_fire(*args) -> None:
    """server_get_friendly_fire, destination"""
    record_op('server_get_friendly_fire', *args)

def server_set_friendly_fire(*args) -> None:
    """server_set_friendly_fire, value"""
    record_op('server_set_friendly_fire', *args)

def server_get_control_block_dir(*args) -> None:
    """server_get_control_block_dir, destination"""
    record_op('server_get_control_block_dir', *args)

def server_set_control_block_dir(*args) -> None:
    """server_set_control_block_dir, value"""
    record_op('server_set_control_block_dir', *args)

def server_set_password(*args) -> None:
    """server_set_password, string_id"""
    record_op('server_set_password', *args)

def server_get_add_to_game_servers_list(*args) -> None:
    """server_get_add_to_game_servers_list, destination"""
    record_op('server_get_add_to_game_servers_list', *args)

def server_set_add_to_game_servers_list(*args) -> None:
    """server_set_add_to_game_servers_list, value"""
    record_op('server_set_add_to_game_servers_list', *args)

def server_get_ghost_mode(*args) -> None:
    """server_get_ghost_mode, destination"""
    record_op('server_get_ghost_mode', *args)

def server_set_ghost_mode(*args) -> None:
    """server_set_ghost_mode, value"""
    record_op('server_set_ghost_mode', *args)

def server_set_name(*args) -> None:
    """server_set_name, string_id"""
    record_op('server_set_name', *args)

def server_get_max_num_players(*args) -> None:
    """server_get_max_num_players, destination"""
    record_op('server_get_max_num_players', *args)

def server_set_max_num_players(*args) -> None:
    """server_set_max_num_players, max_players, [max_private_players]"""
    record_op('server_set_max_num_players', *args)

def server_set_welcome_message(*args) -> None:
    """server_set_welcome_message, string_id"""
    record_op('server_set_welcome_message', *args)

def server_get_melee_friendly_fire(*args) -> None:
    """server_get_melee_friendly_fire, destination"""
    record_op('server_get_melee_friendly_fire', *args)

def server_set_melee_friendly_fire(*args) -> None:
    """server_set_melee_friendly_fire, value"""
    record_op('server_set_melee_friendly_fire', *args)

def server_get_friendly_fire_damage_self_ratio(*args) -> None:
    """server_get_friendly_fire_damage_self_ratio, destination"""
    record_op('server_get_friendly_fire_damage_self_ratio', *args)

def server_set_friendly_fire_damage_self_ratio(*args) -> None:
    """server_set_friendly_fire_damage_self_ratio, value"""
    record_op('server_set_friendly_fire_damage_self_ratio', *args)

def server_get_friendly_fire_damage_friend_ratio(*args) -> None:
    """server_get_friendly_fire_damage_friend_ratio, destination"""
    record_op('server_get_friendly_fire_damage_friend_ratio', *args)

def server_set_friendly_fire_damage_friend_ratio(*args) -> None:
    """server_set_friendly_fire_damage_friend_ratio, value"""
    record_op('server_set_friendly_fire_damage_friend_ratio', *args)

def server_get_anti_cheat(*args) -> None:
    """server_get_anti_cheat, destination"""
    record_op('server_get_anti_cheat', *args)

def troop_set_slot(*args) -> None:
    """troop_set_slot, troop_id, slot_no, value"""
    record_op('troop_set_slot', *args)

def party_set_slot(*args) -> None:
    """party_set_slot, party_id, slot_no, value"""
    record_op('party_set_slot', *args)

def faction_set_slot(*args) -> None:
    """faction_set_slot, faction_id, slot_no, value"""
    record_op('faction_set_slot', *args)

def scene_set_slot(*args) -> None:
    """scene_set_slot, scene_id, slot_no, value"""
    record_op('scene_set_slot', *args)

def party_template_set_slot(*args) -> None:
    """party_template_set_slot, party_template_id, slot_no, value"""
    record_op('party_template_set_slot', *args)

def agent_set_slot(*args) -> None:
    """agent_set_slot, agent_id, slot_no, value"""
    record_op('agent_set_slot', *args)

def quest_set_slot(*args) -> None:
    """quest_set_slot, quest_id, slot_no, value"""
    record_op('quest_set_slot', *args)

def item_set_slot(*args) -> None:
    """item_set_slot, item_id, slot_no, value"""
    record_op('item_set_slot', *args)

def player_set_slot(*args) -> None:
    """player_set_slot, player_id, slot_no, value"""
    record_op('player_set_slot', *args)

def team_set_slot(*args) -> None:
    """team_set_slot, team_id, slot_no, value"""
    record_op('team_set_slot', *args)

def scene_prop_set_slot(*args) -> None:
    """scene_prop_set_slot, scene_prop_instance_id, slot_no, value"""
    record_op('scene_prop_set_slot', *args)

def troop_get_slot(*args) -> None:
    """troop_get_slot, destination, troop_id, slot_no"""
    record_op('troop_get_slot', *args)

def party_get_slot(*args) -> None:
    """party_get_slot, destination, party_id, slot_no"""
    record_op('party_get_slot', *args)

def faction_get_slot(*args) -> None:
    """faction_get_slot, destination, faction_id, slot_no"""
    record_op('faction_get_slot', *args)

def scene_get_slot(*args) -> None:
    """scene_get_slot, destination, scene_id, slot_no"""
    record_op('scene_get_slot', *args)

def party_template_get_slot(*args) -> None:
    """party_template_get_slot, destination, party_template_id, slot_no"""
    record_op('party_template_get_slot', *args)

def agent_get_slot(*args) -> None:
    """agent_get_slot, destination, agent_id, slot_no"""
    record_op('agent_get_slot', *args)

def quest_get_slot(*args) -> None:
    """quest_get_slot, destination, quest_id, slot_no"""
    record_op('quest_get_slot', *args)

def item_get_slot(*args) -> None:
    """item_get_slot, destination, item_id, slot_no"""
    record_op('item_get_slot', *args)

def player_get_slot(*args) -> None:
    """player_get_slot, destination, player_id, slot_no"""
    record_op('player_get_slot', *args)

def team_get_slot(*args) -> None:
    """team_get_slot, destination, player_id, slot_no"""
    record_op('team_get_slot', *args)

def scene_prop_get_slot(*args) -> None:
    """scene_prop_get_slot, destination, scene_prop_instance_id, slot_no"""
    record_op('scene_prop_get_slot', *args)

def troop_slot_eq(*args) -> None:
    """troop_slot_eq, troop_id, slot_no, value"""
    record_op('troop_slot_eq', *args)

def party_slot_eq(*args) -> None:
    """party_slot_eq, party_id, slot_no, value"""
    record_op('party_slot_eq', *args)

def faction_slot_eq(*args) -> None:
    """faction_slot_eq, faction_id, slot_no, value"""
    record_op('faction_slot_eq', *args)

def scene_slot_eq(*args) -> None:
    """scene_slot_eq, scene_id, slot_no, value"""
    record_op('scene_slot_eq', *args)

def party_template_slot_eq(*args) -> None:
    """party_template_slot_eq, party_template_id, slot_no, value"""
    record_op('party_template_slot_eq', *args)

def agent_slot_eq(*args) -> None:
    """agent_slot_eq, agent_id, slot_no, value"""
    record_op('agent_slot_eq', *args)

def quest_slot_eq(*args) -> None:
    """quest_slot_eq, quest_id, slot_no, value"""
    record_op('quest_slot_eq', *args)

def item_slot_eq(*args) -> None:
    """item_slot_eq, item_id, slot_no, value"""
    record_op('item_slot_eq', *args)

def player_slot_eq(*args) -> None:
    """player_slot_eq, player_id, slot_no, value"""
    record_op('player_slot_eq', *args)

def team_slot_eq(*args) -> None:
    """team_slot_eq, team_id, slot_no, value"""
    record_op('team_slot_eq', *args)

def scene_prop_slot_eq(*args) -> None:
    """scene_prop_slot_eq, scene_prop_instance_id, slot_no, value"""
    record_op('scene_prop_slot_eq', *args)

def troop_slot_ge(*args) -> None:
    """troop_slot_ge, troop_id, slot_no, value"""
    record_op('troop_slot_ge', *args)

def party_slot_ge(*args) -> None:
    """party_slot_ge, party_id, slot_no, value"""
    record_op('party_slot_ge', *args)

def faction_slot_ge(*args) -> None:
    """faction_slot_ge, faction_id, slot_no, value"""
    record_op('faction_slot_ge', *args)

def scene_slot_ge(*args) -> None:
    """scene_slot_ge, scene_id, slot_no, value"""
    record_op('scene_slot_ge', *args)

def party_template_slot_ge(*args) -> None:
    """party_template_slot_ge, party_template_id, slot_no, value"""
    record_op('party_template_slot_ge', *args)

def agent_slot_ge(*args) -> None:
    """agent_slot_ge, agent_id, slot_no, value"""
    record_op('agent_slot_ge', *args)

def quest_slot_ge(*args) -> None:
    """quest_slot_ge, quest_id, slot_no, value"""
    record_op('quest_slot_ge', *args)

def item_slot_ge(*args) -> None:
    """item_slot_ge, item_id, slot_no, value"""
    record_op('item_slot_ge', *args)

def player_slot_ge(*args) -> None:
    """player_slot_ge, player_id, slot_no, value"""
    record_op('player_slot_ge', *args)

def team_slot_ge(*args) -> None:
    """team_slot_ge, team_id, slot_no, value"""
    record_op('team_slot_ge', *args)

def scene_prop_slot_ge(*args) -> None:
    """scene_prop_slot_ge, scene_prop_instance_id, slot_no, value"""
    record_op('scene_prop_slot_ge', *args)

def play_sound_at_position(*args) -> None:
    """play_sound_at_position, sound_id, position, [options]"""
    record_op('play_sound_at_position', *args)

def play_sound(*args) -> None:
    """play_sound, sound_id, [options]"""
    record_op('play_sound', *args)

def play_track(*args) -> None:
    """play_track, track_id, [options]"""
    record_op('play_track', *args)

def play_cue_track(*args) -> None:
    """play_cue_track, track_id"""
    record_op('play_cue_track', *args)

def music_set_situation(*args) -> None:
    """music_set_situation, situation_type"""
    record_op('music_set_situation', *args)

def music_set_culture(*args) -> None:
    """music_set_culture, culture_type"""
    record_op('music_set_culture', *args)

def stop_all_sounds(*args) -> None:
    """stop_all_sounds, [options]"""
    record_op('stop_all_sounds', *args)

def store_last_sound_channel(*args) -> None:
    """store_last_sound_channel, destination"""
    record_op('store_last_sound_channel', *args)

def stop_sound_channel(*args) -> None:
    """stop_sound_channel, sound_channel_no"""
    record_op('stop_sound_channel', *args)

def copy_position(*args) -> None:
    """copy_position, position_target, position_source"""
    record_op('copy_position', *args)

def init_position(*args) -> None:
    """init_position, position"""
    record_op('init_position', *args)

def get_trigger_object_position(*args) -> None:
    """get_trigger_object_position, position"""
    record_op('get_trigger_object_position', *args)

def get_angle_between_positions(*args) -> None:
    """get_angle_between_positions, destination_fixed_point, position_no_1, position_no_2"""
    record_op('get_angle_between_positions', *args)

def position_has_line_of_sight_to_position(*args) -> None:
    """position_has_line_of_sight_to_position, position_no_1, position_no_2"""
    record_op('position_has_line_of_sight_to_position', *args)

def get_distance_between_positions(*args) -> None:
    """get_distance_between_positions, destination, position_no_1, position_no_2"""
    record_op('get_distance_between_positions', *args)

def get_distance_between_positions_in_meters(*args) -> None:
    """get_distance_between_positions_in_meters, destination, position_no_1, position_no_2"""
    record_op('get_distance_between_positions_in_meters', *args)

def get_sq_distance_between_positions(*args) -> None:
    """get_sq_distance_between_positions, destination, position_no_1, position_no_2"""
    record_op('get_sq_distance_between_positions', *args)

def get_sq_distance_between_positions_in_meters(*args) -> None:
    """get_sq_distance_between_positions_in_meters, destination, position_no_1, position_no_2"""
    record_op('get_sq_distance_between_positions_in_meters', *args)

def position_is_behind_position(*args) -> None:
    """position_is_behind_position, position_base, position_to_check"""
    record_op('position_is_behind_position', *args)

def get_sq_distance_between_position_heights(*args) -> None:
    """get_sq_distance_between_position_heights, destination, position_no_1, position_no_2"""
    record_op('get_sq_distance_between_position_heights', *args)

def position_transform_position_to_parent(*args) -> None:
    """position_transform_position_to_parent, position_dest, position_anchor, position_relative_to_anchor"""
    record_op('position_transform_position_to_parent', *args)

def position_transform_position_to_local(*args) -> None:
    """position_transform_position_to_local, position_dest, position_anchor, position_source"""
    record_op('position_transform_position_to_local', *args)

def position_copy_rotation(*args) -> None:
    """position_copy_rotation, position_target, position_source"""
    record_op('position_copy_rotation', *args)

def position_copy_origin(*args) -> None:
    """position_copy_origin, position_target, position_source"""
    record_op('position_copy_origin', *args)

def position_move_x(*args) -> None:
    """position_move_x, position, movement, [value]"""
    record_op('position_move_x', *args)

def position_move_y(*args) -> None:
    """position_move_y, position, movement,[value]"""
    record_op('position_move_y', *args)

def position_move_z(*args) -> None:
    """position_move_z, position, movement,[value]"""
    record_op('position_move_z', *args)

def position_rotate_x(*args) -> None:
    """position_rotate_x, position_register, angle, [use_global_axis]"""
    record_op('position_rotate_x', *args)

def position_rotate_y(*args) -> None:
    """position_rotate_y, position_register, angle, [use_global_axis]"""
    record_op('position_rotate_y', *args)

def position_rotate_z(*args) -> None:
    """position_rotate_z, position_register, angle, [use_global_axis]"""
    record_op('position_rotate_z', *args)

def position_get_x(*args) -> None:
    """position_get_x, destination_fixed_point, position"""
    record_op('position_get_x', *args)

def position_get_y(*args) -> None:
    """position_get_y, destination_fixed_point, position"""
    record_op('position_get_y', *args)

def position_get_z(*args) -> None:
    """position_get_z, destination_fixed_point, position"""
    record_op('position_get_z', *args)

def position_set_x(*args) -> None:
    """position_set_x, position, value_fixed_point"""
    record_op('position_set_x', *args)

def position_set_y(*args) -> None:
    """position_set_y, position, value_fixed_point"""
    record_op('position_set_y', *args)

def position_set_z(*args) -> None:
    """position_set_z, position, value_fixed_point"""
    record_op('position_set_z', *args)

def position_rotate_z_floating(*args) -> None:
    """position_rotate_z_floating, position_register, angle_fixed_point, [use_global_axis]"""
    record_op('position_rotate_z_floating', *args)

def position_get_scale_x(*args) -> None:
    """position_get_scale_x, destination_fixed_point, position"""
    record_op('position_get_scale_x', *args)

def position_get_scale_y(*args) -> None:
    """position_get_scale_y, destination_fixed_point, position"""
    record_op('position_get_scale_y', *args)

def position_get_scale_z(*args) -> None:
    """position_get_scale_z, destination_fixed_point, position"""
    record_op('position_get_scale_z', *args)

def position_rotate_x_floating(*args) -> None:
    """position_rotate_x_floating, position_register, angle_fixed_point, [use_global_axis]"""
    record_op('position_rotate_x_floating', *args)

def position_rotate_y_floating(*args) -> None:
    """position_rotate_y_floating, position_register, angle_fixed_point, [use_global_axis]"""
    record_op('position_rotate_y_floating', *args)

def position_get_rotation_around_z(*args) -> None:
    """position_get_rotation_around_z, destination, position"""
    record_op('position_get_rotation_around_z', *args)

def position_normalize_origin(*args) -> None:
    """position_normalize_origin, destination_fixed_point, position"""
    record_op('position_normalize_origin', *args)

def position_get_rotation_around_x(*args) -> None:
    """position_get_rotation_around_x, destination, position"""
    record_op('position_get_rotation_around_x', *args)

def position_get_rotation_around_y(*args) -> None:
    """position_get_rotation_around_y, destination, position"""
    record_op('position_get_rotation_around_y', *args)

def position_set_scale_x(*args) -> None:
    """position_set_scale_x, position, value_fixed_point"""
    record_op('position_set_scale_x', *args)

def position_set_scale_y(*args) -> None:
    """position_set_scale_y, position, value_fixed_point"""
    record_op('position_set_scale_y', *args)

def position_set_scale_z(*args) -> None:
    """position_set_scale_z, position, value_fixed_point"""
    record_op('position_set_scale_z', *args)

def position_get_screen_projection(*args) -> None:
    """position_get_screen_projection, position_screen, position_world"""
    record_op('position_get_screen_projection', *args)

def mouse_get_world_projection(*args) -> None:
    """mouse_get_world_projection, position_no_1, position_no_2"""
    record_op('mouse_get_world_projection', *args)

def position_set_z_to_ground_level(*args) -> None:
    """position_set_z_to_ground_level, position"""
    record_op('position_set_z_to_ground_level', *args)

def position_get_distance_to_terrain(*args) -> None:
    """position_get_distance_to_terrain, destination_fixed_point, position"""
    record_op('position_get_distance_to_terrain', *args)

def position_get_distance_to_ground_level(*args) -> None:
    """position_get_distance_to_ground_level, destination_fixed_point, position"""
    record_op('position_get_distance_to_ground_level', *args)

def start_presentation(*args) -> None:
    """start_presentation, presentation_id"""
    record_op('start_presentation', *args)

def start_background_presentation(*args) -> None:
    """start_background_presentation, presentation_id"""
    record_op('start_background_presentation', *args)

def presentation_set_duration(*args) -> None:
    """presentation_set_duration, duration-in-1/100-seconds, [presentation_id]"""
    record_op('presentation_set_duration', *args)

def is_presentation_active(*args) -> None:
    """is_presentation_active, presentation_id"""
    record_op('is_presentation_active', *args)

def create_text_overlay(*args) -> None:
    """create_text_overlay, destination, string_id"""
    record_op('create_text_overlay', *args)

def create_mesh_overlay(*args) -> None:
    """create_mesh_overlay, destination, mesh_id"""
    record_op('create_mesh_overlay', *args)

def create_button_overlay(*args) -> None:
    """create_button_overlay, destination, string_id"""
    record_op('create_button_overlay', *args)

def create_image_button_overlay(*args) -> None:
    """create_image_button_overlay, destination, mesh_id, mesh_id"""
    record_op('create_image_button_overlay', *args)

def create_slider_overlay(*args) -> None:
    """create_slider_overlay, destination, min_value, max_value"""
    record_op('create_slider_overlay', *args)

def create_progress_overlay(*args) -> None:
    """create_progress_overlay, destination, min_value, max_value"""
    record_op('create_progress_overlay', *args)

def create_combo_button_overlay(*args) -> None:
    """create_combo_button_overlay, destination"""
    record_op('create_combo_button_overlay', *args)

def create_text_box_overlay(*args) -> None:
    """create_text_box_overlay, destination"""
    record_op('create_text_box_overlay', *args)

def create_check_box_overlay(*args) -> None:
    """create_check_box_overlay, destination, checkbox_off_mesh, checkbox_on_mesh"""
    record_op('create_check_box_overlay', *args)

def create_simple_text_box_overlay(*args) -> None:
    """create_simple_text_box_overlay, destination"""
    record_op('create_simple_text_box_overlay', *args)

def overlay_set_text(*args) -> None:
    """overlay_set_text, overlay_id, string_id"""
    record_op('overlay_set_text', *args)

def overlay_set_color(*args) -> None:
    """overlay_set_color, overlay_id, color"""
    record_op('overlay_set_color', *args)

def overlay_set_alpha(*args) -> None:
    """overlay_set_alpha, overlay_id, alpha"""
    record_op('overlay_set_alpha', *args)

def overlay_set_hilight_color(*args) -> None:
    """overlay_set_hilight_color, overlay_id, color"""
    record_op('overlay_set_hilight_color', *args)

def overlay_set_hilight_alpha(*args) -> None:
    """overlay_set_hilight_alpha, overlay_id, alpha"""
    record_op('overlay_set_hilight_alpha', *args)

def overlay_set_size(*args) -> None:
    """overlay_set_size, overlay_id, position"""
    record_op('overlay_set_size', *args)

def overlay_set_position(*args) -> None:
    """overlay_set_position, overlay_id, position"""
    record_op('overlay_set_position', *args)

def overlay_set_val(*args) -> None:
    """overlay_set_val, overlay_id, value"""
    record_op('overlay_set_val', *args)

def overlay_set_boundaries(*args) -> None:
    """overlay_set_boundaries, overlay_id, min_value, max_value"""
    record_op('overlay_set_boundaries', *args)

def overlay_set_area_size(*args) -> None:
    """overlay_set_area_size, overlay_id, position"""
    record_op('overlay_set_area_size', *args)

def overlay_set_mesh_rotation(*args) -> None:
    """overlay_set_mesh_rotation, overlay_id, position"""
    record_op('overlay_set_mesh_rotation', *args)

def overlay_add_item(*args) -> None:
    """overlay_add_item, overlay_id, string_id"""
    record_op('overlay_add_item', *args)

def overlay_animate_to_color(*args) -> None:
    """overlay_animate_to_color, overlay_id, duration-in-1/1000-seconds, color"""
    record_op('overlay_animate_to_color', *args)

def overlay_animate_to_alpha(*args) -> None:
    """overlay_animate_to_alpha, overlay_id, duration-in-1/1000-seconds, color"""
    record_op('overlay_animate_to_alpha', *args)

def overlay_animate_to_highlight_color(*args) -> None:
    """overlay_animate_to_highlight_color, overlay_id, duration-in-1/1000-seconds, color"""
    record_op('overlay_animate_to_highlight_color', *args)

def overlay_animate_to_highlight_alpha(*args) -> None:
    """overlay_animate_to_highlight_alpha, overlay_id, duration-in-1/1000-seconds, color"""
    record_op('overlay_animate_to_highlight_alpha', *args)

def overlay_animate_to_size(*args) -> None:
    """overlay_animate_to_size, overlay_id, duration-in-1/1000-seconds, position"""
    record_op('overlay_animate_to_size', *args)

def overlay_animate_to_position(*args) -> None:
    """overlay_animate_to_position, overlay_id, duration-in-1/1000-seconds, position"""
    record_op('overlay_animate_to_position', *args)

def create_image_button_overlay_with_tableau_material(*args) -> None:
    """create_image_button_overlay_with_tableau_material, destination, mesh_id, tableau_material_id, value"""
    record_op('create_image_button_overlay_with_tableau_material', *args)

def create_mesh_overlay_with_tableau_material(*args) -> None:
    """create_mesh_overlay_with_tableau_material, destination, mesh_id, tableau_material_id, value"""
    record_op('create_mesh_overlay_with_tableau_material', *args)

def create_game_button_overlay(*args) -> None:
    """create_game_button_overlay, destination, string_id"""
    record_op('create_game_button_overlay', *args)

def create_in_game_button_overlay(*args) -> None:
    """create_in_game_button_overlay, destination, string_id"""
    record_op('create_in_game_button_overlay', *args)

def create_number_box_overlay(*args) -> None:
    """create_number_box_overlay, destination, min_value, max_value"""
    record_op('create_number_box_overlay', *args)

def create_listbox_overlay(*args) -> None:
    """create_list_box_overlay, destination"""
    record_op('create_listbox_overlay', *args)

def create_mesh_overlay_with_item_id(*args) -> None:
    """create_mesh_overlay_with_item_id, destination, item_id"""
    record_op('create_mesh_overlay_with_item_id', *args)

def set_container_overlay(*args) -> None:
    """set_container_overlay, overlay_id"""
    record_op('set_container_overlay', *args)

def overlay_get_position(*args) -> None:
    """overlay_get_position, position, overlay_id"""
    record_op('overlay_get_position', *args)

def overlay_set_display(*args) -> None:
    """overlay_set_display, overlay_id, value"""
    record_op('overlay_set_display', *args)

def create_combo_label_overlay(*args) -> None:
    """create_combo_label_overlay, destination"""
    record_op('create_combo_label_overlay', *args)

def overlay_obtain_focus(*args) -> None:
    """overlay_obtain_focus, overlay_id"""
    record_op('overlay_obtain_focus', *args)

def overlay_set_tooltip(*args) -> None:
    """overlay_set_tooltip, overlay_id, string_id"""
    record_op('overlay_set_tooltip', *args)

def overlay_set_container_overlay(*args) -> None:
    """overlay_set_container_overlay, overlay_id, container_overlay_id"""
    record_op('overlay_set_container_overlay', *args)

def overlay_set_additional_render_height(*args) -> None:
    """overlay_set_additional_render_height, overlay_id, height_adder"""
    record_op('overlay_set_additional_render_height', *args)

def overlay_set_material(*args) -> None:
    """overlay_set_material, overlay_id, string_no"""
    record_op('overlay_set_material', *args)

def show_object_details_overlay(*args) -> None:
    """show_object_details_overlay, value"""
    record_op('show_object_details_overlay', *args)

def show_item_details(*args) -> None:
    """show_item_details, item_id, position, price_multiplier_percentile"""
    record_op('show_item_details', *args)

def close_item_details(*args) -> None:
    """close_item_details"""
    record_op('close_item_details', *args)

def show_item_details_with_modifier(*args) -> None:
    """show_item_details_with_modifier, item_id, item_modifier, position, price_multiplier_percentile"""
    record_op('show_item_details_with_modifier', *args)

def context_menu_add_item(*args) -> None:
    """context_menu_add_item, string_id, value"""
    record_op('context_menu_add_item', *args)

def auto_save(*args) -> None:
    """auto_save"""
    record_op('auto_save', *args)

def allow_ironman(*args) -> None:
    """allow_ironman, value"""
    record_op('allow_ironman', *args)

def get_average_game_difficulty(*args) -> None:
    """get_average_game_difficulty, destination"""
    record_op('get_average_game_difficulty', *args)

def get_level_boundary(*args) -> None:
    """get_level_boundary, destination, level_no"""
    record_op('get_level_boundary', *args)

def all_enemies_defeated(*args) -> None:
    """all_enemies_defeated, [time-value]"""
    record_op('all_enemies_defeated', *args)

def is_vanilla_warband(*args) -> None:
    """is_vanilla_warband"""
    record_op('is_vanilla_warband', *args)

def num_active_teams_le(*args) -> None:
    """num_active_teams_le, value"""
    record_op('num_active_teams_le', *args)

def main_hero_fallen(*args) -> None:
    """main_hero_fallen"""
    record_op('main_hero_fallen', *args)

def finish_party_battle_mode(*args) -> None:
    """finish_party_battle_mode"""
    record_op('finish_party_battle_mode', *args)

def set_party_battle_mode(*args) -> None:
    """set_party_battle_mode"""
    record_op('set_party_battle_mode', *args)

def set_camera_follow_party(*args) -> None:
    """set_camera_follow_party, party_no, [instant]"""
    record_op('set_camera_follow_party', *args)

def start_map_conversation(*args) -> None:
    """start_map_conversation, troop_id, [troop_dna], [set_dialog_state], [dialog_state], [from_presentation]"""
    record_op('start_map_conversation', *args)

def rest_for_hours(*args) -> None:
    """rest_for_hours, rest_time_in_hours, [time_speed_multiplier], [remain_attackable]"""
    record_op('rest_for_hours', *args)

def rest_for_hours_interactive(*args) -> None:
    """rest_for_hours_interactive, rest_time_in_hours, [time_speed_multiplier], [remain_attackable]"""
    record_op('rest_for_hours_interactive', *args)

def add_xp_to_troop(*args) -> None:
    """add_xp_to_troop, value, [troop_id]"""
    record_op('add_xp_to_troop', *args)

def add_gold_as_xp(*args) -> None:
    """add_gold_as_xp, value, [troop_id]"""
    record_op('add_gold_as_xp', *args)

def add_xp_as_reward(*args) -> None:
    """add_xp_as_reward, value"""
    record_op('add_xp_as_reward', *args)

def add_gold_to_party(*args) -> None:
    """add_gold_to_party, value, party_id"""
    record_op('add_gold_to_party', *args)

def set_party_creation_random_limits(*args) -> None:
    """set_party_creation_random_limits, min_value, max_value"""
    record_op('set_party_creation_random_limits', *args)

def add_info_page_note_tableau_mesh(*args) -> None:
    """add_info_page_note_tableau_mesh, info_page_id, tableau_material_id"""
    record_op('add_info_page_note_tableau_mesh', *args)

def add_info_page_note_from_dialog(*args) -> None:
    """add_info_page_note_from_dialog, info_page_id, note_slot_no, expires_with_time"""
    record_op('add_info_page_note_from_dialog', *args)

def add_info_page_note_from_sreg(*args) -> None:
    """add_info_page_note_from_sreg, info_page_id, note_slot_no, string_id, expires_with_time"""
    record_op('add_info_page_note_from_sreg', *args)

def troop_set_note_available(*args) -> None:
    """troop_set_note_available, troop_id, value"""
    record_op('troop_set_note_available', *args)

def faction_set_note_available(*args) -> None:
    """faction_set_note_available, faction_id, value"""
    record_op('faction_set_note_available', *args)

def party_set_note_available(*args) -> None:
    """party_set_note_available, party_id, value"""
    record_op('party_set_note_available', *args)

def quest_set_note_available(*args) -> None:
    """quest_set_note_available, quest_id, value"""
    record_op('quest_set_note_available', *args)

def spawn_around_party(*args) -> None:
    """spawn_around_party, party_id, party_template_id"""
    record_op('spawn_around_party', *args)

def set_spawn_radius(*args) -> None:
    """set_spawn_radius, value"""
    record_op('set_spawn_radius', *args)

def display_debug_message(*args) -> None:
    """display_debug_message, string_id, [hex_colour_code]"""
    record_op('display_debug_message', *args)

def display_log_message(*args) -> None:
    """display_log_message, string_id, [hex_colour_code]"""
    record_op('display_log_message', *args)

def display_message(*args) -> None:
    """display_message, string_id,[hex_colour_code]"""
    record_op('display_message', *args)

def set_show_messages(*args) -> None:
    """set_show_messages, value"""
    record_op('set_show_messages', *args)

def add_troop_note_tableau_mesh(*args) -> None:
    """add_troop_note_tableau_mesh, troop_id, tableau_material_id"""
    record_op('add_troop_note_tableau_mesh', *args)

def add_faction_note_tableau_mesh(*args) -> None:
    """add_faction_note_tableau_mesh, faction_id, tableau_material_id"""
    record_op('add_faction_note_tableau_mesh', *args)

def add_party_note_tableau_mesh(*args) -> None:
    """add_party_note_tableau_mesh, party_id, tableau_material_id"""
    record_op('add_party_note_tableau_mesh', *args)

def add_quest_note_tableau_mesh(*args) -> None:
    """add_quest_note_tableau_mesh, quest_id, tableau_material_id"""
    record_op('add_quest_note_tableau_mesh', *args)

def add_quest_note_from_dialog(*args) -> None:
    """add_quest_note_from_dialog, quest_id, note_slot_no, expires_with_time"""
    record_op('add_quest_note_from_dialog', *args)

def add_quest_note_from_sreg(*args) -> None:
    """add_quest_note_from_sreg, quest_id, note_slot_no, string_id, expires_with_time"""
    record_op('add_quest_note_from_sreg', *args)

def add_troop_note_from_dialog(*args) -> None:
    """add_troop_note_from_dialog, troop_id, note_slot_no, expires_with_time"""
    record_op('add_troop_note_from_dialog', *args)

def add_faction_note_from_dialog(*args) -> None:
    """add_faction_note_from_dialog, faction_id, note_slot_no, expires_with_time"""
    record_op('add_faction_note_from_dialog', *args)

def add_party_note_from_dialog(*args) -> None:
    """add_party_note_from_dialog, party_id, note_slot_no, expires_with_time"""
    record_op('add_party_note_from_dialog', *args)

def add_troop_note_from_sreg(*args) -> None:
    """add_troop_note_from_sreg, troop_id, note_slot_no, string_id, expires_with_time"""
    record_op('add_troop_note_from_sreg', *args)

def add_faction_note_from_sreg(*args) -> None:
    """add_faction_note_from_sreg, faction_id, note_slot_no, string_id, expires_with_time"""
    record_op('add_faction_note_from_sreg', *args)

def add_party_note_from_sreg(*args) -> None:
    """add_party_note_from_sreg, party_id, note_slot_no, string_id, expires_with_time"""
    record_op('add_party_note_from_sreg', *args)

def dialog_box(*args) -> None:
    """dialog_box, text_string_id, [title_string_id]"""
    record_op('dialog_box', *args)

def question_box(*args) -> None:
    """question_box, string_id, [yes_string_id], [no_string_id]"""
    record_op('question_box', *args)

def tutorial_message(*args) -> None:
    """tutorial_message, string_id, [color], [auto_close_time]"""
    record_op('tutorial_message', *args)

def tutorial_message_set_position(*args) -> None:
    """tutorial_message_set_position, position_x, position_y"""
    record_op('tutorial_message_set_position', *args)

def tutorial_message_set_size(*args) -> None:
    """tutorial_message_set_size, size_x, size_y"""
    record_op('tutorial_message_set_size', *args)

def tutorial_message_set_center_justify(*args) -> None:
    """tutorial_message_set_center_justify, value"""
    record_op('tutorial_message_set_center_justify', *args)

def tutorial_message_set_background(*args) -> None:
    """tutorial_message_set_background, value"""
    record_op('tutorial_message_set_background', *args)

def set_tooltip_text(*args) -> None:
    """set_tooltip_text, string_id"""
    record_op('set_tooltip_text', *args)

def reset_price_rates(*args) -> None:
    """reset_price_rates"""
    record_op('reset_price_rates', *args)

def set_price_rate_for_item(*args) -> None:
    """set_price_rate_for_item, item_id, value_percentage"""
    record_op('set_price_rate_for_item', *args)

def set_price_rate_for_item_type(*args) -> None:
    """set_price_rate_for_item_type, item_type_id, value_percentage"""
    record_op('set_price_rate_for_item_type', *args)

def party_join(*args) -> None:
    """party_join"""
    record_op('party_join', *args)

def party_join_as_prisoner(*args) -> None:
    """party_join_as_prisoner"""
    record_op('party_join_as_prisoner', *args)

def troop_join(*args) -> None:
    """troop_join, troop_id"""
    record_op('troop_join', *args)

def troop_join_as_prisoner(*args) -> None:
    """troop_join_as_prisoner, troop_id"""
    record_op('troop_join_as_prisoner', *args)

def remove_member_from_party(*args) -> None:
    """remove_member_from_party, troop_id, [party_id]"""
    record_op('remove_member_from_party', *args)

def remove_regular_prisoners(*args) -> None:
    """remove_regular_prisoners, party_id"""
    record_op('remove_regular_prisoners', *args)

def remove_troops_from_companions(*args) -> None:
    """remove_troops_from_companions, troop_id, value"""
    record_op('remove_troops_from_companions', *args)

def remove_troops_from_prisoners(*args) -> None:
    """remove_troops_from_prisoners, troop_id, value"""
    record_op('remove_troops_from_prisoners', *args)

def heal_party(*args) -> None:
    """heal_party, party_id"""
    record_op('heal_party', *args)

def disable_party(*args) -> None:
    """disable_party, party_id"""
    record_op('disable_party', *args)

def enable_party(*args) -> None:
    """enable_party, party_id"""
    record_op('enable_party', *args)

def remove_party(*args) -> None:
    """remove_party, party_id"""
    record_op('remove_party', *args)

def add_companion_party(*args) -> None:
    """add_companion_party, troop_id_hero"""
    record_op('add_companion_party', *args)

def add_troop_to_site(*args) -> None:
    """add_troop_to_site, troop_id, scene_id, entry_no"""
    record_op('add_troop_to_site', *args)

def remove_troop_from_site(*args) -> None:
    """remove_troop_from_site, troop_id, scene_id"""
    record_op('remove_troop_from_site', *args)

def modify_visitors_at_site(*args) -> None:
    """modify_visitors_at_site, scene_id"""
    record_op('modify_visitors_at_site', *args)

def reset_visitors(*args) -> None:
    """reset_visitors"""
    record_op('reset_visitors', *args)

def set_visitor(*args) -> None:
    """set_visitor, mission_template_spawn_record, troop_id, [dna]"""
    record_op('set_visitor', *args)

def set_visitors(*args) -> None:
    """set_visitors, mission_template_spawn_record, troop_id, number_of_troops"""
    record_op('set_visitors', *args)

def add_visitors_to_current_scene(*args) -> None:
    """add_visitors_to_current_scene, mission_template_spawn_record, troop_id, number_of_troops, team_no, group_no"""
    record_op('add_visitors_to_current_scene', *args)

def scene_set_day_time(*args) -> None:
    """scene_set_day_time, value"""
    record_op('scene_set_day_time', *args)

def set_relation(*args) -> None:
    """set_relation, faction_id_1, faction_id_2, value"""
    record_op('set_relation', *args)

def faction_set_name(*args) -> None:
    """faction_set_name, faction_id, string"""
    record_op('faction_set_name', *args)

def faction_set_color(*args) -> None:
    """faction_set_color, faction_id, color_code"""
    record_op('faction_set_color', *args)

def faction_get_color(*args) -> None:
    """faction_get_color, destination, faction_id"""
    record_op('faction_get_color', *args)

def start_quest(*args) -> None:
    """start_quest, quest_id, giver_troop_id"""
    record_op('start_quest', *args)

def complete_quest(*args) -> None:
    """complete_quest, quest_id"""
    record_op('complete_quest', *args)

def succeed_quest(*args) -> None:
    """succeed_quest, quest_id"""
    record_op('succeed_quest', *args)

def fail_quest(*args) -> None:
    """fail_quest, quest_id"""
    record_op('fail_quest', *args)

def cancel_quest(*args) -> None:
    """cancel_quest, quest_id"""
    record_op('cancel_quest', *args)

def set_quest_progression(*args) -> None:
    """set_quest_progression, quest_id, value"""
    record_op('set_quest_progression', *args)

def conclude_quest(*args) -> None:
    """conclude_quest, quest_id"""
    record_op('conclude_quest', *args)

def setup_quest_text(*args) -> None:
    """setup_quest_text, quest_id"""
    record_op('setup_quest_text', *args)

def setup_quest_giver(*args) -> None:
    """setup_quest_giver, quest_id, string_id"""
    record_op('setup_quest_giver', *args)

def start_encounter(*args) -> None:
    """start_encounter, encountered_party_no, [party_no]"""
    record_op('start_encounter', *args)

def leave_encounter(*args) -> None:
    """leave_encounter"""
    record_op('leave_encounter', *args)

def encounter_attack(*args) -> None:
    """encounter_attack"""
    record_op('encounter_attack', *args)

def select_enemy(*args) -> None:
    """select_enemy, value"""
    record_op('select_enemy', *args)

def set_passage_menu(*args) -> None:
    """set_passage_menu, value"""
    record_op('set_passage_menu', *args)

def auto_set_meta_mission_at_end_commited(*args) -> None:
    """auto_set_meta_mission_at_end_commited"""
    record_op('auto_set_meta_mission_at_end_commited', *args)

def end_current_battle(*args) -> None:
    """end_current_battle"""
    record_op('end_current_battle', *args)

def set_mercenary_source_party(*args) -> None:
    """set_mercenary_source_party, party_id"""
    record_op('set_mercenary_source_party', *args)

def set_merchandise_modifier_quality(*args) -> None:
    """set_merchandise_modifier_quality, value"""
    record_op('set_merchandise_modifier_quality', *args)

def set_merchandise_max_value(*args) -> None:
    """set_merchandise_max_value, value"""
    record_op('set_merchandise_max_value', *args)

def reset_item_probabilities(*args) -> None:
    """reset_item_probabilities, value"""
    record_op('reset_item_probabilities', *args)

def set_item_probability_in_merchandise(*args) -> None:
    """set_item_probability_in_merchandise, item_id, value"""
    record_op('set_item_probability_in_merchandise', *args)

def troop_set_name(*args) -> None:
    """troop_set_name, troop_id, string_no"""
    record_op('troop_set_name', *args)

def troop_set_plural_name(*args) -> None:
    """troop_set_plural_name, troop_id, string_no"""
    record_op('troop_set_plural_name', *args)

def troop_set_face_key_from_current_profile(*args) -> None:
    """troop_set_face_key_from_current_profile, troop_id"""
    record_op('troop_set_face_key_from_current_profile', *args)

def troop_set_type(*args) -> None:
    """troop_set_type, troop_id, skin"""
    record_op('troop_set_type', *args)

def troop_get_type(*args) -> None:
    """troop_get_type, destination, troop_id"""
    record_op('troop_get_type', *args)

def troop_is_hero(*args) -> None:
    """troop_is_hero, troop_id"""
    record_op('troop_is_hero', *args)

def troop_is_wounded(*args) -> None:
    """troop_is_wounded, troop_id"""
    record_op('troop_is_wounded', *args)

def troop_set_auto_equip(*args) -> None:
    """troop_set_auto_equip, troop_id, value"""
    record_op('troop_set_auto_equip', *args)

def troop_ensure_inventory_space(*args) -> None:
    """troop_ensure_inventory_space, troop_id, value"""
    record_op('troop_ensure_inventory_space', *args)

def troop_sort_inventory(*args) -> None:
    """troop_sort_inventory, troop_id"""
    record_op('troop_sort_inventory', *args)

def troop_add_merchandise(*args) -> None:
    """troop_add_merchandise, troop_id, item_type_id, value"""
    record_op('troop_add_merchandise', *args)

def troop_add_merchandise_with_faction(*args) -> None:
    """troop_add_merchandise_with_faction, troop_id, faction_id, item_type_id, value"""
    record_op('troop_add_merchandise_with_faction', *args)

def troop_get_xp(*args) -> None:
    """troop_get_xp, destination, troop_id"""
    record_op('troop_get_xp', *args)

def troop_get_class(*args) -> None:
    """troop_get_class, destination, troop_id"""
    record_op('troop_get_class', *args)

def troop_set_class(*args) -> None:
    """troop_set_class, troop_id, value"""
    record_op('troop_set_class', *args)

def troop_raise_attribute(*args) -> None:
    """troop_raise_attribute, troop_id, attribute_id, value"""
    record_op('troop_raise_attribute', *args)

def troop_raise_skill(*args) -> None:
    """troop_raise_skill, troop_id, skill_id, value"""
    record_op('troop_raise_skill', *args)

def troop_raise_proficiency(*args) -> None:
    """troop_raise_proficiency, troop_id, proficiency_no, value"""
    record_op('troop_raise_proficiency', *args)

def troop_raise_proficiency_linear(*args) -> None:
    """troop_raise_proficiency_linear, troop_id, proficiency_no, value"""
    record_op('troop_raise_proficiency_linear', *args)

def troop_add_proficiency_points(*args) -> None:
    """troop_add_proficiency_points, troop_id, value"""
    record_op('troop_add_proficiency_points', *args)

def troop_add_gold(*args) -> None:
    """troop_add_gold, troop_id, value"""
    record_op('troop_add_gold', *args)

def troop_remove_gold(*args) -> None:
    """troop_remove_gold, troop_id, value"""
    record_op('troop_remove_gold', *args)

def troop_add_item(*args) -> None:
    """troop_add_item, troop_id, item_id, [modifier]"""
    record_op('troop_add_item', *args)

def troop_remove_item(*args) -> None:
    """troop_remove_item, troop_id, item_id"""
    record_op('troop_remove_item', *args)

def troop_clear_inventory(*args) -> None:
    """troop_clear_inventory, troop_id"""
    record_op('troop_clear_inventory', *args)

def troop_equip_items(*args) -> None:
    """troop_equip_items, troop_id"""
    record_op('troop_equip_items', *args)

def troop_inventory_slot_set_item_amount(*args) -> None:
    """troop_inventory_slot_set_item_amount, troop_id, inventory_slot_no, value"""
    record_op('troop_inventory_slot_set_item_amount', *args)

def troop_add_items(*args) -> None:
    """troop_add_items, troop_id, item_id, number"""
    record_op('troop_add_items', *args)

def troop_remove_items(*args) -> None:
    """troop_remove_items, troop_id, item_id, number"""
    record_op('troop_remove_items', *args)

def troop_inventory_slot_get_item_amount(*args) -> None:
    """troop_inventory_slot_get_item_amount, destination, troop_id, inventory_slot_no"""
    record_op('troop_inventory_slot_get_item_amount', *args)

def troop_inventory_slot_get_item_max_amount(*args) -> None:
    """troop_inventory_slot_get_item_max_amount, destination, troop_id, inventory_slot_no"""
    record_op('troop_inventory_slot_get_item_max_amount', *args)

def troop_loot_troop(*args) -> None:
    """troop_loot_troop, target_troop, source_troop_id, probability"""
    record_op('troop_loot_troop', *args)

def troop_get_inventory_capacity(*args) -> None:
    """troop_get_inventory_capacity, destination, troop_id"""
    record_op('troop_get_inventory_capacity', *args)

def troop_get_inventory_slot(*args) -> None:
    """troop_get_inventory_slot, destination, troop_id, inventory_slot_no"""
    record_op('troop_get_inventory_slot', *args)

def troop_get_inventory_slot_modifier(*args) -> None:
    """troop_get_inventory_slot_modifier, destination, troop_id, inventory_slot_no"""
    record_op('troop_get_inventory_slot_modifier', *args)

def troop_set_inventory_slot(*args) -> None:
    """troop_set_inventory_slot, troop_id, inventory_slot_no, item_id"""
    record_op('troop_set_inventory_slot', *args)

def troop_set_inventory_slot_modifier(*args) -> None:
    """troop_set_inventory_slot_modifier, troop_id, inventory_slot_no, imod_value"""
    record_op('troop_set_inventory_slot_modifier', *args)

def troop_set_faction(*args) -> None:
    """troop_set_faction, troop_id, faction_id"""
    record_op('troop_set_faction', *args)

def troop_set_age(*args) -> None:
    """troop_set_age, troop_id, age_slider_pos"""
    record_op('troop_set_age', *args)

def troop_set_health(*args) -> None:
    """troop_set_health, troop_id, relative health (0-100"""
    record_op('troop_set_health', *args)

def troop_get_upgrade_troop(*args) -> None:
    """troop_get_upgrade_troop, destination, troop_id, upgrade_path"""
    record_op('troop_get_upgrade_troop', *args)

def item_get_type(*args) -> None:
    """item_get_type, destination, item_id"""
    record_op('item_get_type', *args)

def party_get_num_companions(*args) -> None:
    """party_get_num_companions, destination, party_id"""
    record_op('party_get_num_companions', *args)

def party_get_num_prisoners(*args) -> None:
    """party_get_num_prisoners, destination, party_id"""
    record_op('party_get_num_prisoners', *args)

def party_set_flags(*args) -> None:
    """party_set_flags, party_id, flag, clear_or_set"""
    record_op('party_set_flags', *args)

def party_set_marshall(*args) -> None:
    """party_set_marshall, party_id, value"""
    record_op('party_set_marshall', *args)

def party_set_extra_text(*args) -> None:
    """party_set_extra_text, party_id, string"""
    record_op('party_set_extra_text', *args)

def party_set_aggressiveness(*args) -> None:
    """party_set_aggressiveness, party_id, number"""
    record_op('party_set_aggressiveness', *args)

def party_set_courage(*args) -> None:
    """party_set_courage, party_id, number"""
    record_op('party_set_courage', *args)

def party_get_current_terrain(*args) -> None:
    """party_get_current_terrain, destination, party_id"""
    record_op('party_get_current_terrain', *args)

def party_get_template_id(*args) -> None:
    """party_get_template_id, destination, party_id"""
    record_op('party_get_template_id', *args)

def party_add_members(*args) -> None:
    """party_add_members, party_id, troop_id, number"""
    record_op('party_add_members', *args)

def party_add_prisoners(*args) -> None:
    """party_add_prisoners, party_id, troop_id, number"""
    record_op('party_add_prisoners', *args)

def party_add_leader(*args) -> None:
    """party_add_leader, party_id, troop_id, [number]"""
    record_op('party_add_leader', *args)

def party_force_add_members(*args) -> None:
    """party_force_add_members, party_id, troop_id, number"""
    record_op('party_force_add_members', *args)

def party_force_add_prisoners(*args) -> None:
    """party_force_add_prisoners, party_id, troop_id, number"""
    record_op('party_force_add_prisoners', *args)

def party_remove_members(*args) -> None:
    """party_remove_members, party_id, troop_id, number"""
    record_op('party_remove_members', *args)

def party_remove_prisoners(*args) -> None:
    """party_remove_prisoners, party_id, troop_id, number"""
    record_op('party_remove_prisoners', *args)

def party_clear(*args) -> None:
    """party_clear, party_id"""
    record_op('party_clear', *args)

def party_wound_members(*args) -> None:
    """party_wound_members, party_id, troop_id, number"""
    record_op('party_wound_members', *args)

def party_remove_members_wounded_first(*args) -> None:
    """party_remove_members_wounded_first, party_id, troop_id, number"""
    record_op('party_remove_members_wounded_first', *args)

def party_set_faction(*args) -> None:
    """party_set_faction, party_id, faction_id"""
    record_op('party_set_faction', *args)

def party_relocate_near_party(*args) -> None:
    """party_relocate_near_party, relocated_party_id, target_party_id, spawn_radius"""
    record_op('party_relocate_near_party', *args)

def party_get_position(*args) -> None:
    """party_get_position, dest_position, party_id"""
    record_op('party_get_position', *args)

def party_set_position(*args) -> None:
    """party_set_position, party_id, position"""
    record_op('party_set_position', *args)

def map_get_random_position_around_position(*args) -> None:
    """map_get_random_position_around_position, dest_position_no, source_position_no, radius"""
    record_op('map_get_random_position_around_position', *args)

def map_get_land_position_around_position(*args) -> None:
    """map_get_land_position_around_position, dest_position_no, source_position_no, radius"""
    record_op('map_get_land_position_around_position', *args)

def map_get_water_position_around_position(*args) -> None:
    """map_get_water_position_around_position, dest_position_no, source_position_no, radius"""
    record_op('map_get_water_position_around_position', *args)

def party_count_members_of_type(*args) -> None:
    """party_count_members_of_type, destination, party_id, troop_id"""
    record_op('party_count_members_of_type', *args)

def party_count_companions_of_type(*args) -> None:
    """party_count_companions_of_type, destination, party_id, troop_id"""
    record_op('party_count_companions_of_type', *args)

def party_count_prisoners_of_type(*args) -> None:
    """party_count_prisoners_of_type, destination, party_id, troop_id"""
    record_op('party_count_prisoners_of_type', *args)

def party_get_free_companions_capacity(*args) -> None:
    """party_get_free_companions_capacity, destination, party_id"""
    record_op('party_get_free_companions_capacity', *args)

def party_get_free_prisoners_capacity(*args) -> None:
    """party_get_free_prisoners_capacity, destination, party_id"""
    record_op('party_get_free_prisoners_capacity', *args)

def party_get_ai_initiative(*args) -> None:
    """party_get_ai_initiative, destination, party_id"""
    record_op('party_get_ai_initiative', *args)

def party_set_ai_initiative(*args) -> None:
    """party_set_ai_initiative, party_id, value"""
    record_op('party_set_ai_initiative', *args)

def party_set_ai_behavior(*args) -> None:
    """party_set_ai_behavior, party_id, ai_bhvr"""
    record_op('party_set_ai_behavior', *args)

def party_set_ai_object(*args) -> None:
    """party_set_ai_object, party_id, object_party_id"""
    record_op('party_set_ai_object', *args)

def party_set_ai_target_position(*args) -> None:
    """party_set_ai_target_position, party_id, position"""
    record_op('party_set_ai_target_position', *args)

def party_set_ai_patrol_radius(*args) -> None:
    """party_set_ai_patrol_radius, party_id, radius_in_km"""
    record_op('party_set_ai_patrol_radius', *args)

def party_ignore_player(*args) -> None:
    """party_ignore_player, party_id, duration_in_hours"""
    record_op('party_ignore_player', *args)

def party_set_bandit_attraction(*args) -> None:
    """party_set_bandit_attraction, party_id, attaraction"""
    record_op('party_set_bandit_attraction', *args)

def party_get_helpfulness(*args) -> None:
    """party_get_helpfulness, destination, party_id"""
    record_op('party_get_helpfulness', *args)

def party_set_helpfulness(*args) -> None:
    """party_set_helpfulness, party_id, number"""
    record_op('party_set_helpfulness', *args)

def party_set_ignore_with_player_party(*args) -> None:
    """party_set_ignore_with_player_party, party_id, value"""
    record_op('party_set_ignore_with_player_party', *args)

def party_get_ignore_with_player_party(*args) -> None:
    """party_get_ignore_with_player_party, party_id"""
    record_op('party_get_ignore_with_player_party', *args)

def party_get_num_companion_stacks(*args) -> None:
    """party_get_num_companion_stacks, destination, party_id"""
    record_op('party_get_num_companion_stacks', *args)

def party_get_num_prisoner_stacks(*args) -> None:
    """party_get_num_prisoner_stacks, destination, party_id"""
    record_op('party_get_num_prisoner_stacks', *args)

def party_stack_get_troop_id(*args) -> None:
    """party_stack_get_troop_id, destination, party_id, stack_no"""
    record_op('party_stack_get_troop_id', *args)

def party_stack_get_size(*args) -> None:
    """party_stack_get_size, destination, party_id, stack_no"""
    record_op('party_stack_get_size', *args)

def party_stack_get_num_wounded(*args) -> None:
    """party_stack_get_num_wounded, destination, party_id, stack_no"""
    record_op('party_stack_get_num_wounded', *args)

def party_stack_get_troop_dna(*args) -> None:
    """party_stack_get_troop_dna, destination, party_id, stack_no"""
    record_op('party_stack_get_troop_dna', *args)

def party_prisoner_stack_get_troop_id(*args) -> None:
    """party_prisoner_stack_get_troop_id, destination, party_id, stack_no"""
    record_op('party_prisoner_stack_get_troop_id', *args)

def party_prisoner_stack_get_size(*args) -> None:
    """party_prisoner_stack_get_size, destination, party_id, stack_no"""
    record_op('party_prisoner_stack_get_size', *args)

def party_prisoner_stack_get_troop_dna(*args) -> None:
    """party_prisoner_stack_get_troop_dna, destination, party_id, stack_no"""
    record_op('party_prisoner_stack_get_troop_dna', *args)

def party_attach_to_party(*args) -> None:
    """party_attach_to_party, party_id, party_id_to_attach_to"""
    record_op('party_attach_to_party', *args)

def party_detach(*args) -> None:
    """party_detach, party_id"""
    record_op('party_detach', *args)

def party_collect_attachments_to_party(*args) -> None:
    """party_collect_attachments_to_party, source_party_id, collected_party_id"""
    record_op('party_collect_attachments_to_party', *args)

def party_quick_attach_to_current_battle(*args) -> None:
    """party_quick_attach_to_current_battle, party_id, side"""
    record_op('party_quick_attach_to_current_battle', *args)

def party_get_cur_town(*args) -> None:
    """party_get_cur_town, destination, party_id"""
    record_op('party_get_cur_town', *args)

def party_leave_cur_battle(*args) -> None:
    """party_leave_cur_battle, party_id"""
    record_op('party_leave_cur_battle', *args)

def party_set_next_battle_simulation_time(*args) -> None:
    """party_set_next_battle_simulation_time, party_id, next_simulation_time_in_hours"""
    record_op('party_set_next_battle_simulation_time', *args)

def party_set_name(*args) -> None:
    """party_set_name, party_id, string"""
    record_op('party_set_name', *args)

def party_add_xp_to_stack(*args) -> None:
    """party_add_xp_to_stack, party_id, stack_no, xp_amount"""
    record_op('party_add_xp_to_stack', *args)

def party_get_morale(*args) -> None:
    """party_get_morale, destination, party_id"""
    record_op('party_get_morale', *args)

def party_set_morale(*args) -> None:
    """party_set_morale, party_id, value"""
    record_op('party_set_morale', *args)

def party_upgrade_with_xp(*args) -> None:
    """party_upgrade_with_xp, party_id, xp_amount, upgrade_path"""
    record_op('party_upgrade_with_xp', *args)

def party_add_xp(*args) -> None:
    """party_add_xp, party_id, xp_amount"""
    record_op('party_add_xp', *args)

def party_add_template(*args) -> None:
    """party_add_template, party_id, party_template_id, [reverse_prisoner_status]"""
    record_op('party_add_template', *args)

def party_set_icon(*args) -> None:
    """party_set_icon, party_id, map_icon_id"""
    record_op('party_set_icon', *args)

def party_set_banner_icon(*args) -> None:
    """party_set_banner_icon, party_id, map_icon_id"""
    record_op('party_set_banner_icon', *args)

def party_add_particle_system(*args) -> None:
    """party_add_particle_system, party_id, particle_system_id"""
    record_op('party_add_particle_system', *args)

def party_clear_particle_systems(*args) -> None:
    """party_clear_particle_systems, party_id"""
    record_op('party_clear_particle_systems', *args)

def party_get_battle_opponent(*args) -> None:
    """party_get_battle_opponent, destination, party_no"""
    record_op('party_get_battle_opponent', *args)

def party_get_icon(*args) -> None:
    """party_get_icon, destination, party_id"""
    record_op('party_get_icon', *args)

def party_set_extra_icon(*args) -> None:
    """party_set_extra_icon, party_id, map_icon_id, vertical_offset_fixed_point, up_down_frequency_fixed_point, rotate_frequency_fixed_point, fade_in_out_frequency_fixed_point"""
    record_op('party_set_extra_icon', *args)

def party_get_skill_level(*args) -> None:
    """party_get_skill_level, destination, party_id, skill_no"""
    record_op('party_get_skill_level', *args)

def agent_get_speed(*args) -> None:
    """agent_get_speed, position, agent_id"""
    record_op('agent_get_speed', *args)

def get_battle_advantage(*args) -> None:
    """get_battle_advantage, destination"""
    record_op('get_battle_advantage', *args)

def set_battle_advantage(*args) -> None:
    """set_battle_advantage, value"""
    record_op('set_battle_advantage', *args)

def agent_refill_wielded_shield_hit_points(*args) -> None:
    """agent_refill_wielded_shield_hit_points, agent_id"""
    record_op('agent_refill_wielded_shield_hit_points', *args)

def agent_is_in_special_mode(*args) -> None:
    """agent_is_in_special_mode, agent_id"""
    record_op('agent_is_in_special_mode', *args)

def party_get_attached_to(*args) -> None:
    """party_get_attached_to, destination, party_id"""
    record_op('party_get_attached_to', *args)

def party_get_num_attached_parties(*args) -> None:
    """party_get_num_attached_parties, destination, party_id"""
    record_op('party_get_num_attached_parties', *args)

def party_get_attached_party_with_rank(*args) -> None:
    """party_get_attached_party_with_rank, destination, party_id, attached_party_index"""
    record_op('party_get_attached_party_with_rank', *args)

def inflict_casualties_to_party_group(*args) -> None:
    """inflict_casualties_to_party_group, parent_party_id, damage_amount, party_id_to_add_causalties_to"""
    record_op('inflict_casualties_to_party_group', *args)

def distribute_party_among_party_group(*args) -> None:
    """distribute_party_among_party_group, party_to_be_distributed, group_root_party"""
    record_op('distribute_party_among_party_group', *args)

def agent_is_routed(*args) -> None:
    """agent_is_routed, agent_id"""
    record_op('agent_is_routed', *args)

def get_player_agent_no(*args) -> None:
    """get_player_agent_no, destination"""
    record_op('get_player_agent_no', *args)

def get_player_agent_kill_count(*args) -> None:
    """get_player_agent_kill_count, destination, [get_wounded]"""
    record_op('get_player_agent_kill_count', *args)

def agent_is_alive(*args) -> None:
    """agent_is_alive, agent_id"""
    record_op('agent_is_alive', *args)

def agent_is_wounded(*args) -> None:
    """agent_is_wounded, agent_id"""
    record_op('agent_is_wounded', *args)

def agent_is_human(*args) -> None:
    """agent_is_human, agent_id"""
    record_op('agent_is_human', *args)

def get_player_agent_own_troop_kill_count(*args) -> None:
    """get_player_agent_own_troop_kill_count, destination, [get_wounded]"""
    record_op('get_player_agent_own_troop_kill_count', *args)

def agent_is_ally(*args) -> None:
    """agent_is_ally, agent_id"""
    record_op('agent_is_ally', *args)

def agent_is_non_player(*args) -> None:
    """agent_is_non_player, agent_id"""
    record_op('agent_is_non_player', *args)

def agent_is_defender(*args) -> None:
    """agent_is_defender, agent_id"""
    record_op('agent_is_defender', *args)

def agent_get_look_position(*args) -> None:
    """agent_get_look_position, position, agent_id"""
    record_op('agent_get_look_position', *args)

def agent_get_position(*args) -> None:
    """agent_get_position, position, agent_id"""
    record_op('agent_get_position', *args)

def agent_set_position(*args) -> None:
    """agent_set_position, agent_id, position"""
    record_op('agent_set_position', *args)

def agent_is_active(*args) -> None:
    """agent_is_active, agent_id"""
    record_op('agent_is_active', *args)

def agent_set_look_target_agent(*args) -> None:
    """agent_set_look_target_agent, watcher_agent_id, observed_agent_id"""
    record_op('agent_set_look_target_agent', *args)

def agent_get_horse(*args) -> None:
    """agent_get_horse, destination, agent_id"""
    record_op('agent_get_horse', *args)

def agent_get_rider(*args) -> None:
    """agent_get_rider, destination, horse_agent_id"""
    record_op('agent_get_rider', *args)

def agent_get_party_id(*args) -> None:
    """agent_get_party_id, destination, agent_id"""
    record_op('agent_get_party_id', *args)

def agent_get_entry_no(*args) -> None:
    """agent_get_entry_no, destination, agent_id"""
    record_op('agent_get_entry_no', *args)

def agent_get_troop_id(*args) -> None:
    """agent_get_troop_id, destination, agent_id"""
    record_op('agent_get_troop_id', *args)

def agent_get_item_id(*args) -> None:
    """agent_get_item_id, destination, horse_agent_id"""
    record_op('agent_get_item_id', *args)

def store_agent_hit_points(*args) -> None:
    """store_agent_hit_points, destination, agent_id, [absolute]"""
    record_op('store_agent_hit_points', *args)

def agent_set_hit_points(*args) -> None:
    """agent_set_hit_points, agent_id, value,[absolute]"""
    record_op('agent_set_hit_points', *args)

def agent_deliver_damage_to_agent(*args) -> None:
    """agent_deliver_damage_to_agent, agent_id_deliverer, agent_id, [damage_amount], [weapon_item_id]"""
    record_op('agent_deliver_damage_to_agent', *args)

def agent_get_kill_count(*args) -> None:
    """agent_get_kill_count, destination, agent_id, [get_wounded]"""
    record_op('agent_get_kill_count', *args)

def agent_get_player_id(*args) -> None:
    """agent_get_player_id, destination, agent_id"""
    record_op('agent_get_player_id', *args)

def agent_set_invulnerable_shield(*args) -> None:
    """agent_set_invulnerable_shield, agent_id, value"""
    record_op('agent_set_invulnerable_shield', *args)

def agent_get_wielded_item(*args) -> None:
    """agent_get_wielded_item, destination, agent_id, hand_no"""
    record_op('agent_get_wielded_item', *args)

def agent_get_ammo(*args) -> None:
    """agent_get_ammo, destination, agent_id, value"""
    record_op('agent_get_ammo', *args)

def agent_refill_ammo(*args) -> None:
    """agent_refill_ammo, agent_id"""
    record_op('agent_refill_ammo', *args)

def agent_has_item_equipped(*args) -> None:
    """agent_has_item_equipped, agent_id, item_id"""
    record_op('agent_has_item_equipped', *args)

def agent_set_scripted_destination(*args) -> None:
    """agent_set_scripted_destination, agent_id, position, [auto_set_z_to_ground_level], [no_rethink]"""
    record_op('agent_set_scripted_destination', *args)

def agent_get_scripted_destination(*args) -> None:
    """agent_get_scripted_destination, position, agent_id"""
    record_op('agent_get_scripted_destination', *args)

def agent_force_rethink(*args) -> None:
    """agent_force_rethink, agent_id"""
    record_op('agent_force_rethink', *args)

def agent_set_no_death_knock_down_only(*args) -> None:
    """agent_set_no_death_knock_down_only, agent_id, value"""
    record_op('agent_set_no_death_knock_down_only', *args)

def agent_set_horse_speed_factor(*args) -> None:
    """agent_set_horse_speed_factor, agent_id, speed_multiplier-in-1/100"""
    record_op('agent_set_horse_speed_factor', *args)

def agent_clear_scripted_mode(*args) -> None:
    """agent_clear_scripted_mode, agent_id"""
    record_op('agent_clear_scripted_mode', *args)

def agent_set_speed_limit(*args) -> None:
    """agent_set_speed_limit, agent_id, speed_limit(kilometers/hour"""
    record_op('agent_set_speed_limit', *args)

def agent_ai_set_always_attack_in_melee(*args) -> None:
    """agent_ai_set_always_attack_in_melee, agent_id, value"""
    record_op('agent_ai_set_always_attack_in_melee', *args)

def agent_get_simple_behavior(*args) -> None:
    """agent_get_simple_behavior, destination, agent_id"""
    record_op('agent_get_simple_behavior', *args)

def agent_get_combat_state(*args) -> None:
    """agent_get_combat_state, destination, agent_id"""
    record_op('agent_get_combat_state', *args)

def agent_set_animation(*args) -> None:
    """agent_set_animation, agent_id, anim_id, [channel_no]"""
    record_op('agent_set_animation', *args)

def agent_set_stand_animation(*args) -> None:
    """agent_set_stand_animation, agent_id, anim_id"""
    record_op('agent_set_stand_animation', *args)

def agent_set_walk_forward_animation(*args) -> None:
    """agent_set_walk_forward_animation, agent_id, anim_id"""
    record_op('agent_set_walk_forward_animation', *args)

def agent_set_animation_progress(*args) -> None:
    """agent_set_animation_progress, agent_no, value_fixed_point, [channel_no]"""
    record_op('agent_set_animation_progress', *args)

def agent_set_look_target_position(*args) -> None:
    """agent_set_look_target_position, agent_id, position"""
    record_op('agent_set_look_target_position', *args)

def agent_set_attack_action(*args) -> None:
    """agent_set_attack_action, agent_id, direction_value, action_value"""
    record_op('agent_set_attack_action', *args)

def agent_set_defend_action(*args) -> None:
    """agent_set_defend_action, agent_id, value, duration-in-1/1000-seconds"""
    record_op('agent_set_defend_action', *args)

def agent_set_wielded_item(*args) -> None:
    """agent_set_wielded_item, agent_id, item_id"""
    record_op('agent_set_wielded_item', *args)

def agent_set_scripted_destination_no_attack(*args) -> None:
    """agent_set_scripted_destination_no_attack, agent_no, position_register_no, [auto_set_z_to_ground_level], [no_rethink]"""
    record_op('agent_set_scripted_destination_no_attack', *args)

def agent_fade_out(*args) -> None:
    """agent_fade_out, agent_id"""
    record_op('agent_fade_out', *args)

def agent_play_sound(*args) -> None:
    """agent_play_sound, agent_id, sound_id"""
    record_op('agent_play_sound', *args)

def agent_start_running_away(*args) -> None:
    """agent_start_running_away, agent_id, [position_no]"""
    record_op('agent_start_running_away', *args)

def agent_stop_running_away(*args) -> None:
    """agent_stop_run_away, agent_id"""
    record_op('agent_stop_running_away', *args)

def agent_ai_set_aggressiveness(*args) -> None:
    """agent_ai_set_aggressiveness, agent_id, value"""
    record_op('agent_ai_set_aggressiveness', *args)

def agent_set_kick_allowed(*args) -> None:
    """agent_set_kick_allowed, agent_id, value"""
    record_op('agent_set_kick_allowed', *args)

def remove_agent(*args) -> None:
    """remove_agent, agent_id"""
    record_op('remove_agent', *args)

def agent_get_attached_scene_prop(*args) -> None:
    """agent_get_attached_scene_prop, destination, agent_no, [attached_prop_index]"""
    record_op('agent_get_attached_scene_prop', *args)

def agent_set_attached_scene_prop(*args) -> None:
    """agent_set_attached_scene_prop, agent_no, prop_instance_no, [attached_prop_index], [bone_no], [use_bone_rotation]"""
    record_op('agent_set_attached_scene_prop', *args)

def agent_set_attached_scene_prop_x(*args) -> None:
    """agent_set_attached_scene_prop_x, agent_no, value, [attached_prop_index]"""
    record_op('agent_set_attached_scene_prop_x', *args)

def agent_set_attached_scene_prop_z(*args) -> None:
    """agent_set_attached_scene_prop_z, agent_no, value, [attached_prop_index]"""
    record_op('agent_set_attached_scene_prop_z', *args)

def agent_get_time_elapsed_since_removed(*args) -> None:
    """agent_get_time_elapsed_since_removed, destination, agent_id"""
    record_op('agent_get_time_elapsed_since_removed', *args)

def agent_get_number_of_enemies_following(*args) -> None:
    """agent_get_number_of_enemies_following, destination, agent_id"""
    record_op('agent_get_number_of_enemies_following', *args)

def agent_set_no_dynamics(*args) -> None:
    """agent_set_no_dynamics, agent_id, value"""
    record_op('agent_set_no_dynamics', *args)

def agent_get_attack_action(*args) -> None:
    """agent_get_attack_action, destination, agent_id"""
    record_op('agent_get_attack_action', *args)

def agent_get_defend_action(*args) -> None:
    """agent_get_defend_action, destination, agent_id"""
    record_op('agent_get_defend_action', *args)

def agent_get_group(*args) -> None:
    """agent_get_group, destination, agent_id"""
    record_op('agent_get_group', *args)

def agent_set_group(*args) -> None:
    """agent_set_group, agent_id, player_leader_id"""
    record_op('agent_set_group', *args)

def agent_get_action_dir(*args) -> None:
    """agent_get_action_dir, destination, agent_id"""
    record_op('agent_get_action_dir', *args)

def agent_get_animation(*args) -> None:
    """agent_get_animation, destination, agent_id, body_part"""
    record_op('agent_get_animation', *args)

def agent_is_in_parried_animation(*args) -> None:
    """agent_is_in_parried_animation, agent_id"""
    record_op('agent_is_in_parried_animation', *args)

def agent_get_team(*args) -> None:
    """agent_get_team, destination, agent_id"""
    record_op('agent_get_team', *args)

def agent_set_team(*args) -> None:
    """agent_set_team, agent_id, value"""
    record_op('agent_set_team', *args)

def agent_get_class(*args) -> None:
    """agent_get_class , destination, agent_id"""
    record_op('agent_get_class', *args)

def agent_get_division(*args) -> None:
    """agent_get_division , destination, agent_id"""
    record_op('agent_get_division', *args)

def agent_unequip_item(*args) -> None:
    """agent_unequip_item, agent_id, item_id, [weapon_slot_no]"""
    record_op('agent_unequip_item', *args)

def class_is_listening_order(*args) -> None:
    """class_is_listening_order, team_no, sub_class"""
    record_op('class_is_listening_order', *args)

def agent_set_ammo(*args) -> None:
    """agent_set_ammo, agent_id, item_id, value"""
    record_op('agent_set_ammo', *args)

def agent_add_offer_with_timeout(*args) -> None:
    """agent_add_offer_with_timeout, agent_id, offerer_agent_id, duration-in-1/1000-seconds"""
    record_op('agent_add_offer_with_timeout', *args)

def agent_check_offer_from_agent(*args) -> None:
    """agent_check_offer_from_agent, agent_id, offerer_agent_id"""
    record_op('agent_check_offer_from_agent', *args)

def agent_equip_item(*args) -> None:
    """agent_equip_item, agent_id, item_id, [weapon_slot_no], [modifier]"""
    record_op('agent_equip_item', *args)

def entry_point_get_position(*args) -> None:
    """entry_point_get_position, position_register, entry_no, [shifted]"""
    record_op('entry_point_get_position', *args)

def entry_point_set_position(*args) -> None:
    """entry_point_set_position, entry_no, position"""
    record_op('entry_point_set_position', *args)

def entry_point_is_auto_generated(*args) -> None:
    """entry_point_is_auto_generated, entry_no"""
    record_op('entry_point_is_auto_generated', *args)

def agent_set_division(*args) -> None:
    """agent_set_division, agent_id, value"""
    record_op('agent_set_division', *args)

def team_get_hold_fire_order(*args) -> None:
    """team_get_hold_fire_order, destination, team_no, division"""
    record_op('team_get_hold_fire_order', *args)

def team_get_movement_order(*args) -> None:
    """team_get_movement_order, destination, team_no, division"""
    record_op('team_get_movement_order', *args)

def team_get_riding_order(*args) -> None:
    """team_get_riding_order, destination, team_no, division"""
    record_op('team_get_riding_order', *args)

def team_get_weapon_usage_order(*args) -> None:
    """team_get_weapon_usage_order, destination, team_no, division"""
    record_op('team_get_weapon_usage_order', *args)

def teams_are_enemies(*args) -> None:
    """teams_are_enemies, team_no, team_no_2"""
    record_op('teams_are_enemies', *args)

def close_order_menu(*args) -> None:
    """close_order_menu"""
    record_op('close_order_menu', *args)

def team_give_order(*args) -> None:
    """team_give_order, team_no, division, order_id"""
    record_op('team_give_order', *args)

def team_set_order_position(*args) -> None:
    """team_set_order_position, team_no, division, position"""
    record_op('team_set_order_position', *args)

def team_get_leader(*args) -> None:
    """team_get_leader, destination, team_no"""
    record_op('team_get_leader', *args)

def team_set_leader(*args) -> None:
    """team_set_leader, team_no, new_leader_agent_id"""
    record_op('team_set_leader', *args)

def team_get_order_position(*args) -> None:
    """team_get_order_position, position, team_no, division"""
    record_op('team_get_order_position', *args)

def team_set_order_listener(*args) -> None:
    """team_set_order_listener, team_no, division, [add_to_listeners]"""
    record_op('team_set_order_listener', *args)

def team_set_relation(*args) -> None:
    """team_set_relation, team_no, team_no_2, value"""
    record_op('team_set_relation', *args)

def set_rain(*args) -> None:
    """set_rain, rain-type, strength"""
    record_op('set_rain', *args)

def set_fog_distance(*args) -> None:
    """set_fog_distance, distance_in_meters, [fog_color]"""
    record_op('set_fog_distance', *args)

def get_scene_boundaries(*args) -> None:
    """get_scene_boundaries, position_min, position_max"""
    record_op('get_scene_boundaries', *args)

def scene_prop_enable_after_time(*args) -> None:
    """scene_prop_enable_after_time, scene_prop_id, time_period"""
    record_op('scene_prop_enable_after_time', *args)

def scene_prop_has_agent_on_it(*args) -> None:
    """scene_prop_has_agent_on_it, scene_prop_instance_id, agent_id"""
    record_op('scene_prop_has_agent_on_it', *args)

def agent_clear_relations_with_agents(*args) -> None:
    """agent_clear_relations_with_agents, agent_id"""
    record_op('agent_clear_relations_with_agents', *args)

def agent_add_relation_with_agent(*args) -> None:
    """agent_add_relation_with_agent, agent_id, agent_id, value"""
    record_op('agent_add_relation_with_agent', *args)

def agent_get_item_slot(*args) -> None:
    """agent_get_item_slot, destination, agent_id, value"""
    record_op('agent_get_item_slot', *args)

def ai_mesh_face_group_show_hide(*args) -> None:
    """ai_mesh_face_group_show_hide, group_no, value"""
    record_op('ai_mesh_face_group_show_hide', *args)

def agent_is_alarmed(*args) -> None:
    """agent_is_alarmed, agent_id"""
    record_op('agent_is_alarmed', *args)

def agent_set_is_alarmed(*args) -> None:
    """agent_set_is_alarmed, agent_id, value"""
    record_op('agent_set_is_alarmed', *args)

def agent_stop_sound(*args) -> None:
    """agent_stop_sound, agent_id"""
    record_op('agent_stop_sound', *args)

def agent_set_attached_scene_prop_y(*args) -> None:
    """agent_set_attached_scene_prop_y, agent_no, value, [attached_prop_index]"""
    record_op('agent_set_attached_scene_prop_y', *args)

def scene_prop_get_num_instances(*args) -> None:
    """scene_prop_get_num_instances, destination, scene_prop_id"""
    record_op('scene_prop_get_num_instances', *args)

def scene_prop_get_instance(*args) -> None:
    """scene_prop_get_instance, destination, scene_prop_id, instance_no"""
    record_op('scene_prop_get_instance', *args)

def scene_prop_get_visibility(*args) -> None:
    """scene_prop_get_visibility, destination, scene_prop_id"""
    record_op('scene_prop_get_visibility', *args)

def scene_prop_set_visibility(*args) -> None:
    """scene_prop_set_visibility, scene_prop_id, value"""
    record_op('scene_prop_set_visibility', *args)

def scene_prop_set_hit_points(*args) -> None:
    """scene_prop_set_hit_points, scene_prop_id, value"""
    record_op('scene_prop_set_hit_points', *args)

def scene_prop_get_hit_points(*args) -> None:
    """scene_prop_get_hit_points, destination, scene_prop_id"""
    record_op('scene_prop_get_hit_points', *args)

def scene_prop_get_max_hit_points(*args) -> None:
    """scene_prop_get_max_hit_points, destination, scene_prop_id"""
    record_op('scene_prop_get_max_hit_points', *args)

def scene_prop_get_team(*args) -> None:
    """scene_prop_get_team, value, scene_prop_id"""
    record_op('scene_prop_get_team', *args)

def scene_prop_set_team(*args) -> None:
    """scene_prop_set_team, scene_prop_id, value"""
    record_op('scene_prop_set_team', *args)

def scene_prop_set_prune_time(*args) -> None:
    """scene_prop_set_prune_time, scene_prop_id, value"""
    record_op('scene_prop_set_prune_time', *args)

def scene_prop_set_cur_hit_points(*args) -> None:
    """scene_prop_set_cur_hit_points, scene_prop_id, value"""
    record_op('scene_prop_set_cur_hit_points', *args)

def scene_prop_fade_out(*args) -> None:
    """scene_prop_fade_out, prop_instance_id, fade_out_time, [meta_mesh]"""
    record_op('scene_prop_fade_out', *args)

def scene_prop_fade_in(*args) -> None:
    """scene_prop_fade_in, scene_prop_id, fade_in_time"""
    record_op('scene_prop_fade_in', *args)

def agent_get_ammo_for_slot(*args) -> None:
    """agent_get_ammo_for_slot, destination, agent_id, slot_no"""
    record_op('agent_get_ammo_for_slot', *args)

def agent_is_in_line_of_sight(*args) -> None:
    """agent_is_in_line_of_sight, agent_id, position_no"""
    record_op('agent_is_in_line_of_sight', *args)

def agent_deliver_damage_to_agent_advanced(*args) -> None:
    """agent_deliver_damage_to_agent_advanced, destination, attacker_agent_id, agent_id, value, [weapon_item_id]"""
    record_op('agent_deliver_damage_to_agent_advanced', *args)

def team_get_gap_distance(*args) -> None:
    """team_get_gap_distance, destination, team_no, sub_class"""
    record_op('team_get_gap_distance', *args)

def add_missile(*args) -> None:
    """add_missile, agent_id, starting_position, starting_speed_fixed_point, weapon_item_id, weapon_item_modifier, missile_item_id, missile_item_modifier"""
    record_op('add_missile', *args)

def scene_item_get_num_instances(*args) -> None:
    """scene_item_get_num_instances, destination, item_id"""
    record_op('scene_item_get_num_instances', *args)

def scene_item_get_instance(*args) -> None:
    """scene_item_get_instance, destination, item_id, instance_no"""
    record_op('scene_item_get_instance', *args)

def scene_spawned_item_get_num_instances(*args) -> None:
    """scene_spawned_item_get_num_instances, destination, item_id"""
    record_op('scene_spawned_item_get_num_instances', *args)

def scene_spawned_item_get_instance(*args) -> None:
    """scene_spawned_item_get_instance, destination, item_id, instance_no"""
    record_op('scene_spawned_item_get_instance', *args)

def scene_allows_mounted_units(*args) -> None:
    """scene_allows_mounted_units"""
    record_op('scene_allows_mounted_units', *args)

def class_set_name(*args) -> None:
    """class_set_name, sub_class, string_id"""
    record_op('class_set_name', *args)

def prop_instance_is_valid(*args) -> None:
    """prop_instance_is_valid, scene_prop_instance_id"""
    record_op('prop_instance_is_valid', *args)

def prop_instance_get_variation_id(*args) -> None:
    """prop_instance_get_variation_id, destination, scene_prop_id"""
    record_op('prop_instance_get_variation_id', *args)

def prop_instance_get_variation_id_2(*args) -> None:
    """prop_instance_get_variation_id_2, destination, scene_prop_id"""
    record_op('prop_instance_get_variation_id_2', *args)

def prop_instance_get_position(*args) -> None:
    """prop_instance_get_position, position, scene_prop_id"""
    record_op('prop_instance_get_position', *args)

def prop_instance_get_starting_position(*args) -> None:
    """prop_instance_get_starting_position, position, scene_prop_id"""
    record_op('prop_instance_get_starting_position', *args)

def prop_instance_get_scale(*args) -> None:
    """prop_instance_get_scale, position, scene_prop_id"""
    record_op('prop_instance_get_scale', *args)

def prop_instance_get_scene_prop_kind(*args) -> None:
    """prop_instance_get_scene_prop_kind, destination, scene_prop_id"""
    record_op('prop_instance_get_scene_prop_kind', *args)

def prop_instance_set_scale(*args) -> None:
    """prop_instance_set_scale, scene_prop_id, value_x_fixed_point, value_y_fixed_point, value_z_fixed_point"""
    record_op('prop_instance_set_scale', *args)

def prop_instance_set_position(*args) -> None:
    """prop_instance_set_position, scene_prop_id, position, [dont_send_to_clients]"""
    record_op('prop_instance_set_position', *args)

def prop_instance_animate_to_position(*args) -> None:
    """prop_instance_animate_to_position, scene_prop_id, position, duration-in-1/100-seconds"""
    record_op('prop_instance_animate_to_position', *args)

def prop_instance_stop_animating(*args) -> None:
    """prop_instance_stop_animating, scene_prop_id"""
    record_op('prop_instance_stop_animating', *args)

def prop_instance_is_animating(*args) -> None:
    """prop_instance_is_animating, destination, scene_prop_id"""
    record_op('prop_instance_is_animating', *args)

def prop_instance_get_animation_target_position(*args) -> None:
    """prop_instance_get_animation_target_position, pos, scene_prop_id"""
    record_op('prop_instance_get_animation_target_position', *args)

def prop_instance_enable_physics(*args) -> None:
    """prop_instance_enable_physics, scene_prop_id, value"""
    record_op('prop_instance_enable_physics', *args)

def prop_instance_rotate_to_position(*args) -> None:
    """prop_instance_rotate_to_position, scene_prop_id, position, duration-in-1/100-seconds, total_rotate_angle_fixed_point"""
    record_op('prop_instance_rotate_to_position', *args)

def prop_instance_initialize_rotation_angles(*args) -> None:
    """prop_instance_initialize_rotation_angles, scene_prop_id"""
    record_op('prop_instance_initialize_rotation_angles', *args)

def prop_instance_refill_hit_points(*args) -> None:
    """prop_instance_refill_hit_points, scene_prop_id"""
    record_op('prop_instance_refill_hit_points', *args)

def prop_instance_dynamics_set_properties(*args) -> None:
    """prop_instance_dynamics_set_properties, scene_prop_id, position"""
    record_op('prop_instance_dynamics_set_properties', *args)

def prop_instance_dynamics_set_velocity(*args) -> None:
    """prop_instance_dynamics_set_velocity, scene_prop_id, position"""
    record_op('prop_instance_dynamics_set_velocity', *args)

def prop_instance_dynamics_set_omega(*args) -> None:
    """prop_instance_dynamics_set_omega, scene_prop_id, position"""
    record_op('prop_instance_dynamics_set_omega', *args)

def prop_instance_dynamics_apply_impulse(*args) -> None:
    """prop_instance_dynamics_apply_impulse, scene_prop_id, position"""
    record_op('prop_instance_dynamics_apply_impulse', *args)

def prop_instance_receive_damage(*args) -> None:
    """prop_instance_receive_damage, prop_instance_no, agent_no, damage, [advanced]"""
    record_op('prop_instance_receive_damage', *args)

def prop_instance_intersects_with_prop_instance(*args) -> None:
    """prop_instance_intersects_with_prop_instance, checked_scene_prop_no, prop_instance_no, [check_polygon_to_polygon]"""
    record_op('prop_instance_intersects_with_prop_instance', *args)

def prop_instance_play_sound(*args) -> None:
    """prop_instance_play_sound, scene_prop_id, sound_id, [flags]"""
    record_op('prop_instance_play_sound', *args)

def prop_instance_stop_sound(*args) -> None:
    """prop_instance_stop_sound, scene_prop_id"""
    record_op('prop_instance_stop_sound', *args)

def prop_instance_clear_attached_missiles(*args) -> None:
    """prop_instance_clear_attached_missiles, scene_prop_id"""
    record_op('prop_instance_clear_attached_missiles', *args)

def prop_instance_add_particle_system(*args) -> None:
    """prop_instance_add_particle_system, scene_prop_id, par_sys_id, position_no"""
    record_op('prop_instance_add_particle_system', *args)

def prop_instance_stop_all_particle_systems(*args) -> None:
    """prop_instance_stop_all_particle_systems, scene_prop_id"""
    record_op('prop_instance_stop_all_particle_systems', *args)

def replace_prop_instance(*args) -> None:
    """replace_prop_instance, scene_prop_id, new_scene_prop_id"""
    record_op('replace_prop_instance', *args)

def replace_scene_props(*args) -> None:
    """replace_scene_props, old_scene_prop_id, new_scene_prop_id"""
    record_op('replace_scene_props', *args)

def replace_scene_items_with_scene_props(*args) -> None:
    """replace_scene_items_with_scene_props, old_item_id, new_scene_prop_id"""
    record_op('replace_scene_items_with_scene_props', *args)

def cast_ray(*args) -> None:
    """cast_ray, destination, hit_position_register, ray_position_register, [ray_length_fixed_point]"""
    record_op('cast_ray', *args)

def set_mission_result(*args) -> None:
    """set_mission_result, value"""
    record_op('set_mission_result', *args)

def finish_mission(*args) -> None:
    """finish_mission, delay_in_seconds"""
    record_op('finish_mission', *args)

def jump_to_scene(*args) -> None:
    """jump_to_scene, <scene_id>, <entry_no>"""
    record_op('jump_to_scene', *args)

def set_jump_mission(*args) -> None:
    """set_jump_mission, mission_template_id"""
    record_op('set_jump_mission', *args)

def set_jump_entry(*args) -> None:
    """set_jump_entry, entry_no"""
    record_op('set_jump_entry', *args)

def start_mission_conversation(*args) -> None:
    """start_mission_conversation, troop_id"""
    record_op('start_mission_conversation', *args)

def add_reinforcements_to_entry(*args) -> None:
    """add_reinforcements_to_entry, mission_template_spawn_record, wave_size"""
    record_op('add_reinforcements_to_entry', *args)

def mission_enable_talk(*args) -> None:
    """mission_enable_talk"""
    record_op('mission_enable_talk', *args)

def mission_disable_talk(*args) -> None:
    """mission_disable_talk"""
    record_op('mission_disable_talk', *args)

def mission_tpl_entry_set_override_flags(*args) -> None:
    """mission_tpl_entry_set_override_flags, mission_template_id, entry_no, value"""
    record_op('mission_tpl_entry_set_override_flags', *args)

def mission_tpl_entry_clear_override_items(*args) -> None:
    """mission_tpl_entry_clear_override_items, mission_template_id, entry_no"""
    record_op('mission_tpl_entry_clear_override_items', *args)

def mission_tpl_entry_add_override_item(*args) -> None:
    """mission_tpl_entry_add_override_item, mission_template_id, entry_no, item_kind_id"""
    record_op('mission_tpl_entry_add_override_item', *args)

def mission_tpl_are_all_agents_spawned(*args) -> None:
    """mission_tpl_are_all_agents_spawned"""
    record_op('mission_tpl_are_all_agents_spawned', *args)

def set_current_color(*args) -> None:
    """set_current_color, red_value, green_value, blue_value"""
    record_op('set_current_color', *args)

def set_position_delta(*args) -> None:
    """set_position_delta, value, value, value"""
    record_op('set_position_delta', *args)

def add_point_light(*args) -> None:
    """add_point_light, [flicker_magnitude], [flicker_interval], [range]"""
    record_op('add_point_light', *args)

def add_point_light_to_entity(*args) -> None:
    """add_point_light_to_entity, [flicker_magnitude], [flicker_interval], [range]"""
    record_op('add_point_light_to_entity', *args)

def cur_item_add_mesh(*args) -> None:
    """cur_item_add_mesh, mesh_name_string, [lod_begin], [lod_end], [vertex-color]"""
    record_op('cur_item_add_mesh', *args)

def particle_system_add_new(*args) -> None:
    """particle_system_add_new, par_sys_id,[position]"""
    record_op('particle_system_add_new', *args)

def particle_system_emit(*args) -> None:
    """particle_system_emit, par_sys_id, value_num_particles, value_period"""
    record_op('particle_system_emit', *args)

def particle_system_burst(*args) -> None:
    """particle_system_burst, par_sys_id, position, [percentage_burst_strength]"""
    record_op('particle_system_burst', *args)

def set_spawn_position(*args) -> None:
    """set_spawn_position, position"""
    record_op('set_spawn_position', *args)

def spawn_item(*args) -> None:
    """spawn_item, item_kind_id, item_modifier, [seconds_before_pruning]"""
    record_op('spawn_item', *args)

def spawn_agent(*args) -> None:
    """spawn_agent, troop_id"""
    record_op('spawn_agent', *args)

def spawn_horse(*args) -> None:
    """spawn_horse, item_kind_id, item_modifier"""
    record_op('spawn_horse', *args)

def spawn_scene_prop(*args) -> None:
    """spawn_scene_prop, scene_prop_id"""
    record_op('spawn_scene_prop', *args)

def particle_system_burst_no_sync(*args) -> None:
    """particle_system_burst_without_sync,par_sys_id,position_no,[percentage_burst_strength]"""
    record_op('particle_system_burst_no_sync', *args)

def spawn_item_without_refill(*args) -> None:
    """spawn_item_without_refill, item_kind_id, item_modifier, [seconds_before_pruning]"""
    record_op('spawn_item_without_refill', *args)

def agent_get_item_cur_ammo(*args) -> None:
    """agent_get_item_cur_ammo, destination, agent_id, slot_no"""
    record_op('agent_get_item_cur_ammo', *args)

def cur_item_set_material(*args) -> None:
    """cur_item_set_material, string_no, sub_mesh_no, [lod_begin], [lod_end]"""
    record_op('cur_item_set_material', *args)

def cur_tableau_add_tableau_mesh(*args) -> None:
    """cur_tableau_add_tableau_mesh, tableau_material_id, value, position_register_no"""
    record_op('cur_tableau_add_tableau_mesh', *args)

def cur_item_set_tableau_material(*args) -> None:
    """cur_item_set_tableu_material, tableau_material_id, instance_code"""
    record_op('cur_item_set_tableau_material', *args)

def cur_scene_prop_set_tableau_material(*args) -> None:
    """cur_scene_prop_set_tableau_material, tableau_material_id, instance_code"""
    record_op('cur_scene_prop_set_tableau_material', *args)

def cur_map_icon_set_tableau_material(*args) -> None:
    """cur_map_icon_set_tableau_material, tableau_material_id, instance_code"""
    record_op('cur_map_icon_set_tableau_material', *args)

def cur_tableau_render_as_alpha_mask(*args) -> None:
    """cur_tableau_render_as_alpha_mask"""
    record_op('cur_tableau_render_as_alpha_mask', *args)

def cur_tableau_set_background_color(*args) -> None:
    """cur_tableau_set_background_color, value"""
    record_op('cur_tableau_set_background_color', *args)

def cur_agent_set_banner_tableau_material(*args) -> None:
    """cur_agent_set_banner_tableau_material, tableau_material_id"""
    record_op('cur_agent_set_banner_tableau_material', *args)

def cur_tableau_set_ambient_light(*args) -> None:
    """cur_tableau_set_ambient_light, red_fixed_point, green_fixed_point, blue_fixed_point"""
    record_op('cur_tableau_set_ambient_light', *args)

def cur_tableau_set_camera_position(*args) -> None:
    """cur_tableau_set_camera_position, position"""
    record_op('cur_tableau_set_camera_position', *args)

def cur_tableau_set_camera_parameters(*args) -> None:
    """cur_tableau_set_camera_parameters, is_perspective, camera_width_times_1000, camera_height_times_1000, camera_near_times_1000, camera_far_times_1000"""
    record_op('cur_tableau_set_camera_parameters', *args)

def cur_tableau_add_point_light(*args) -> None:
    """cur_tableau_add_point_light, position, red_fixed_point, green_fixed_point, blue_fixed_point"""
    record_op('cur_tableau_add_point_light', *args)

def cur_tableau_add_sun_light(*args) -> None:
    """cur_tableau_add_sun_light, position, red_fixed_point, green_fixed_point, blue_fixed_point"""
    record_op('cur_tableau_add_sun_light', *args)

def cur_tableau_add_mesh(*args) -> None:
    """cur_tableau_add_mesh, mesh_id, position, value_fixed_point, value_fixed_point"""
    record_op('cur_tableau_add_mesh', *args)

def cur_tableau_add_mesh_with_vertex_color(*args) -> None:
    """cur_tableau_add_mesh_with_vertex_color, mesh_id, position, value_fixed_point, value_fixed_point, value"""
    record_op('cur_tableau_add_mesh_with_vertex_color', *args)

def cur_tableau_add_map_icon(*args) -> None:
    """cur_tableau_add_map_icon, map_icon_id, position, value_fixed_point"""
    record_op('cur_tableau_add_map_icon', *args)

def cur_tableau_add_troop(*args) -> None:
    """cur_tableau_add_troop, troop_id, position, animation_id, instance_no"""
    record_op('cur_tableau_add_troop', *args)

def cur_tableau_add_horse(*args) -> None:
    """cur_tableau_add_horse, item_id, position, animation_id"""
    record_op('cur_tableau_add_horse', *args)

def cur_tableau_set_override_flags(*args) -> None:
    """cur_tableau_set_override_flags, value"""
    record_op('cur_tableau_set_override_flags', *args)

def cur_tableau_clear_override_items(*args) -> None:
    """cur_tableau_clear_override_items"""
    record_op('cur_tableau_clear_override_items', *args)

def cur_tableau_add_override_item(*args) -> None:
    """cur_tableau_add_override_item, item_kind_id"""
    record_op('cur_tableau_add_override_item', *args)

def cur_tableau_add_mesh_with_scale_and_vertex_color(*args) -> None:
    """cur_tableau_add_mesh_with_scale_and_vertex_color, mesh_id, position, scale_position, value_fixed_point, value"""
    record_op('cur_tableau_add_mesh_with_scale_and_vertex_color', *args)

def mission_cam_set_mode(*args) -> None:
    """mission_cam_set_mode, mission_cam_mode, duration-in-1/1000-seconds, value"""
    record_op('mission_cam_set_mode', *args)

def mission_get_time_speed(*args) -> None:
    """mission_get_time_speed, destination_fixed_point"""
    record_op('mission_get_time_speed', *args)

def mission_set_time_speed(*args) -> None:
    """mission_set_time_speed, value_fixed_point"""
    record_op('mission_set_time_speed', *args)

def mission_time_speed_move_to_value(*args) -> None:
    """mission_time_speed_move_to_value, value_fixed_point, duration-in-1/1000-seconds"""
    record_op('mission_time_speed_move_to_value', *args)

def mission_set_duel_mode(*args) -> None:
    """mission_set_duel_mode, value"""
    record_op('mission_set_duel_mode', *args)

def mission_cam_set_screen_color(*args) -> None:
    """mission_cam_set_screen_color, value"""
    record_op('mission_cam_set_screen_color', *args)

def mission_cam_animate_to_screen_color(*args) -> None:
    """mission_cam_animate_to_screen_color, value, duration-in-1/1000-seconds"""
    record_op('mission_cam_animate_to_screen_color', *args)

def mission_cam_get_position(*args) -> None:
    """mission_cam_get_position, position_register_no"""
    record_op('mission_cam_get_position', *args)

def mission_cam_set_position(*args) -> None:
    """mission_cam_set_position, position_register_no"""
    record_op('mission_cam_set_position', *args)

def mission_cam_animate_to_position(*args) -> None:
    """mission_cam_animate_to_position, position_register_no, duration-in-1/1000-seconds, value"""
    record_op('mission_cam_animate_to_position', *args)

def mission_cam_get_aperture(*args) -> None:
    """mission_cam_get_aperture, destination"""
    record_op('mission_cam_get_aperture', *args)

def mission_cam_set_aperture(*args) -> None:
    """mission_cam_set_aperture, value"""
    record_op('mission_cam_set_aperture', *args)

def mission_cam_animate_to_aperture(*args) -> None:
    """mission_cam_animate_to_aperture, value, duration-in-1/1000-seconds, value"""
    record_op('mission_cam_animate_to_aperture', *args)

def mission_cam_animate_to_position_and_aperture(*args) -> None:
    """mission_cam_animate_to_position_and_aperture, position_register_no, value, duration-in-1/1000-seconds, value"""
    record_op('mission_cam_animate_to_position_and_aperture', *args)

def mission_cam_set_target_agent(*args) -> None:
    """mission_cam_set_target_agent, agent_id, value"""
    record_op('mission_cam_set_target_agent', *args)

def mission_cam_clear_target_agent(*args) -> None:
    """mission_cam_clear_target_agent"""
    record_op('mission_cam_clear_target_agent', *args)

def mission_cam_set_animation(*args) -> None:
    """mission_cam_set_animation, anim_id"""
    record_op('mission_cam_set_animation', *args)

def talk_info_show(*args) -> None:
    """talk_info_show, hide_or_show"""
    record_op('talk_info_show', *args)

def talk_info_set_relation_bar(*args) -> None:
    """talk_info_set_relation_bar, value"""
    record_op('talk_info_set_relation_bar', *args)

def talk_info_set_line(*args) -> None:
    """talk_info_set_line, line_no, string_no"""
    record_op('talk_info_set_line', *args)

def set_background_mesh(*args) -> None:
    """set_background_mesh, mesh_id"""
    record_op('set_background_mesh', *args)

def set_game_menu_tableau_mesh(*args) -> None:
    """set_game_menu_tableau_mesh, tableau_material_id, value, position_register_no"""
    record_op('set_game_menu_tableau_mesh', *args)

def change_screen_return(*args) -> None:
    """change_screen_return"""
    record_op('change_screen_return', *args)

def change_screen_loot(*args) -> None:
    """change_screen_loot, troop_id"""
    record_op('change_screen_loot', *args)

def change_screen_trade(*args) -> None:
    """change_screen_trade, [troop_id]"""
    record_op('change_screen_trade', *args)

def change_screen_exchange_members(*args) -> None:
    """change_screen_exchange_members, [exchange_leader], [party_id]"""
    record_op('change_screen_exchange_members', *args)

def change_screen_trade_prisoners(*args) -> None:
    """change_screen_trade_prisoners"""
    record_op('change_screen_trade_prisoners', *args)

def change_screen_buy_mercenaries(*args) -> None:
    """change_screen_buy_mercenaries"""
    record_op('change_screen_buy_mercenaries', *args)

def change_screen_view_character(*args) -> None:
    """change_screen_view_character"""
    record_op('change_screen_view_character', *args)

def change_screen_training(*args) -> None:
    """change_screen_training"""
    record_op('change_screen_training', *args)

def change_screen_mission(*args) -> None:
    """change_screen_mission"""
    record_op('change_screen_mission', *args)

def change_screen_map_conversation(*args) -> None:
    """change_screen_map_conversation, troop_id"""
    record_op('change_screen_map_conversation', *args)

def change_screen_exchange_with_party(*args) -> None:
    """change_screen_exchange_with_party, party_id"""
    record_op('change_screen_exchange_with_party', *args)

def change_screen_equip_other(*args) -> None:
    """change_screen_equip_other, [troop_id]"""
    record_op('change_screen_equip_other', *args)

def change_screen_map(*args) -> None:
    """change_screen_map"""
    record_op('change_screen_map', *args)

def change_screen_notes(*args) -> None:
    """change_screen_notes, note_type, object_id"""
    record_op('change_screen_notes', *args)

def change_screen_quit(*args) -> None:
    """change_screen_quit"""
    record_op('change_screen_quit', *args)

def change_screen_give_members(*args) -> None:
    """change_screen_give_members, [party_id]"""
    record_op('change_screen_give_members', *args)

def change_screen_controls(*args) -> None:
    """change_screen_controls"""
    record_op('change_screen_controls', *args)

def change_screen_options(*args) -> None:
    """change_screen_options"""
    record_op('change_screen_options', *args)

def jump_to_menu(*args) -> None:
    """jump_to_menu, menu_id"""
    record_op('jump_to_menu', *args)

def disable_menu_option(*args) -> None:
    """disable_menu_option"""
    record_op('disable_menu_option', *args)

def agent_get_damage_modifier(*args) -> None:
    """agent_get_damage_modifier, destination, agent_id"""
    record_op('agent_get_damage_modifier', *args)

def agent_get_accuracy_modifier(*args) -> None:
    """agent_get_accuracy_modifier, destination, agent_id"""
    record_op('agent_get_accuracy_modifier', *args)

def agent_get_speed_modifier(*args) -> None:
    """agent_get_speed_modifier, destination, agent_id"""
    record_op('agent_get_speed_modifier', *args)

def agent_get_reload_speed_modifier(*args) -> None:
    """agent_get_reload_speed_modifier, destination, agent_id"""
    record_op('agent_get_reload_speed_modifier', *args)

def agent_get_use_speed_modifier(*args) -> None:
    """agent_get_use_speed_modifier, destination, agent_id"""
    record_op('agent_get_use_speed_modifier', *args)

def store_trigger_param(*args) -> None:
    """store_trigger_param, destination, trigger_param_no"""
    record_op('store_trigger_param', *args)

def store_trigger_param_1(*args) -> None:
    """store_trigger_param_1, destination"""
    record_op('store_trigger_param_1', *args)

def store_trigger_param_2(*args) -> None:
    """store_trigger_param_2, destination"""
    record_op('store_trigger_param_2', *args)

def store_trigger_param_3(*args) -> None:
    """store_trigger_param_3, destination"""
    record_op('store_trigger_param_3', *args)

def set_trigger_result(*args) -> None:
    """set_trigger_result, value"""
    record_op('set_trigger_result', *args)

def agent_get_bone_position(*args) -> None:
    """agent_get_bone_position, position_no, agent_no, bone_no, [local_or_global]"""
    record_op('agent_get_bone_position', *args)

def agent_ai_set_interact_with_player(*args) -> None:
    """agent_ai_set_interact_with_player, agent_no, value"""
    record_op('agent_ai_set_interact_with_player', *args)

def agent_ai_get_look_target(*args) -> None:
    """agent_ai_get_look_target, destination, agent_id"""
    record_op('agent_ai_get_look_target', *args)

def agent_ai_get_move_target(*args) -> None:
    """agent_ai_get_move_target, destination, agent_id"""
    record_op('agent_ai_get_move_target', *args)

def agent_ai_get_behavior_target(*args) -> None:
    """agent_ai_get_behavior_target, destination, agent_id"""
    record_op('agent_ai_get_behavior_target', *args)

def agent_ai_set_can_crouch(*args) -> None:
    """agent_ai_set_can_crouch, agent_id, value"""
    record_op('agent_ai_set_can_crouch', *args)

def agent_set_max_hit_points(*args) -> None:
    """agent_set_max_hit_points, agent_id, value, [absolute]"""
    record_op('agent_set_max_hit_points', *args)

def agent_set_damage_modifier(*args) -> None:
    """agent_set_damage_modifier, agent_id, value"""
    record_op('agent_set_damage_modifier', *args)

def agent_set_accuracy_modifier(*args) -> None:
    """agent_set_accuracy_modifier, agent_id, value"""
    record_op('agent_set_accuracy_modifier', *args)

def agent_set_speed_modifier(*args) -> None:
    """agent_set_speed_modifier, agent_id, value"""
    record_op('agent_set_speed_modifier', *args)

def agent_set_reload_speed_modifier(*args) -> None:
    """agent_set_reload_speed_modifier, agent_id, value"""
    record_op('agent_set_reload_speed_modifier', *args)

def agent_set_use_speed_modifier(*args) -> None:
    """agent_set_use_speed_modifier, agent_id, value"""
    record_op('agent_set_use_speed_modifier', *args)

def agent_set_visibility(*args) -> None:
    """agent_set_visibility, agent_id, value"""
    record_op('agent_set_visibility', *args)

def agent_get_crouch_mode(*args) -> None:
    """agent_get_crouch_mode, destination, agent_id"""
    record_op('agent_get_crouch_mode', *args)

def agent_set_crouch_mode(*args) -> None:
    """agent_set_crouch_mode, agent_id, value"""
    record_op('agent_set_crouch_mode', *args)

def agent_set_ranged_damage_modifier(*args) -> None:
    """agent_set_ranged_damage_modifier, agent_id, value"""
    record_op('agent_set_ranged_damage_modifier', *args)

def val_lshift(*args) -> None:
    """val_lshift, destination, value"""
    record_op('val_lshift', *args)

def val_rshift(*args) -> None:
    """val_rshift, destination, value"""
    record_op('val_rshift', *args)

def val_add(*args) -> None:
    """val_add, destination, value"""
    record_op('val_add', *args)

def val_sub(*args) -> None:
    """val_sub, destination, value"""
    record_op('val_sub', *args)

def val_mul(*args) -> None:
    """val_mul, destination, value"""
    record_op('val_mul', *args)

def val_div(*args) -> None:
    """val_div, destination, value"""
    record_op('val_div', *args)

def val_mod(*args) -> None:
    """val_mod, destination, value"""
    record_op('val_mod', *args)

def val_min(*args) -> None:
    """val_min, destination, value"""
    record_op('val_min', *args)

def val_max(*args) -> None:
    """val_max, destination, value"""
    record_op('val_max', *args)

def val_clamp(*args) -> None:
    """val_clamp, destination, lower_bound, upper_bound"""
    record_op('val_clamp', *args)

def val_abs(*args) -> None:
    """val_abs, destination"""
    record_op('val_abs', *args)

def val_or(*args) -> None:
    """val_or, destination, value"""
    record_op('val_or', *args)

def val_and(*args) -> None:
    """val_and, destination, value"""
    record_op('val_and', *args)

def store_or(*args) -> None:
    """store_or, destination, value, value"""
    record_op('store_or', *args)

def store_and(*args) -> None:
    """store_and, destination, value, value"""
    record_op('store_and', *args)

def store_mod(*args) -> None:
    """store_mod, destination, value, value"""
    record_op('store_mod', *args)

def store_add(*args) -> None:
    """store_add, destination, value, value"""
    record_op('store_add', *args)

def store_sub(*args) -> None:
    """store_sub, destination, value, value"""
    record_op('store_sub', *args)

def store_mul(*args) -> None:
    """store_mul, destination, value, value"""
    record_op('store_mul', *args)

def store_div(*args) -> None:
    """store_div, destination, value, value"""
    record_op('store_div', *args)

def set_fixed_point_multiplier(*args) -> None:
    """set_fixed_point_multiplier, value"""
    record_op('set_fixed_point_multiplier', *args)

def store_sqrt(*args) -> None:
    """store_sqrt, destination_fixed_point, value_fixed_point"""
    record_op('store_sqrt', *args)

def store_pow(*args) -> None:
    """store_pow, destination_fixed_point, value_fixed_point, power_fixed_point"""
    record_op('store_pow', *args)

def store_sin(*args) -> None:
    """store_sin, destination_fixed_point, value_fixed_point"""
    record_op('store_sin', *args)

def store_cos(*args) -> None:
    """store_cos, destination_fixed_point, value_fixed_point"""
    record_op('store_cos', *args)

def store_tan(*args) -> None:
    """store_tan, destination_fixed_point, value_fixed_point"""
    record_op('store_tan', *args)

def convert_to_fixed_point(*args) -> None:
    """convert_to_fixed_point, destination_fixed_point"""
    record_op('convert_to_fixed_point', *args)

def convert_from_fixed_point(*args) -> None:
    """convert_from_fixed_point, destination"""
    record_op('convert_from_fixed_point', *args)

def assign(*args) -> None:
    """assign, destination, value"""
    record_op('assign', *args)

def shuffle_range(*args) -> None:
    """shuffle_range, reg_no, reg_no"""
    record_op('shuffle_range', *args)

def store_random(*args) -> None:
    """store_random, destination, upper_range"""
    record_op('store_random', *args)

def store_random_in_range(*args) -> None:
    """store_random_in_range, destination, range_low, range_high"""
    record_op('store_random_in_range', *args)

def store_asin(*args) -> None:
    """store_asin, destination_fixed_point, value_fixed_point"""
    record_op('store_asin', *args)

def store_acos(*args) -> None:
    """store_acos, destination_fixed_point, value_fixed_point"""
    record_op('store_acos', *args)

def store_atan(*args) -> None:
    """store_atan, destination_fixed_point, value_fixed_point"""
    record_op('store_atan', *args)

def store_atan2(*args) -> None:
    """store_atan2, destination_fixed_point, y_fixed_point, x_fixed_point"""
    record_op('store_atan2', *args)

def store_troop_gold(*args) -> None:
    """store_troop_gold, destination, troop_id"""
    record_op('store_troop_gold', *args)

def store_num_free_stacks(*args) -> None:
    """store_num_free_stacks, destination, party_id"""
    record_op('store_num_free_stacks', *args)

def store_num_free_prisoner_stacks(*args) -> None:
    """store_num_free_prisoner_stacks, destination, party_id"""
    record_op('store_num_free_prisoner_stacks', *args)

def store_party_size(*args) -> None:
    """store_party_size, destination,[party_id]"""
    record_op('store_party_size', *args)

def store_party_size_wo_prisoners(*args) -> None:
    """store_party_size_wo_prisoners, destination, [party_id]"""
    record_op('store_party_size_wo_prisoners', *args)

def store_troop_kind_count(*args) -> None:
    """store_troop_kind_count, destination, troop_type_id"""
    record_op('store_troop_kind_count', *args)

def store_num_regular_prisoners(*args) -> None:
    """store_num_regular_prisoners, destination, party_id"""
    record_op('store_num_regular_prisoners', *args)

def store_troop_count_companions(*args) -> None:
    """store_troop_count_companions, destination, troop_id, [party_id]"""
    record_op('store_troop_count_companions', *args)

def store_troop_count_prisoners(*args) -> None:
    """store_troop_count_prisoners, destination, troop_id, [party_id]"""
    record_op('store_troop_count_prisoners', *args)

def store_item_kind_count(*args) -> None:
    """store_item_kind_count, destination, item_id, [troop_id]"""
    record_op('store_item_kind_count', *args)

def store_free_inventory_capacity(*args) -> None:
    """store_free_inventory_capacity, destination, [troop_id]"""
    record_op('store_free_inventory_capacity', *args)

def store_skill_level(*args) -> None:
    """store_skill_level, destination, skill_id, [troop_id]"""
    record_op('store_skill_level', *args)

def store_character_level(*args) -> None:
    """store_character_level, destination, [troop_id]"""
    record_op('store_character_level', *args)

def store_attribute_level(*args) -> None:
    """store_attribute_level, destination, troop_id, attribute_id"""
    record_op('store_attribute_level', *args)

def store_faction_of_troop(*args) -> None:
    """store_faction_of_troop, destination, troop_id"""
    record_op('store_faction_of_troop', *args)

def store_troop_health(*args) -> None:
    """store_troop_health, destination, troop_id, [absolute]"""
    record_op('store_troop_health', *args)

def store_proficiency_level(*args) -> None:
    """store_proficiency_level, destination, troop_id, attribute_id"""
    record_op('store_proficiency_level', *args)

def store_main_party_wounded(*args) -> None:
    """store_main_party_wounded, destination"""
    record_op('store_main_party_wounded', *args)

def store_relation(*args) -> None:
    """store_relation, destination, faction_id_1, faction_id_2"""
    record_op('store_relation', *args)

def set_conversation_speaker_troop(*args) -> None:
    """set_conversation_speaker_troop, troop_id"""
    record_op('set_conversation_speaker_troop', *args)

def set_conversation_speaker_agent(*args) -> None:
    """set_conversation_speaker_agent, agent_id"""
    record_op('set_conversation_speaker_agent', *args)

def store_conversation_agent(*args) -> None:
    """store_conversation_agent, destination"""
    record_op('store_conversation_agent', *args)

def store_conversation_troop(*args) -> None:
    """store_conversation_troop, destination"""
    record_op('store_conversation_troop', *args)

def store_partner_faction(*args) -> None:
    """store_partner_faction, destination"""
    record_op('store_partner_faction', *args)

def store_encountered_party(*args) -> None:
    """store_encountered_party, destination"""
    record_op('store_encountered_party', *args)

def store_encountered_party2(*args) -> None:
    """store_encountered_party2, destination"""
    record_op('store_encountered_party2', *args)

def store_faction_of_party(*args) -> None:
    """store_faction_of_party, destination, party_id"""
    record_op('store_faction_of_party', *args)

def set_encountered_party(*args) -> None:
    """set_encountered_party, party_no"""
    record_op('set_encountered_party', *args)

def store_current_scene(*args) -> None:
    """store_current_scene, destination"""
    record_op('store_current_scene', *args)

def store_zoom_amount(*args) -> None:
    """store_zoom_amount, destination_fixed_point"""
    record_op('store_zoom_amount', *args)

def set_zoom_amount(*args) -> None:
    """set_zoom_amount, value_fixed_point"""
    record_op('set_zoom_amount', *args)

def is_zoom_disabled(*args) -> None:
    """is_zoom_disabled"""
    record_op('is_zoom_disabled', *args)

def store_item_value(*args) -> None:
    """store_item_value, destination, item_id"""
    record_op('store_item_value', *args)

def store_troop_value(*args) -> None:
    """store_troop_value, destination, troop_id"""
    record_op('store_troop_value', *args)

def store_partner_quest(*args) -> None:
    """store_partner_quest, destination"""
    record_op('store_partner_quest', *args)

def store_random_quest_in_range(*args) -> None:
    """store_random_quest_in_range, destination, lower_bound, upper_bound"""
    record_op('store_random_quest_in_range', *args)

def store_random_troop_to_raise(*args) -> None:
    """store_random_troop_to_raise, destination, lower_bound, upper_bound"""
    record_op('store_random_troop_to_raise', *args)

def store_random_troop_to_capture(*args) -> None:
    """store_random_troop_to_capture, destination, lower_bound, upper_bound"""
    record_op('store_random_troop_to_capture', *args)

def store_random_party_in_range(*args) -> None:
    """store_random_party_in_range, destination, lower_bound, upper_bound"""
    record_op('store_random_party_in_range', *args)

def store01_random_parties_in_range(*args) -> None:
    """store01_random_parties_in_range, lower_bound, upper_bound"""
    record_op('store01_random_parties_in_range', *args)

def store_random_horse(*args) -> None:
    """store_random_horse, destination"""
    record_op('store_random_horse', *args)

def store_random_equipment(*args) -> None:
    """store_random_equipment, destination"""
    record_op('store_random_equipment', *args)

def store_random_armor(*args) -> None:
    """store_random_armor, destination"""
    record_op('store_random_armor', *args)

def store_quest_number(*args) -> None:
    """store_quest_number, destination, quest_id"""
    record_op('store_quest_number', *args)

def store_quest_item(*args) -> None:
    """store_quest_item, destination, item_id"""
    record_op('store_quest_item', *args)

def store_quest_troop(*args) -> None:
    """store_quest_troop, destination, troop_id"""
    record_op('store_quest_troop', *args)

def store_current_hours(*args) -> None:
    """store_current_hours, destination"""
    record_op('store_current_hours', *args)

def store_time_of_day(*args) -> None:
    """store_time_of_day, destination"""
    record_op('store_time_of_day', *args)

def store_current_day(*args) -> None:
    """store_current_day, destination"""
    record_op('store_current_day', *args)

def is_currently_night(*args) -> None:
    """is_currently_night"""
    record_op('is_currently_night', *args)

def store_distance_to_party_from_party(*args) -> None:
    """store_distance_to_party_from_party, destination, party_id, party_id"""
    record_op('store_distance_to_party_from_party', *args)

def get_party_ai_behavior(*args) -> None:
    """get_party_ai_behavior, destination, party_id"""
    record_op('get_party_ai_behavior', *args)

def get_party_ai_object(*args) -> None:
    """get_party_ai_object, destination, party_id"""
    record_op('get_party_ai_object', *args)

def party_get_ai_target_position(*args) -> None:
    """party_get_ai_target_position, position, party_id"""
    record_op('party_get_ai_target_position', *args)

def get_party_ai_current_behavior(*args) -> None:
    """get_party_ai_current_behavior, destination, party_id"""
    record_op('get_party_ai_current_behavior', *args)

def get_party_ai_current_object(*args) -> None:
    """get_party_ai_current_object, destination, party_id"""
    record_op('get_party_ai_current_object', *args)

def store_num_parties_created(*args) -> None:
    """store_num_parties_created, destination, party_template_id"""
    record_op('store_num_parties_created', *args)

def store_num_parties_destroyed(*args) -> None:
    """store_num_parties_destroyed, destination, party_template_id"""
    record_op('store_num_parties_destroyed', *args)

def store_num_parties_destroyed_by_player(*args) -> None:
    """store_num_parties_destroyed_by_player, destination, party_template_id"""
    record_op('store_num_parties_destroyed_by_player', *args)

def store_num_parties_of_template(*args) -> None:
    """store_num_parties_of_template, destination, party_template_id"""
    record_op('store_num_parties_of_template', *args)

def store_random_party_of_template(*args) -> None:
    """store_random_party_of_template, destination, party_template_id"""
    record_op('store_random_party_of_template', *args)

def str_is_empty(*args) -> None:
    """str_is_empty, string_register"""
    record_op('str_is_empty', *args)

def str_clear(*args) -> None:
    """str_clear, string_register"""
    record_op('str_clear', *args)

def str_store_string(*args) -> None:
    """str_store_string, string_register, string_id"""
    record_op('str_store_string', *args)

def str_store_string_reg(*args) -> None:
    """str_store_string_reg, string_register, string_no"""
    record_op('str_store_string_reg', *args)

def str_store_troop_name(*args) -> None:
    """str_store_troop_name, string_register, troop_id"""
    record_op('str_store_troop_name', *args)

def str_store_troop_name_plural(*args) -> None:
    """str_store_troop_name_plural, string_register, troop_id"""
    record_op('str_store_troop_name_plural', *args)

def str_store_troop_name_by_count(*args) -> None:
    """str_store_troop_name_by_count, string_register, troop_id, number"""
    record_op('str_store_troop_name_by_count', *args)

def str_store_item_name(*args) -> None:
    """str_store_item_name, string_register, item_id"""
    record_op('str_store_item_name', *args)

def str_store_item_name_plural(*args) -> None:
    """str_store_item_name_plural, string_register, item_id"""
    record_op('str_store_item_name_plural', *args)

def str_store_item_name_by_count(*args) -> None:
    """str_store_item_name_by_count, string_register, item_id"""
    record_op('str_store_item_name_by_count', *args)

def str_store_party_name(*args) -> None:
    """str_store_party_name, string_register, party_id"""
    record_op('str_store_party_name', *args)

def str_store_agent_name(*args) -> None:
    """str_store_agent_name, string_register, agent_id"""
    record_op('str_store_agent_name', *args)

def str_store_faction_name(*args) -> None:
    """str_store_faction_name, string_register, faction_id"""
    record_op('str_store_faction_name', *args)

def str_store_quest_name(*args) -> None:
    """str_store_quest_name, string_register, quest_id"""
    record_op('str_store_quest_name', *args)

def str_store_info_page_name(*args) -> None:
    """str_store_info_page_name, string_register, info_page_id"""
    record_op('str_store_info_page_name', *args)

def str_store_date(*args) -> None:
    """str_store_date, string_register, number_of_hours_to_add_to_the_current_date"""
    record_op('str_store_date', *args)

def str_store_troop_name_link(*args) -> None:
    """str_store_troop_name_link, string_register, troop_id"""
    record_op('str_store_troop_name_link', *args)

def str_store_party_name_link(*args) -> None:
    """str_store_party_name_link, string_register, party_id"""
    record_op('str_store_party_name_link', *args)

def str_store_faction_name_link(*args) -> None:
    """str_store_faction_name_link, string_register, faction_id"""
    record_op('str_store_faction_name_link', *args)

def str_store_quest_name_link(*args) -> None:
    """str_store_quest_name_link, string_register, quest_id"""
    record_op('str_store_quest_name_link', *args)

def str_store_info_page_name_link(*args) -> None:
    """str_store_info_page_name_link, string_register, info_page_id"""
    record_op('str_store_info_page_name_link', *args)

def str_store_class_name(*args) -> None:
    """str_store_class_name, string_register, class_id"""
    record_op('str_store_class_name', *args)

def str_store_player_username(*args) -> None:
    """str_store_player_username, string_register, player_no, [force_real]"""
    record_op('str_store_player_username', *args)

def str_store_server_password(*args) -> None:
    """str_store_server_password, string_register"""
    record_op('str_store_server_password', *args)

def str_store_server_name(*args) -> None:
    """str_store_server_name, string_register"""
    record_op('str_store_server_name', *args)

def str_store_welcome_message(*args) -> None:
    """str_store_welcome_message, string_register"""
    record_op('str_store_welcome_message', *args)

def str_encode_url(*args) -> None:
    """str_encode_url, string_register"""
    record_op('str_encode_url', *args)

def store_remaining_team_no(*args) -> None:
    """store_remaining_team_no, destination"""
    record_op('store_remaining_team_no', *args)

def store_mission_timer_a_msec(*args) -> None:
    """store_mission_timer_a_msec, destination"""
    record_op('store_mission_timer_a_msec', *args)

def store_mission_timer_b_msec(*args) -> None:
    """store_mission_timer_b_msec, destination"""
    record_op('store_mission_timer_b_msec', *args)

def store_mission_timer_c_msec(*args) -> None:
    """store_mission_timer_c_msec, destination"""
    record_op('store_mission_timer_c_msec', *args)

def store_mission_timer_a(*args) -> None:
    """store_mission_timer_a, destination"""
    record_op('store_mission_timer_a', *args)

def store_mission_timer_b(*args) -> None:
    """store_mission_timer_b, destination"""
    record_op('store_mission_timer_b', *args)

def store_mission_timer_c(*args) -> None:
    """store_mission_timer_c, destination"""
    record_op('store_mission_timer_c', *args)

def reset_mission_timer_a(*args) -> None:
    """reset_mission_timer_a"""
    record_op('reset_mission_timer_a', *args)

def reset_mission_timer_b(*args) -> None:
    """reset_mission_timer_b"""
    record_op('reset_mission_timer_b', *args)

def reset_mission_timer_c(*args) -> None:
    """reset_mission_timer_c"""
    record_op('reset_mission_timer_c', *args)

def set_cheer_at_no_enemy(*args) -> None:
    """set_cheer_at_no_enemy, value"""
    record_op('set_cheer_at_no_enemy', *args)

def store_enemy_count(*args) -> None:
    """store_enemy_count, destination"""
    record_op('store_enemy_count', *args)

def store_friend_count(*args) -> None:
    """store_friend_count, destination"""
    record_op('store_friend_count', *args)

def store_ally_count(*args) -> None:
    """store_ally_count, destination"""
    record_op('store_ally_count', *args)

def store_defender_count(*args) -> None:
    """store_defender_count, destination"""
    record_op('store_defender_count', *args)

def store_attacker_count(*args) -> None:
    """store_attacker_count, destination"""
    record_op('store_attacker_count', *args)

def store_normalized_team_count(*args) -> None:
    """store_normalized_team_count, destination, team_no"""
    record_op('store_normalized_team_count', *args)

def set_postfx(*args) -> None:
    """set_postfx, postfx_params-ID"""
    record_op('set_postfx', *args)

def set_river_shader_to_mud(*args) -> None:
    """set_river_shader_to_mud, ???"""
    record_op('set_river_shader_to_mud', *args)

def show_troop_details(*args) -> None:
    """show_troop_details, troop_id, position, troop_price"""
    record_op('show_troop_details', *args)

def set_skybox(*args) -> None:
    """set_skybox, non_hdr_skybox_index, hdr_skybox_index"""
    record_op('set_skybox', *args)

def set_startup_sun_light(*args) -> None:
    """set_startup_sun_light, r, g, b"""
    record_op('set_startup_sun_light', *args)

def set_startup_ambient_light(*args) -> None:
    """set_startup_ambient_light, r, g, b"""
    record_op('set_startup_ambient_light', *args)

def set_startup_ground_ambient_light(*args) -> None:
    """set_startup_ground_ambient_light, r, g, b"""
    record_op('set_startup_ground_ambient_light', *args)

def rebuild_shadow_map(*args) -> None:
    """rebuild_shadow_map"""
    record_op('rebuild_shadow_map', *args)

def get_startup_sun_light(*args) -> None:
    """get_startup_sun_light, position_no"""
    record_op('get_startup_sun_light', *args)

def get_startup_ambient_light(*args) -> None:
    """get_startup_ambient_light, position_no"""
    record_op('get_startup_ambient_light', *args)

def get_startup_ground_ambient_light(*args) -> None:
    """get_startup_ground_ambient_light, position_no"""
    record_op('get_startup_ground_ambient_light', *args)

def set_shader_param_int(*args) -> None:
    """set_shader_param_int, parameter_name, value"""
    record_op('set_shader_param_int', *args)

def set_shader_param_float(*args) -> None:
    """set_shader_param_float, parameter_name, value_fixed_point"""
    record_op('set_shader_param_float', *args)

def set_shader_param_float4(*args) -> None:
    """set_shader_param_float4, parameter_name, valuex, valuey, valuez, valuew"""
    record_op('set_shader_param_float4', *args)

def set_shader_param_float4x4(*args) -> None:
    """set_shader_param_float4x4, parameter_name, [0][0], [0][1], [0][2], [1][0], [1][1], [1][2], [2][0], [2][1], [2][2], [3][0], [3][1], [3][2]"""
    record_op('set_shader_param_float4x4', *args)

def prop_instance_deform_to_time(*args) -> None:
    """prop_instance_deform_to_time, prop_instance_no, value"""
    record_op('prop_instance_deform_to_time', *args)

def prop_instance_deform_in_range(*args) -> None:
    """prop_instance_deform_in_range, prop_instance_no, start_frame, end_frame, duration-in-1/1000-seconds"""
    record_op('prop_instance_deform_in_range', *args)

def prop_instance_deform_in_cycle_loop(*args) -> None:
    """prop_instance_deform_in_cycle_loop, prop_instance_no, start_frame, end_frame, duration-in-1/1000-seconds"""
    record_op('prop_instance_deform_in_cycle_loop', *args)

def prop_instance_get_current_deform_progress(*args) -> None:
    """prop_instance_get_current_deform_progress, destination, prop_instance_no"""
    record_op('prop_instance_get_current_deform_progress', *args)

def prop_instance_get_current_deform_frame(*args) -> None:
    """prop_instance_get_current_deform_frame, destination, prop_instance_no"""
    record_op('prop_instance_get_current_deform_frame', *args)

def prop_instance_set_material(*args) -> None:
    """prop_instance_set_material, prop_instance_no, sub_mesh_no, string_register"""
    record_op('prop_instance_set_material', *args)

def agent_ai_get_num_cached_enemies(*args) -> None:
    """agent_ai_get_num_cached_enemies, destination, agent_no"""
    record_op('agent_ai_get_num_cached_enemies', *args)

def agent_ai_get_cached_enemy(*args) -> None:
    """agent_ai_get_cached_enemy, destination, agent_no, cache_index"""
    record_op('agent_ai_get_cached_enemy', *args)

def item_get_weight(*args) -> None:
    """item_get_weight, destination_fixed_point, item_kind_no"""
    record_op('item_get_weight', *args)

def item_get_value(*args) -> None:
    """item_get_value, destination, item_kind_no"""
    record_op('item_get_value', *args)

def item_get_difficulty(*args) -> None:
    """item_get_difficulty, destination, item_kind_no"""
    record_op('item_get_difficulty', *args)

def item_get_head_armor(*args) -> None:
    """item_get_head_armor, destination, item_kind_no"""
    record_op('item_get_head_armor', *args)

def item_get_body_armor(*args) -> None:
    """item_get_body_armor, destination, item_kind_no"""
    record_op('item_get_body_armor', *args)

def item_get_leg_armor(*args) -> None:
    """item_get_leg_armor, destination, item_kind_no"""
    record_op('item_get_leg_armor', *args)

def item_get_hit_points(*args) -> None:
    """item_get_hit_points, destination, item_kind_no"""
    record_op('item_get_hit_points', *args)

def item_get_weapon_length(*args) -> None:
    """item_get_weapon_length, destination, item_kind_no"""
    record_op('item_get_weapon_length', *args)

def item_get_speed_rating(*args) -> None:
    """item_get_speed_rating, destination, item_kind_no"""
    record_op('item_get_speed_rating', *args)

def item_get_missile_speed(*args) -> None:
    """item_get_missile_speed, destination, item_kind_no"""
    record_op('item_get_missile_speed', *args)

def item_get_max_ammo(*args) -> None:
    """item_get_max_ammo, destination, item_kind_no"""
    record_op('item_get_max_ammo', *args)

def item_get_accuracy(*args) -> None:
    """item_get_accuracy, destination, item_kind_no"""
    record_op('item_get_accuracy', *args)

def item_get_shield_height(*args) -> None:
    """item_get_shield_height, destination_fixed_point, item_kind_no"""
    record_op('item_get_shield_height', *args)

def item_get_horse_scale(*args) -> None:
    """item_get_horse_scale, destination_fixed_point, item_kind_no"""
    record_op('item_get_horse_scale', *args)

def item_get_horse_speed(*args) -> None:
    """item_get_horse_speed, destination, item_kind_no"""
    record_op('item_get_horse_speed', *args)

def item_get_horse_maneuver(*args) -> None:
    """item_get_horse_maneuver, destination, item_kind_no"""
    record_op('item_get_horse_maneuver', *args)

def item_get_food_quality(*args) -> None:
    """item_get_food_quality, destination, item_kind_no"""
    record_op('item_get_food_quality', *args)

def item_get_abundance(*args) -> None:
    """item_get_abundance, destination, item_kind_no"""
    record_op('item_get_abundance', *args)

def item_get_thrust_damage(*args) -> None:
    """item_get_thrust_damage, destination, item_kind_no"""
    record_op('item_get_thrust_damage', *args)

def item_get_thrust_damage_type(*args) -> None:
    """item_get_thrust_damage_type, destination, item_kind_no"""
    record_op('item_get_thrust_damage_type', *args)

def item_get_swing_damage(*args) -> None:
    """item_get_swing_damage, destination, item_kind_no"""
    record_op('item_get_swing_damage', *args)

def item_get_swing_damage_type(*args) -> None:
    """item_get_swing_damage_type, destination, item_kind_no"""
    record_op('item_get_swing_damage_type', *args)

def item_get_horse_charge_damage(*args) -> None:
    """item_get_horse_charge_damage, destination, item_kind_no"""
    record_op('item_get_horse_charge_damage', *args)

def item_has_property(*args) -> None:
    """item_has_property, item_kind_no, property"""
    record_op('item_has_property', *args)

def item_has_capability(*args) -> None:
    """item_has_capability, item_kind_no, capability"""
    record_op('item_has_capability', *args)

def item_has_modifier(*args) -> None:
    """item_has_modifier, item_kind_no, item_modifier_no"""
    record_op('item_has_modifier', *args)

def item_has_faction(*args) -> None:
    """item_has_faction, item_kind_no, faction_no"""
    record_op('item_has_faction', *args)

def str_store_player_face_keys(*args) -> None:
    """str_store_player_face_keys, string_no, player_id"""
    record_op('str_store_player_face_keys', *args)

def player_set_face_keys(*args) -> None:
    """player_set_face_keys, player_id, string_no"""
    record_op('player_set_face_keys', *args)

def str_store_agent_face_keys(*args) -> None:
    """str_store_agent_face_keys, string_no, agent_id"""
    record_op('str_store_agent_face_keys', *args)

def str_store_troop_face_keys(*args) -> None:
    """str_store_troop_face_keys, string_no, troop_no, [alt]"""
    record_op('str_store_troop_face_keys', *args)

def troop_set_face_keys(*args) -> None:
    """troop_set_face_keys, troop_no, string_no, [alt]"""
    record_op('troop_set_face_keys', *args)

def face_keys_get_hair(*args) -> None:
    """face_keys_get_hair, destination, string_no"""
    record_op('face_keys_get_hair', *args)

def face_keys_set_hair(*args) -> None:
    """face_keys_set_hair, string_no, value"""
    record_op('face_keys_set_hair', *args)

def face_keys_get_beard(*args) -> None:
    """face_keys_get_beard, destination, string_no"""
    record_op('face_keys_get_beard', *args)

def face_keys_set_beard(*args) -> None:
    """face_keys_set_beard, string_no, value"""
    record_op('face_keys_set_beard', *args)

def face_keys_get_face_texture(*args) -> None:
    """face_keys_get_face_texture, destination, string_no"""
    record_op('face_keys_get_face_texture', *args)

def face_keys_set_face_texture(*args) -> None:
    """face_keys_set_face_texture, string_no, value"""
    record_op('face_keys_set_face_texture', *args)

def face_keys_get_hair_texture(*args) -> None:
    """face_keys_get_hair_texture, destination, string_no"""
    record_op('face_keys_get_hair_texture', *args)

def face_keys_set_hair_texture(*args) -> None:
    """face_keys_set_hair_texture, string_no, value"""
    record_op('face_keys_set_hair_texture', *args)

def face_keys_get_hair_color(*args) -> None:
    """face_keys_get_hair_color, destination, string_no"""
    record_op('face_keys_get_hair_color', *args)

def face_keys_set_hair_color(*args) -> None:
    """face_keys_set_hair_color, string_no, value"""
    record_op('face_keys_set_hair_color', *args)

def face_keys_get_age(*args) -> None:
    """face_keys_get_age, destination, string_no"""
    record_op('face_keys_get_age', *args)

def face_keys_set_age(*args) -> None:
    """face_keys_set_age, string_no, value"""
    record_op('face_keys_set_age', *args)

def face_keys_get_skin_color(*args) -> None:
    """face_keys_get_skin_color, destination, string_no"""
    record_op('face_keys_get_skin_color', *args)

def face_keys_set_skin_color(*args) -> None:
    """face_keys_set_skin_color, string_no, value"""
    record_op('face_keys_set_skin_color', *args)

def face_keys_get_morph_key(*args) -> None:
    """face_keys_get_morph_key, destination, string_no, key_no"""
    record_op('face_keys_get_morph_key', *args)

def face_keys_set_morph_key(*args) -> None:
    """face_keys_set_morph_key, string_no, key_no, value"""
    record_op('face_keys_set_morph_key', *args)

def val_shr(*args) -> None:
    """val_shr, value, shift"""
    record_op('val_shr', *args)

def store_shr(*args) -> None:
    """store_shr, destination, value, shift"""
    record_op('store_shr', *args)

def val_lshr(*args) -> None:
    """val_lshr, value, shift"""
    record_op('val_lshr', *args)

def store_lshr(*args) -> None:
    """store_lshr, destination, value, shift"""
    record_op('store_lshr', *args)

def val_shl(*args) -> None:
    """val_shl, value, shift"""
    record_op('val_shl', *args)

def store_shl(*args) -> None:
    """store_shl, destination, value, shift"""
    record_op('store_shl', *args)

def val_xor(*args) -> None:
    """val_xor, value1, value2"""
    record_op('val_xor', *args)

def store_xor(*args) -> None:
    """store_xor, destination, value1, value2"""
    record_op('store_xor', *args)

def val_not(*args) -> None:
    """val_not, value"""
    record_op('val_not', *args)

def store_not(*args) -> None:
    """store_not, destination, value"""
    record_op('store_not', *args)

def player_set_skin(*args) -> None:
    """player_set_skin, player_no, skin_no"""
    record_op('player_set_skin', *args)

def player_stop_controlling_agent(*args) -> None:
    """player_stop_controlling_agent, player_no"""
    record_op('player_stop_controlling_agent', *args)

def player_set_banner_id(*args) -> None:
    """player_set_banner_id, player_no, banner_no"""
    record_op('player_set_banner_id', *args)

def player_set_username(*args) -> None:
    """player_set_username, player_no, string_no"""
    record_op('player_set_username', *args)

def player_temp_ban(*args) -> None:
    """player_temp_ban, player_no, ban_time"""
    record_op('player_temp_ban', *args)

def player_get_wse2_version(*args) -> None:
    """player_get_wse2_version, destination, player_no"""
    record_op('player_get_wse2_version', *args)

def player_get_party_id(*args) -> None:
    """player_get_party_id, destination, player_no"""
    record_op('player_get_party_id', *args)

def player_set_party_id(*args) -> None:
    """player_set_party_id, player_no, party_no"""
    record_op('player_set_party_id', *args)

def player_get_anticheat_stat(*args) -> None:
    """player_get_anticheat_stat, destination, player_no, stat_no"""
    record_op('player_get_anticheat_stat', *args)

def player_anticheat_report(*args) -> None:
    """player_anticheat_report, player_no, value"""
    record_op('player_anticheat_report', *args)

def register_get(*args) -> None:
    """register_get, destination, index"""
    record_op('register_get', *args)

def register_set(*args) -> None:
    """register_set, index, value"""
    record_op('register_set', *args)

def store_wse_version(*args) -> None:
    """store_wse_version, destination, component"""
    record_op('store_wse_version', *args)

def item_slot_gt(*args) -> None:
    """item_slot_gt, item_kind_no, slot_no, value"""
    record_op('item_slot_gt', *args)

def party_template_slot_gt(*args) -> None:
    """party_template_slot_gt, party_template_no, slot_no, value"""
    record_op('party_template_slot_gt', *args)

def troop_slot_gt(*args) -> None:
    """troop_slot_gt, troop_no, slot_no, value"""
    record_op('troop_slot_gt', *args)

def faction_slot_gt(*args) -> None:
    """faction_slot_gt, faction_no, slot_no, value"""
    record_op('faction_slot_gt', *args)

def quest_slot_gt(*args) -> None:
    """quest_slot_gt, quest_no, slot_no, value"""
    record_op('quest_slot_gt', *args)

def scene_slot_gt(*args) -> None:
    """scene_slot_gt, site_no, slot_no, value"""
    record_op('scene_slot_gt', *args)

def party_slot_gt(*args) -> None:
    """party_slot_gt, party_no, slot_no, value"""
    record_op('party_slot_gt', *args)

def player_slot_gt(*args) -> None:
    """player_slot_gt, player_no, slot_no, value"""
    record_op('player_slot_gt', *args)

def team_slot_gt(*args) -> None:
    """team_slot_gt, team_no, slot_no, value"""
    record_op('team_slot_gt', *args)

def agent_slot_gt(*args) -> None:
    """agent_slot_gt, agent_no, slot_no, value"""
    record_op('agent_slot_gt', *args)

def scene_prop_slot_gt(*args) -> None:
    """scene_prop_slot_gt, prop_instance_no, slot_no, value"""
    record_op('scene_prop_slot_gt', *args)

def store_current_trigger(*args) -> None:
    """store_current_trigger, destination"""
    record_op('store_current_trigger', *args)

def return_values(*args) -> None:
    """return_values, [value_1], [value_2], [value_3], [value_4], [value_5], [value_6], [value_7], [value_8], [value_9], [value_10], [value_11], [value_12], [value_13], [value_14], [value_15], [value_16]"""
    record_op('return_values', *args)

def store_num_return_values(*args) -> None:
    """store_num_return_values, destination"""
    record_op('store_num_return_values', *args)

def store_return_value(*args) -> None:
    """store_return_value, destination, [value]"""
    record_op('store_return_value', *args)

def set_forced_lod(*args) -> None:
    """set_forced_lod, lod_level"""
    record_op('set_forced_lod', *args)

def send_message_to_url_advanced(*args) -> None:
    """send_message_to_url_advanced, url_string, user_agent_string, [success_callback_script_no], [failure_callback_script_no], [skip_parsing], [timeout]"""
    record_op('send_message_to_url_advanced', *args)

def mtsrand(*args) -> None:
    """mtsrand, value"""
    record_op('mtsrand', *args)

def mtrand(*args) -> None:
    """mtrand, destination, min, max"""
    record_op('mtrand', *args)

def get_time(*args) -> None:
    """get_time, destination, [local]"""
    record_op('get_time', *args)

def order_flag_is_active(*args) -> None:
    """order_flag_is_active"""
    record_op('order_flag_is_active', *args)

def play_bink_file(*args) -> None:
    """play_bink_file, path_from_module_directory, [duration_in_ms]"""
    record_op('play_bink_file', *args)

def process_advanced_url_messages(*args) -> None:
    """process_advanced_url_messages"""
    record_op('process_advanced_url_messages', *args)

def sleep_ms(*args) -> None:
    """sleep_ms, time"""
    record_op('sleep_ms', *args)

def timer_reset(*args) -> None:
    """timer_reset, timer_register_no, [use_game_time]"""
    record_op('timer_reset', *args)

def timer_get_elapsed_time(*args) -> None:
    """timer_get_elapsed_time, destination, timer_register_no"""
    record_op('timer_get_elapsed_time', *args)

def shell_open_url(*args) -> None:
    """shell_open_url, url"""
    record_op('shell_open_url', *args)

def set_main_party(*args) -> None:
    """set_main_party, party_no"""
    record_op('set_main_party', *args)

def get_main_party(*args) -> None:
    """get_main_party, destination"""
    record_op('get_main_party', *args)

def make_screenshot(*args) -> None:
    """make_screenshot, format, file"""
    record_op('make_screenshot', *args)

def send_post_message_to_url_advanced(*args) -> None:
    """send_post_message_to_url_advanced, url_string, user_agent_string, post_data, [success_callback_script_no], [failure_callback_script_no], [skip_parsing], [timeout]"""
    record_op('send_post_message_to_url_advanced', *args)

def set_random_seed(*args) -> None:
    """set_random_seed, value"""
    record_op('set_random_seed', *args)

def store_application_time(*args) -> None:
    """store_application_time, destination"""
    record_op('store_application_time', *args)

def is_party_skill(*args) -> None:
    """is_party_skill, skill_no"""
    record_op('is_party_skill', *args)

def get_campaign_time(*args) -> None:
    """get_campaign_time, destination"""
    record_op('get_campaign_time', *args)

def set_campaign_time(*args) -> None:
    """set_campaign_time, value"""
    record_op('set_campaign_time', *args)

def get_mouse_map_coordinates(*args) -> None:
    """get_mouse_map_coordinates, position_register"""
    record_op('get_mouse_map_coordinates', *args)

def profiler_start(*args) -> None:
    """profiler_start"""
    record_op('profiler_start', *args)

def profiler_stop(*args) -> None:
    """profiler_stop"""
    record_op('profiler_stop', *args)

def profiler_is_recording(*args) -> None:
    """profiler_is_recording"""
    record_op('profiler_is_recording', *args)

def profiler_mark(*args) -> None:
    """profiler_mark, string_1"""
    record_op('profiler_mark', *args)

def conversation_screen_auto_update_choice(*args) -> None:
    """conversation_screen_auto_update_choice"""
    record_op('conversation_screen_auto_update_choice', *args)

def show_hud(*args) -> None:
    """show_hud, value"""
    record_op('show_hud', *args)

def game_key_get_key(*args) -> None:
    """game_key_get_key, destination, game_key_no, [alternative], [modifier]"""
    record_op('game_key_get_key', *args)

def key_released(*args) -> None:
    """key_released, key, [bypass_console_check]"""
    record_op('key_released', *args)

def game_key_released(*args) -> None:
    """game_key_released, game_key_no, [bypass_console_check]"""
    record_op('game_key_released', *args)

def dict_create(*args) -> None:
    """dict_create, destination"""
    record_op('dict_create', *args)

def dict_free(*args) -> None:
    """dict_free, dict"""
    record_op('dict_free', *args)

def dict_load_file(*args) -> None:
    """dict_load_file, dict, file, [mode], [ini]"""
    record_op('dict_load_file', *args)

def dict_load_dict(*args) -> None:
    """dict_load_dict, dict_1, dict_2, [mode]"""
    record_op('dict_load_dict', *args)

def dict_save(*args) -> None:
    """dict_save, dict, file, [ini]"""
    record_op('dict_save', *args)

def dict_clear(*args) -> None:
    """dict_clear, dict"""
    record_op('dict_clear', *args)

def dict_is_empty(*args) -> None:
    """dict_is_empty, dict"""
    record_op('dict_is_empty', *args)

def dict_has_key(*args) -> None:
    """dict_has_key, dict, key"""
    record_op('dict_has_key', *args)

def dict_get_size(*args) -> None:
    """dict_get_size, destination, dict"""
    record_op('dict_get_size', *args)

def dict_delete_file(*args) -> None:
    """dict_delete_file, file, [ini]"""
    record_op('dict_delete_file', *args)

def dict_get_str(*args) -> None:
    """dict_get_str, string_register, dict, key, [default]"""
    record_op('dict_get_str', *args)

def dict_get_int(*args) -> None:
    """dict_get_int, destination, dict, key, [default]"""
    record_op('dict_get_int', *args)

def dict_set_str(*args) -> None:
    """dict_set_str, dict, key, string_no"""
    record_op('dict_set_str', *args)

def dict_set_int(*args) -> None:
    """dict_set_int, dict, key, value"""
    record_op('dict_set_int', *args)

def dict_get_key_by_iterator(*args) -> None:
    """dict_get_key_by_iterator, string_register, dict, iterator"""
    record_op('dict_get_key_by_iterator', *args)

def dict_get_pos(*args) -> None:
    """dict_get_pos, position_register, dict, key, [default_position_register]"""
    record_op('dict_get_pos', *args)

def dict_set_pos(*args) -> None:
    """dict_set_pos, dict, key, position_register"""
    record_op('dict_set_pos', *args)

def dict_load_file_json(*args) -> None:
    """dict_load_file_json, dict, file, [mode]"""
    record_op('dict_load_file_json', *args)

def dict_save_json(*args) -> None:
    """dict_save_json, dict, file"""
    record_op('dict_save_json', *args)

def dict_from_url_encoded_json(*args) -> None:
    """dict_from_url_encoded_json, dict, string, [mode]"""
    record_op('dict_from_url_encoded_json', *args)

def dict_to_url_encoded_json(*args) -> None:
    """dict_to_url_encoded_json, string_register, dict"""
    record_op('dict_to_url_encoded_json', *args)

def dict_erase(*args) -> None:
    """dict_erase, dict, key"""
    record_op('dict_erase', *args)

def dict_delete_file_json(*args) -> None:
    """dict_delete_file_json, file"""
    record_op('dict_delete_file_json', *args)

def agent_get_item_modifier(*args) -> None:
    """agent_get_item_modifier, destination, agent_no"""
    record_op('agent_get_item_modifier', *args)

def agent_get_item_slot_modifier(*args) -> None:
    """agent_get_item_slot_modifier, destination, agent_no, item_slot_no"""
    record_op('agent_get_item_slot_modifier', *args)

def agent_get_animation_progress(*args) -> None:
    """agent_get_animation_progress, destination, agent_no, [channel_no]"""
    record_op('agent_get_animation_progress', *args)

def agent_get_dna(*args) -> None:
    """agent_get_dna, destination, agent_no"""
    record_op('agent_get_dna', *args)

def agent_get_ground_scene_prop(*args) -> None:
    """agent_get_ground_scene_prop, destination, agent_no"""
    record_op('agent_get_ground_scene_prop', *args)

def agent_set_item_slot_ammo(*args) -> None:
    """agent_set_item_slot_ammo, agent_no, item_slot_no, value"""
    record_op('agent_set_item_slot_ammo', *args)

def agent_get_item_slot_hit_points(*args) -> None:
    """agent_get_item_slot_hit_points, destination, agent_no, item_slot_no"""
    record_op('agent_get_item_slot_hit_points', *args)

def agent_set_item_slot_hit_points(*args) -> None:
    """agent_set_item_slot_hit_points, agent_no, item_slot_no, value"""
    record_op('agent_set_item_slot_hit_points', *args)

def agent_get_wielded_item_slot_no(*args) -> None:
    """agent_get_wielded_item_slot_no, destination, agent_no, [hand_no]"""
    record_op('agent_get_wielded_item_slot_no', *args)

def agent_get_scale(*args) -> None:
    """agent_get_scale, destination_fixed_point, agent_no"""
    record_op('agent_get_scale', *args)

def agent_set_forced_lod(*args) -> None:
    """agent_set_forced_lod, agent_no, lod_level"""
    record_op('agent_set_forced_lod', *args)

def agent_get_item_slot_flags(*args) -> None:
    """agent_get_item_slot_flags, destination, agent_no, item_slot_no"""
    record_op('agent_get_item_slot_flags', *args)

def agent_ai_get_move_target_position(*args) -> None:
    """agent_ai_get_move_target_position, position_register, agent_no"""
    record_op('agent_ai_get_move_target_position', *args)

def agent_set_horse(*args) -> None:
    """agent_set_horse, agent_no, horse_agent_no"""
    record_op('agent_set_horse', *args)

def agent_ai_set_simple_behavior(*args) -> None:
    """agent_ai_set_simple_behavior, agent_no, simple_behavior, [guaranteed_time]"""
    record_op('agent_ai_set_simple_behavior', *args)

def agent_accelerate(*args) -> None:
    """agent_accelerate, agent_no, position_register_no, [movement_timer_fixed_point]"""
    record_op('agent_accelerate', *args)

def agent_set_item_slot_modifier(*args) -> None:
    """agent_set_item_slot_modifier, agent_no, item_slot_no, item_modifier_no"""
    record_op('agent_set_item_slot_modifier', *args)

def agent_body_meta_mesh_set_vertex_keys_time_point(*args) -> None:
    """agent_body_meta_mesh_set_vertex_keys_time_point, agent_no, body_meta_mesh, time_point"""
    record_op('agent_body_meta_mesh_set_vertex_keys_time_point', *args)

def agent_body_meta_mesh_set_visibility(*args) -> None:
    """agent_body_meta_mesh_set_visibility, agent_no, body_meta_mesh, value"""
    record_op('agent_body_meta_mesh_set_visibility', *args)

def agent_set_personal_animation(*args) -> None:
    """agent_set_personal_animation, agent_no, anim_no, anim_no"""
    record_op('agent_set_personal_animation', *args)

def agent_get_personal_animation(*args) -> None:
    """agent_get_personal_animation, destination, agent_no, anim_no"""
    record_op('agent_get_personal_animation', *args)

def agent_set_default_animations(*args) -> None:
    """agent_set_default_animations, agent_no"""
    record_op('agent_set_default_animations', *args)

def agent_cancel_current_animation(*args) -> None:
    """agent_cancel_current_animation, agent_no, channel_no"""
    record_op('agent_cancel_current_animation', *args)

def agent_get_ranged_damage_modifier(*args) -> None:
    """agent_get_ranged_damage_modifier, destination, agent_no"""
    record_op('agent_get_ranged_damage_modifier', *args)

def agent_add_stun(*args) -> None:
    """agent_add_stun, agent_no, duration"""
    record_op('agent_add_stun', *args)

def agent_body_meta_mesh_deform_in_range(*args) -> None:
    """agent_body_meta_mesh_deform_in_range, agent_no, body_meta_mesh, start_frame, end_frame, time_period"""
    record_op('agent_body_meta_mesh_deform_in_range', *args)

def agent_body_meta_mesh_deform_in_cycle_loop(*args) -> None:
    """agent_body_meta_mesh_deform_in_cycle_loop, agent_no, body_meta_mesh, start_frame, end_frame, time_period"""
    record_op('agent_body_meta_mesh_deform_in_cycle_loop', *args)

def agent_body_meta_mesh_get_current_deform_progress(*args) -> None:
    """agent_body_meta_mesh_get_current_deform_progress, destination, agent_no, body_meta_mesh"""
    record_op('agent_body_meta_mesh_get_current_deform_progress', *args)

def agent_body_meta_mesh_get_current_deform_frame(*args) -> None:
    """agent_body_meta_mesh_get_current_deform_frame, destination, agent_no, body_meta_mesh"""
    record_op('agent_body_meta_mesh_get_current_deform_frame', *args)

def agent_set_footstep_sound(*args) -> None:
    """agent_set_footstep_sound, agent_no, type, sound_no"""
    record_op('agent_set_footstep_sound', *args)

def agent_get_horse_rotation_velocity(*args) -> None:
    """agent_get_horse_rotation_velocity, destination_fixed_point, agent_no"""
    record_op('agent_get_horse_rotation_velocity', *args)

def agent_get_current_vertical_speed(*args) -> None:
    """agent_get_current_vertical_speed, destination, agent_no"""
    record_op('agent_get_current_vertical_speed', *args)

def agent_set_current_vertical_speed(*args) -> None:
    """agent_set_current_vertical_speed, agent_no, value"""
    record_op('agent_set_current_vertical_speed', *args)

def agent_get_position_in_group(*args) -> None:
    """agent_get_position_in_group, position_register, agent_no"""
    record_op('agent_get_position_in_group', *args)

def agent_get_current_ai_mesh_face_group(*args) -> None:
    """agent_get_current_ai_mesh_face_group, destination, agent_no"""
    record_op('agent_get_current_ai_mesh_face_group', *args)

def agent_set_time_speed_multiplier(*args) -> None:
    """agent_set_time_speed_multiplier, agent_no, value_fixed_point"""
    record_op('agent_set_time_speed_multiplier', *args)

def agent_get_time_speed_multiplier(*args) -> None:
    """agent_get_time_speed_multiplier, destination_fixed_point, agent_no"""
    record_op('agent_get_time_speed_multiplier', *args)

def agent_kick(*args) -> None:
    """agent_kick, agent_no"""
    record_op('agent_kick', *args)

def agent_set_dropped_items_prune_time(*args) -> None:
    """agent_set_dropped_items_prune_time, agent_no, value"""
    record_op('agent_set_dropped_items_prune_time', *args)

def agent_set_missile_items_prune_time(*args) -> None:
    """agent_set_missile_items_prune_time, agent_no, value"""
    record_op('agent_set_missile_items_prune_time', *args)

def agent_set_action_speed_modifier(*args) -> None:
    """agent_set_action_speed_modifier, agent_no, value"""
    record_op('agent_set_action_speed_modifier', *args)

def agent_get_action_speed_modifier(*args) -> None:
    """agent_get_action_speed_modifier, destination, agent_no"""
    record_op('agent_get_action_speed_modifier', *args)

def agent_set_left_hand_weapon_collision(*args) -> None:
    """agent_set_left_hand_weapon_collision, agent_no, value"""
    record_op('agent_set_left_hand_weapon_collision', *args)

def agent_ai_set_can_weapon_switch(*args) -> None:
    """agent_ai_set_can_weapon_switch, agent_no, value"""
    record_op('agent_ai_set_can_weapon_switch', *args)

def agent_ai_set_can_fight(*args) -> None:
    """agent_ai_set_can_fight, agent_no, value"""
    record_op('agent_ai_set_can_fight', *args)

def agent_fade_out_advanced(*args) -> None:
    """agent_fade_out_advanced, agent_no, value_fixed_point"""
    record_op('agent_fade_out_advanced', *args)

def agent_fade_in_advanced(*args) -> None:
    """agent_fade_in_advanced, agent_no, value_fixed_point"""
    record_op('agent_fade_in_advanced', *args)

def agent_set_voice_sound(*args) -> None:
    """agent_set_voice_sound, agent_no, type, sound_no"""
    record_op('agent_set_voice_sound', *args)

def agent_set_enable_tilt(*args) -> None:
    """agent_set_enable_tilt, agent_no, value"""
    record_op('agent_set_enable_tilt', *args)

def agent_set_rider_rotation_angles(*args) -> None:
    """agent_set_rider_rotation_angles, agent_no, rotation_type, right_side_angle_fixed_point, left_side_angle_fixed_point"""
    record_op('agent_set_rider_rotation_angles', *args)

def agent_get_rider_rotation_angles(*args) -> None:
    """agent_get_rider_rotation_angles, destination_fixed_point, agent_no, rotation_type, side"""
    record_op('agent_get_rider_rotation_angles', *args)

def agent_set_default_rider_rotation_angles(*args) -> None:
    """agent_set_default_rider_rotation_angles, agent_no"""
    record_op('agent_set_default_rider_rotation_angles', *args)

def agent_ai_set_can_aim(*args) -> None:
    """agent_ai_set_can_aim, agent_no, value"""
    record_op('agent_ai_set_can_aim', *args)

def agent_set_can_multihit(*args) -> None:
    """agent_set_can_multihit, agent_no, value, [max_targets]"""
    record_op('agent_set_can_multihit', *args)

def agent_has_multihit(*args) -> None:
    """agent_has_multihit, agent_no"""
    record_op('agent_has_multihit', *args)

def agent_set_crush_through(*args) -> None:
    """agent_set_crush_through, agent_no, value"""
    record_op('agent_set_crush_through', *args)

def agent_get_crush_through(*args) -> None:
    """agent_get_crush_through, destination, agent_no"""
    record_op('agent_get_crush_through', *args)

def agent_set_trigger_disabled(*args) -> None:
    """agent_set_trigger_disabled, agent_no, trigger_id, value"""
    record_op('agent_set_trigger_disabled', *args)

def agent_is_trigger_disabled(*args) -> None:
    """agent_is_trigger_disabled, agent_no, trigger_id"""
    record_op('agent_is_trigger_disabled', *args)

def agent_set_can_piercing(*args) -> None:
    """agent_set_can_piercing, agent_no, value, [max_targets]"""
    record_op('agent_set_can_piercing', *args)

def agent_has_piercing(*args) -> None:
    """agent_has_piercing, agent_no"""
    record_op('agent_has_piercing', *args)

def multiplayer_send_chat_message_to_player(*args) -> None:
    """multiplayer_send_chat_message_to_player, player_no, sender_player_no, text, [type]"""
    record_op('multiplayer_send_chat_message_to_player', *args)

def multiplayer_send_composite_message_to_player(*args) -> None:
    """multiplayer_send_composite_message_to_player, player_no, message_type, message_register"""
    record_op('multiplayer_send_composite_message_to_player', *args)

def multiplayer_send_composite_message_to_server(*args) -> None:
    """multiplayer_send_composite_message_to_server, message_type, message_register"""
    record_op('multiplayer_send_composite_message_to_server', *args)

def multiplayer_get_cur_profile(*args) -> None:
    """multiplayer_get_cur_profile, destination"""
    record_op('multiplayer_get_cur_profile', *args)

def multiplayer_get_num_profiles(*args) -> None:
    """multiplayer_get_num_profiles, destination"""
    record_op('multiplayer_get_num_profiles', *args)

def multiplayer_message_init(*args) -> None:
    """multiplayer_message_init, message_register"""
    record_op('multiplayer_message_init', *args)

def multiplayer_message_put_string(*args) -> None:
    """multiplayer_message_put_string, message_register, string"""
    record_op('multiplayer_message_put_string', *args)

def multiplayer_message_put_int(*args) -> None:
    """multiplayer_message_put_int, message_register, value, [num_bits]"""
    record_op('multiplayer_message_put_int', *args)

def multiplayer_message_put_position(*args) -> None:
    """multiplayer_message_put_position, message_register, position_register, [local]"""
    record_op('multiplayer_message_put_position', *args)

def multiplayer_message_put_coordinate(*args) -> None:
    """multiplayer_message_put_coordinate, message_register, position_register, [local]"""
    record_op('multiplayer_message_put_coordinate', *args)

def multiplayer_cur_message_get_string(*args) -> None:
    """multiplayer_cur_message_get_string, string_register"""
    record_op('multiplayer_cur_message_get_string', *args)

def multiplayer_cur_message_get_int(*args) -> None:
    """multiplayer_cur_message_get_int, destination, [num_bits]"""
    record_op('multiplayer_cur_message_get_int', *args)

def multiplayer_cur_message_get_position(*args) -> None:
    """multiplayer_cur_message_get_position, position_register, [local]"""
    record_op('multiplayer_cur_message_get_position', *args)

def multiplayer_cur_message_get_coordinate(*args) -> None:
    """multiplayer_cur_message_get_coordinate, position_register, [local]"""
    record_op('multiplayer_cur_message_get_coordinate', *args)

def multiplayer_cur_profile_get_skin(*args) -> None:
    """multiplayer_cur_profile_get_skin, destination"""
    record_op('multiplayer_cur_profile_get_skin', *args)

def multiplayer_connect_to_server(*args) -> None:
    """multiplayer_connect_to_server, address, password, [campaign]"""
    record_op('multiplayer_connect_to_server', *args)

def multiplayer_is_campaign(*args) -> None:
    """multiplayer_is_campaign"""
    record_op('multiplayer_is_campaign', *args)

def server_set_password_admin(*args) -> None:
    """server_set_password_admin, password"""
    record_op('server_set_password_admin', *args)

def server_set_password_private(*args) -> None:
    """server_set_password_private, password"""
    record_op('server_set_password_private', *args)

def server_map_rotation_get_count(*args) -> None:
    """server_map_rotation_get_count, destination"""
    record_op('server_map_rotation_get_count', *args)

def server_map_rotation_get_index(*args) -> None:
    """server_map_rotation_get_index, destination"""
    record_op('server_map_rotation_get_index', *args)

def server_map_rotation_set_index(*args) -> None:
    """server_map_rotation_set_index, index"""
    record_op('server_map_rotation_set_index', *args)

def server_map_rotation_get_map(*args) -> None:
    """server_map_rotation_get_map, destination, index"""
    record_op('server_map_rotation_get_map', *args)

def server_map_rotation_add_map(*args) -> None:
    """server_map_rotation_add_map, site_no, [index]"""
    record_op('server_map_rotation_add_map', *args)

def server_map_rotation_remove_map(*args) -> None:
    """server_map_rotation_remove_map, [index]"""
    record_op('server_map_rotation_remove_map', *args)

def server_get_horse_friendly_fire(*args) -> None:
    """server_get_horse_friendly_fire, destination"""
    record_op('server_get_horse_friendly_fire', *args)

def server_set_horse_friendly_fire(*args) -> None:
    """server_set_horse_friendly_fire, value"""
    record_op('server_set_horse_friendly_fire', *args)

def server_get_show_crosshair(*args) -> None:
    """server_get_show_crosshair, destination"""
    record_op('server_get_show_crosshair', *args)

def server_set_show_crosshair(*args) -> None:
    """server_set_show_crosshair, value"""
    record_op('server_set_show_crosshair', *args)

def get_server_option_at_connect(*args) -> None:
    """get_server_option_at_connect, destination, [index]"""
    record_op('get_server_option_at_connect', *args)

def server_set_password_rcon(*args) -> None:
    """server_set_password_rcon, password"""
    record_op('server_set_password_rcon', *args)

def execute_server_console_command(*args) -> None:
    """execute_server_console_command, string_register, command"""
    record_op('execute_server_console_command', *args)

def add_anonymous_player(*args) -> None:
    """add_anonymous_player, unique_id, name"""
    record_op('add_anonymous_player', *args)

def remove_anonymous_player(*args) -> None:
    """remove_anonymous_player, unique_id"""
    record_op('remove_anonymous_player', *args)

def clear_anonymous_players(*args) -> None:
    """clear_anonymous_players"""
    record_op('clear_anonymous_players', *args)

def server_set_ghost_mode_advanced(*args) -> None:
    """server_set_ghost_mode_advanced, value, can't_be_free, team, lock_to_view, only_players"""
    record_op('server_set_ghost_mode_advanced', *args)

def server_set_anticheat_option(*args) -> None:
    """server_set_anticheat_option, option_no, value"""
    record_op('server_set_anticheat_option', *args)

def server_get_anticheat_option(*args) -> None:
    """server_get_anticheat_option, destination, option_no"""
    record_op('server_get_anticheat_option', *args)

def store_cur_mission_template_no(*args) -> None:
    """store_cur_mission_template_no, destination"""
    record_op('store_cur_mission_template_no', *args)

def set_show_use_tooltip(*args) -> None:
    """set_show_use_tooltip, tooltip_type, [value]"""
    record_op('set_show_use_tooltip', *args)

def set_ally_collision_threshold(*args) -> None:
    """set_ally_collision_threshold, low_boundary, high_boundary"""
    record_op('set_ally_collision_threshold', *args)

def particle_system_remove(*args) -> None:
    """particle_system_remove, [particle_system_no]"""
    record_op('particle_system_remove', *args)

def get_spectated_agent_no(*args) -> None:
    """get_spectated_agent_no, destination"""
    record_op('get_spectated_agent_no', *args)

def prop_instance_set_forced_lod(*args) -> None:
    """prop_instance_set_forced_lod, prop_instance_no, lod_level"""
    record_op('prop_instance_set_forced_lod', *args)

def prop_instance_set_variation_id(*args) -> None:
    """prop_instance_set_variation_id, prop_instance_no, value"""
    record_op('prop_instance_set_variation_id', *args)

def prop_instance_set_variation_id_2(*args) -> None:
    """prop_instance_set_variation_id_2, prop_instance_no, value"""
    record_op('prop_instance_set_variation_id_2', *args)

def stop_time(*args) -> None:
    """stop_time, value"""
    record_op('stop_time', *args)

def missile_get_path_point_position(*args) -> None:
    """missile_get_path_point_position, position_register, path_point_no, missile_no"""
    record_op('missile_get_path_point_position', *args)

def get_water_level(*args) -> None:
    """get_water_level, destination_fixed_point"""
    record_op('get_water_level', *args)

def missile_remove_on_hit(*args) -> None:
    """missile_remove_on_hit"""
    record_op('missile_remove_on_hit', *args)

def missile_is_valid(*args) -> None:
    """missile_is_valid, missile_no"""
    record_op('missile_is_valid', *args)

def missile_get_cur_position(*args) -> None:
    """missile_get_cur_position, position_register, missile_no"""
    record_op('missile_get_cur_position', *args)

def set_prop_collision_threshold(*args) -> None:
    """set_prop_collision_threshold, attack_direction, low_boundary, high_boundary"""
    record_op('set_prop_collision_threshold', *args)

def get_camera_position(*args) -> None:
    """get_camera_position, position_register"""
    record_op('get_camera_position', *args)

def prop_instance_remove_particle_system(*args) -> None:
    """prop_instance_remove_particle_system, prop_instance_no, [particle_system_no]"""
    record_op('prop_instance_remove_particle_system', *args)

def prop_instance_remove_light(*args) -> None:
    """prop_instance_remove_light, prop_instance_no"""
    record_op('prop_instance_remove_light', *args)

def prop_instance_get_sound_progress(*args) -> None:
    """prop_instance_get_sound_progress, destination, prop_instance_no"""
    record_op('prop_instance_get_sound_progress', *args)

def set_horse_friendly_fire(*args) -> None:
    """set_horse_friendly_fire, value"""
    record_op('set_horse_friendly_fire', *args)

def cast_ray_agents(*args) -> None:
    """cast_ray_agents, destination, hit_position_register, ray_position_register, [ray_length_fixed_point]"""
    record_op('cast_ray_agents', *args)

def ai_mesh_face_group_translate(*args) -> None:
    """ai_mesh_face_group_translate, group_no, position_register"""
    record_op('ai_mesh_face_group_translate', *args)

def set_show_crosshair(*args) -> None:
    """set_show_crosshair, value"""
    record_op('set_show_crosshair', *args)

def shift_entry_point(*args) -> None:
    """shift_entry_point, entry_no"""
    record_op('shift_entry_point', *args)

def missile_remove(*args) -> None:
    """missile_remove, missile_no"""
    record_op('missile_remove', *args)

def scene_prop_remove(*args) -> None:
    """scene_prop_remove, prop_instance_no"""
    record_op('scene_prop_remove', *args)

def troop_get_skill_points(*args) -> None:
    """troop_get_skill_points, destination, troop_no"""
    record_op('troop_get_skill_points', *args)

def troop_set_skill_points(*args) -> None:
    """troop_set_skill_points, troop_no, value"""
    record_op('troop_set_skill_points', *args)

def troop_get_attribute_points(*args) -> None:
    """troop_get_attribute_points, destination, troop_no"""
    record_op('troop_get_attribute_points', *args)

def troop_set_attribute_points(*args) -> None:
    """troop_set_attribute_points, troop_no, value"""
    record_op('troop_set_attribute_points', *args)

def troop_get_proficiency_points(*args) -> None:
    """troop_get_proficiency_points, destination, troop_no"""
    record_op('troop_get_proficiency_points', *args)

def troop_set_proficiency_points(*args) -> None:
    """troop_set_proficiency_points, troop_no, value"""
    record_op('troop_set_proficiency_points', *args)

def troop_has_flag(*args) -> None:
    """troop_has_flag, troop_no, flag"""
    record_op('troop_has_flag', *args)

def troop_set_skill(*args) -> None:
    """troop_set_skill, troop_no, skill_no, value"""
    record_op('troop_set_skill', *args)

def troop_set_attribute(*args) -> None:
    """troop_set_attribute, troop_no, attribute, value"""
    record_op('troop_set_attribute', *args)

def troop_set_proficiency(*args) -> None:
    """troop_set_proficiency, troop_no, proficiency, value"""
    record_op('troop_set_proficiency', *args)

def item_set_thrust_damage(*args) -> None:
    """item_set_thrust_damage, item_kind_no, value"""
    record_op('item_set_thrust_damage', *args)

def item_set_thrust_damage_type(*args) -> None:
    """item_set_thrust_damage_type, item_kind_no, value"""
    record_op('item_set_thrust_damage_type', *args)

def item_set_swing_damage(*args) -> None:
    """item_set_swing_damage, item_kind_no, value"""
    record_op('item_set_swing_damage', *args)

def item_set_swing_damage_type(*args) -> None:
    """item_set_swing_damage_type, item_kind_no, value"""
    record_op('item_set_swing_damage_type', *args)

def item_set_head_armor(*args) -> None:
    """item_set_head_armor, item_kind_no, value"""
    record_op('item_set_head_armor', *args)

def item_set_body_armor(*args) -> None:
    """item_set_body_armor, item_kind_no, value"""
    record_op('item_set_body_armor', *args)

def item_set_leg_armor(*args) -> None:
    """item_set_leg_armor, item_kind_no, value"""
    record_op('item_set_leg_armor', *args)

def item_set_speed_rating(*args) -> None:
    """item_set_speed_rating, item_kind_no, value"""
    record_op('item_set_speed_rating', *args)

def item_set_missile_speed(*args) -> None:
    """item_set_missile_speed, item_kind_no, value"""
    record_op('item_set_missile_speed', *args)

def item_set_horse_blood_particles(*args) -> None:
    """item_set_horse_blood_particles, item_kind_no, particle_1_no, particle_2_no"""
    record_op('item_set_horse_blood_particles', *args)

def item_set_horse_blood_color(*args) -> None:
    """item_set_horse_blood_color, item_kind_no, color"""
    record_op('item_set_horse_blood_color', *args)

def cur_item_mesh_set_color(*args) -> None:
    """cur_item_mesh_set_color, mesh_no, color"""
    record_op('cur_item_mesh_set_color', *args)

def cur_item_add_mesh_with_material(*args) -> None:
    """cur_item_add_mesh_with_material, mesh_name_string_no, material_name_string_no, [lod_begin], [lod_end], [color]"""
    record_op('cur_item_add_mesh_with_material', *args)

def item_set_horse_skeleton_model(*args) -> None:
    """item_set_horse_skeleton_model, item_kind_no, skeleton_model_name"""
    record_op('item_set_horse_skeleton_model', *args)

def party_stack_get_experience(*args) -> None:
    """party_stack_get_experience, destination, party_no, party_stack_no"""
    record_op('party_stack_get_experience', *args)

def party_stack_get_num_upgradeable(*args) -> None:
    """party_stack_get_num_upgradeable, destination, party_no, party_stack_no"""
    record_op('party_stack_get_num_upgradeable', *args)

def party_has_flag(*args) -> None:
    """party_has_flag, party_no, flag"""
    record_op('party_has_flag', *args)

def party_heal_members(*args) -> None:
    """party_heal_members, party_no, troop_no, number"""
    record_op('party_heal_members', *args)

def party_switch_stacks(*args) -> None:
    """party_switch_stacks, party_no, party_stack_no_1, party_stack_no_2"""
    record_op('party_switch_stacks', *args)

def party_stack_upgrade(*args) -> None:
    """party_stack_upgrade, party_no, party_stack_no, amount, upgrade_path"""
    record_op('party_stack_upgrade', *args)

def party_stack_set_num_upgradeable(*args) -> None:
    """party_stack_set_num_upgradeable, party_no, party_stack_no, value"""
    record_op('party_stack_set_num_upgradeable', *args)

def party_get_banner_icon(*args) -> None:
    """party_get_banner_icon, destination, party_no"""
    record_op('party_get_banner_icon', *args)

def party_get_extra_icon(*args) -> None:
    """party_get_extra_icon, destination, party_no"""
    record_op('party_get_extra_icon', *args)

def party_get_player_id(*args) -> None:
    """party_get_player_id, destination, party_no"""
    record_op('party_get_player_id', *args)

def party_is_non_player(*args) -> None:
    """party_is_non_player, party_no"""
    record_op('party_is_non_player', *args)

def party_get_current_terrain_variant(*args) -> None:
    """party_get_current_terrain_variant, destination, party_no"""
    record_op('party_get_current_terrain_variant', *args)

def position_get_vector_to_position(*args) -> None:
    """position_get_vector_to_position, destination_fixed_point, dest_position_register, position_register_1, position_register_2"""
    record_op('position_get_vector_to_position', *args)

def position_align_to_ground(*args) -> None:
    """position_align_to_ground, position_register, [point_up], [set_z_to_ground_level]"""
    record_op('position_align_to_ground', *args)

def position_get_length(*args) -> None:
    """position_get_length, destination_fixed_point, position_register"""
    record_op('position_get_length', *args)

def get_dot_product_of_positions(*args) -> None:
    """get_dot_product_of_positions, destination_fixed_point, position_register_1, position_register_2"""
    record_op('get_dot_product_of_positions', *args)

def get_cross_product_of_positions(*args) -> None:
    """get_cross_product_of_positions, dest_position_register, position_register_1, position_register_2"""
    record_op('get_cross_product_of_positions', *args)

def str_equals(*args) -> None:
    """str_equals, string_1, string_2, [case_insensitive]"""
    record_op('str_equals', *args)

def str_contains(*args) -> None:
    """str_contains, string_1, string_2, [case_insensitive]"""
    record_op('str_contains', *args)

def str_starts_with(*args) -> None:
    """str_starts_with, string_1, string_2, [case_insensitive]"""
    record_op('str_starts_with', *args)

def str_ends_with(*args) -> None:
    """str_ends_with, string_1, string_2, [case_insensitive]"""
    record_op('str_ends_with', *args)

def str_is_alpha(*args) -> None:
    """str_is_alpha, string_1, [index]"""
    record_op('str_is_alpha', *args)

def str_is_digit(*args) -> None:
    """str_is_digit, string_1, [index]"""
    record_op('str_is_digit', *args)

def str_is_whitespace(*args) -> None:
    """str_is_whitespace, string_1, [index]"""
    record_op('str_is_whitespace', *args)

def str_length(*args) -> None:
    """str_length, destination, string_1"""
    record_op('str_length', *args)

def str_index_of(*args) -> None:
    """str_index_of, destination, string_1, string_2, [start], [end]"""
    record_op('str_index_of', *args)

def str_last_index_of(*args) -> None:
    """str_last_index_of, destination, string_1, string_2, [start], [end]"""
    record_op('str_last_index_of', *args)

def str_get_char(*args) -> None:
    """str_get_char, destination, string_1, [index]"""
    record_op('str_get_char', *args)

def str_to_num(*args) -> None:
    """str_to_num, destination_fixed_point, string_1, [use_fixed_point_multiplier]"""
    record_op('str_to_num', *args)

def str_compare(*args) -> None:
    """str_compare, destination, string_1, string_2, [case_insensitive]"""
    record_op('str_compare', *args)

def str_split(*args) -> None:
    """str_split, destination, string_register, string_1, delimiter, [skip_empty], [max]"""
    record_op('str_split', *args)

def str_sort(*args) -> None:
    """str_sort, string_register, [count], [case_insensitive], [descending]"""
    record_op('str_sort', *args)

def str_store_lower(*args) -> None:
    """str_store_lower, string_register, string_1"""
    record_op('str_store_lower', *args)

def str_store_upper(*args) -> None:
    """str_store_upper, string_register, string_1"""
    record_op('str_store_upper', *args)

def str_store_trim(*args) -> None:
    """str_store_trim, string_register, string_1, [trim_mode]"""
    record_op('str_store_trim', *args)

def str_store_replace(*args) -> None:
    """str_store_replace, string_register, string_1, string_2, string_3"""
    record_op('str_store_replace', *args)

def str_store_md5(*args) -> None:
    """str_store_md5, string_register, string_1"""
    record_op('str_store_md5', *args)

def str_store_substring(*args) -> None:
    """str_store_substring, string_register, string_1, [start], [length]"""
    record_op('str_store_substring', *args)

def str_store_reverse(*args) -> None:
    """str_store_reverse, string_register, string_1"""
    record_op('str_store_reverse', *args)

def str_store_join(*args) -> None:
    """str_store_join, string_register, start_string_register, count, [delimiter]"""
    record_op('str_store_join', *args)

def str_store_replace_spaces_with_underscores(*args) -> None:
    """str_store_replace_spaces_with_underscores, string_register, string_1"""
    record_op('str_store_replace_spaces_with_underscores', *args)

def str_store_replace_underscores_with_spaces(*args) -> None:
    """str_store_replace_underscores_with_spaces, string_register, string_1"""
    record_op('str_store_replace_underscores_with_spaces', *args)

def str_store_multiplayer_profile_name(*args) -> None:
    """str_store_multiplayer_profile_name, string_register, profile_no"""
    record_op('str_store_multiplayer_profile_name', *args)

def str_store_module_setting(*args) -> None:
    """str_store_module_setting, string_register, setting, section"""
    record_op('str_store_module_setting', *args)

def str_store_server_password_admin(*args) -> None:
    """str_store_server_password_admin, string_register"""
    record_op('str_store_server_password_admin', *args)

def str_store_server_password_private(*args) -> None:
    """str_store_server_password_private, string_register"""
    record_op('str_store_server_password_private', *args)

def str_store_overlay_text(*args) -> None:
    """str_store_overlay_text, string_register, overlay_no"""
    record_op('str_store_overlay_text', *args)

def str_store_player_ip(*args) -> None:
    """str_store_player_ip, string_register, player_no"""
    record_op('str_store_player_ip', *args)

def str_store_game_variable(*args) -> None:
    """str_store_game_variable, string_register, variable"""
    record_op('str_store_game_variable', *args)

def str_store_skill_name(*args) -> None:
    """str_store_skill_name, string_register, skill_no"""
    record_op('str_store_skill_name', *args)

def str_store_float(*args) -> None:
    """str_store_float, string_register, fp_register, [precision]"""
    record_op('str_store_float', *args)

def str_sanitize(*args) -> None:
    """str_sanitize, string_register"""
    record_op('str_sanitize', *args)

def str_store_item_id(*args) -> None:
    """str_store_item_id, string_register, item_no"""
    record_op('str_store_item_id', *args)

def str_is_integer(*args) -> None:
    """str_is_integer, string_1"""
    record_op('str_is_integer', *args)

def str_store_multiplayer_profile_face_keys(*args) -> None:
    """str_store_multiplayer_profile_face_keys, string_register, profile_no"""
    record_op('str_store_multiplayer_profile_face_keys', *args)

def str_store_server_password_rcon(*args) -> None:
    """str_store_server_password_rcon, string_register"""
    record_op('str_store_server_password_rcon', *args)

def str_store_item_mesh_name(*args) -> None:
    """str_store_item_mesh_name, string_register, item_no"""
    record_op('str_store_item_mesh_name', *args)

def str_regex_match(*args) -> None:
    """str_regex_match, string_1, string_regex"""
    record_op('str_regex_match', *args)

def str_regex_search(*args) -> None:
    """str_regex_search, string_1, string_regex"""
    record_op('str_regex_search', *args)

def str_regex_get_matches(*args) -> None:
    """str_regex_get_matches, destination, string_register, string_1, string_regex, [max]"""
    record_op('str_regex_get_matches', *args)

def str_store_regex_replace(*args) -> None:
    """str_store_regex_replace, string_register, string_1, string_regex, string_2"""
    record_op('str_store_regex_replace', *args)

def str_decode_url(*args) -> None:
    """str_decode_url, string_register, string_1"""
    record_op('str_decode_url', *args)

def str_store_skill_desc(*args) -> None:
    """str_store_skill_desc, string_register, skill_no"""
    record_op('str_store_skill_desc', *args)

def str_store_savegame_md5(*args) -> None:
    """str_store_savegame_md5, string_register, save_slot_no"""
    record_op('str_store_savegame_md5', *args)

def options_get_verbose_casualties(*args) -> None:
    """options_get_verbose_casualties, destination"""
    record_op('options_get_verbose_casualties', *args)

def options_set_verbose_casualties(*args) -> None:
    """options_set_verbose_casualties, value"""
    record_op('options_set_verbose_casualties', *args)

def options_get_cheat_mode(*args) -> None:
    """options_get_cheat_mode, destination"""
    record_op('options_get_cheat_mode', *args)

def options_set_cheat_mode(*args) -> None:
    """options_set_cheat_mode, value"""
    record_op('options_set_cheat_mode', *args)

def options_get_realistic_headshots(*args) -> None:
    """options_get_realistic_headshots, destination"""
    record_op('options_get_realistic_headshots', *args)

def options_set_realistic_headshots(*args) -> None:
    """options_set_realistic_headshots, value"""
    record_op('options_set_realistic_headshots', *args)

def fld(*args) -> None:
    """fld, fp_register, value_fixed_point"""
    record_op('fld', *args)

def fld_str(*args) -> None:
    """fld_str, fp_register, string"""
    record_op('fld_str', *args)

def fld_pos_x(*args) -> None:
    """fld_pos_x, fp_register, position_register_no"""
    record_op('fld_pos_x', *args)

def fld_pos_y(*args) -> None:
    """fld_pos_y, fp_register, position_register_no"""
    record_op('fld_pos_y', *args)

def fld_pos_z(*args) -> None:
    """fld_pos_z, fp_register, position_register_no"""
    record_op('fld_pos_z', *args)

def fst(*args) -> None:
    """fst, destination_fixed_point, fp_register"""
    record_op('fst', *args)

def fcpy(*args) -> None:
    """fcpy, fp_register_1, fp_register_2"""
    record_op('fcpy', *args)

def feq(*args) -> None:
    """feq, fp_register_1, fp_register_2"""
    record_op('feq', *args)

def fgt(*args) -> None:
    """fgt, fp_register_1, fp_register_2"""
    record_op('fgt', *args)

def flt(*args) -> None:
    """flt, fp_register_1, fp_register_2"""
    record_op('flt', *args)

def fge(*args) -> None:
    """fge, fp_register_1, fp_register_2"""
    record_op('fge', *args)

def fle(*args) -> None:
    """fle, fp_register_1, fp_register_2"""
    record_op('fle', *args)

def fsub(*args) -> None:
    """fsub, destination_fp_register, fp_register_1, fp_register_2"""
    record_op('fsub', *args)

def fmul(*args) -> None:
    """fmul, destination_fp_register, fp_register_1, fp_register_2"""
    record_op('fmul', *args)

def fdiv(*args) -> None:
    """fdiv, destination_fp_register, fp_register_1, fp_register_2"""
    record_op('fdiv', *args)

def fmin(*args) -> None:
    """fmin, destination_fp_register, fp_register_1, fp_register_2"""
    record_op('fmin', *args)

def fmax(*args) -> None:
    """fmax, destination_fp_register, fp_register_1, fp_register_2"""
    record_op('fmax', *args)

def fclamp(*args) -> None:
    """fclamp, destination_fp_register, fp_register_1, fp_register_2, fp_register_3"""
    record_op('fclamp', *args)

def fsqrt(*args) -> None:
    """fsqrt, destination_fp_register, fp_register"""
    record_op('fsqrt', *args)

def fabs(*args) -> None:
    """fabs, destination_fp_register, fp_register"""
    record_op('fabs', *args)

def fceil(*args) -> None:
    """fceil, destination_fp_register, fp_register"""
    record_op('fceil', *args)

def ffloor(*args) -> None:
    """ffloor, destination_fp_register, fp_register"""
    record_op('ffloor', *args)

def fexp(*args) -> None:
    """fexp, destination_fp_register, fp_register"""
    record_op('fexp', *args)

def fpow(*args) -> None:
    """fpow, destination_fp_register, fp_register_1, fp_register_2"""
    record_op('fpow', *args)

def fln(*args) -> None:
    """fln, destination_fp_register, fp_register"""
    record_op('fln', *args)

def flog(*args) -> None:
    """flog, destination_fp_register, fp_register, [base]"""
    record_op('flog', *args)

def fmod(*args) -> None:
    """fmod, destination_fp_register, fp_register_1, fp_register_2"""
    record_op('fmod', *args)

def fsin(*args) -> None:
    """fsin, destination_fp_register, fp_register"""
    record_op('fsin', *args)

def fcos(*args) -> None:
    """fcos, destination_fp_register, fp_register"""
    record_op('fcos', *args)

def ftan(*args) -> None:
    """ftan, destination_fp_register, fp_register"""
    record_op('ftan', *args)

def fsinh(*args) -> None:
    """fsinh, destination_fp_register, fp_register"""
    record_op('fsinh', *args)

def fcosh(*args) -> None:
    """fcosh, destination_fp_register, fp_register"""
    record_op('fcosh', *args)

def ftanh(*args) -> None:
    """ftanh, destination_fp_register, fp_register"""
    record_op('ftanh', *args)

def fasin(*args) -> None:
    """fasin, destination_fp_register, fp_register"""
    record_op('fasin', *args)

def facos(*args) -> None:
    """facos, destination_fp_register, fp_register"""
    record_op('facos', *args)

def fatan(*args) -> None:
    """fatan, destination_fp_register, fp_register"""
    record_op('fatan', *args)

def fatan2(*args) -> None:
    """fatan2, destination_fp_register, fp_register_1, fp_register_2"""
    record_op('fatan2', *args)

def feval(*args) -> None:
    """feval, expression_string"""
    record_op('feval', *args)

def fadd(*args) -> None:
    """fadd, destination_fp_register, fp_register_1, fp_register_2"""
    record_op('fadd', *args)

def scene_set_flags(*args) -> None:
    """scene_set_flags, scene_no, flags"""
    record_op('scene_set_flags', *args)

def scene_set_water_level(*args) -> None:
    """scene_set_water_level, scene_no, water_level_fixed_point"""
    record_op('scene_set_water_level', *args)

def scene_set_bounds(*args) -> None:
    """scene_set_bounds, scene_no, min_x_fixed_point, min_y_fixed_point, max_x_fixed_point, max_y_fixed_point"""
    record_op('scene_set_bounds', *args)

def scene_set_outer_terrain(*args) -> None:
    """scene_set_outer_terrain, scene_no, outer_terrain_mesh_name"""
    record_op('scene_set_outer_terrain', *args)

def scene_set_terrain_seed(*args) -> None:
    """scene_set_terrain_seed, scene_no, value"""
    record_op('scene_set_terrain_seed', *args)

def scene_set_river_seed(*args) -> None:
    """scene_set_river_seed, scene_no, value"""
    record_op('scene_set_river_seed', *args)

def scene_set_flora_seed(*args) -> None:
    """scene_set_flora_seed, scene_no, value"""
    record_op('scene_set_flora_seed', *args)

def scene_set_deep_water(*args) -> None:
    """scene_set_deep_water, scene_no, value"""
    record_op('scene_set_deep_water', *args)

def scene_set_place_river(*args) -> None:
    """scene_set_place_river, scene_no, value"""
    record_op('scene_set_place_river', *args)

def scene_set_disable_grass(*args) -> None:
    """scene_set_disable_grass, scene_no, value"""
    record_op('scene_set_disable_grass', *args)

def scene_set_valley_size(*args) -> None:
    """scene_set_valley_size, scene_no, value"""
    record_op('scene_set_valley_size', *args)

def scene_set_hill_height(*args) -> None:
    """scene_set_hill_height, scene_no, value"""
    record_op('scene_set_hill_height', *args)

def scene_set_ruggedness(*args) -> None:
    """scene_set_ruggedness, scene_no, value"""
    record_op('scene_set_ruggedness', *args)

def scene_set_vegetation(*args) -> None:
    """scene_set_vegetation, scene_no, value"""
    record_op('scene_set_vegetation', *args)

def scene_set_size(*args) -> None:
    """scene_set_size, scene_no, x, y"""
    record_op('scene_set_size', *args)

def scene_set_region_type(*args) -> None:
    """scene_set_region_type, scene_no, value"""
    record_op('scene_set_region_type', *args)

def scene_set_region_detail(*args) -> None:
    """scene_set_region_detail, scene_no, value"""
    record_op('scene_set_region_detail', *args)

def scene_set_region_variant(*args) -> None:
    """scene_set_region_variant, scene_no, value"""
    record_op('scene_set_region_variant', *args)

def scene_set_height_fog(*args) -> None:
    """scene_set_height_fog, base_height_fixed_point, falloff_fixed_point, strength_fixed_point"""
    record_op('scene_set_height_fog', *args)

def scene_set_water_waves(*args) -> None:
    """scene_set_water_waves, height_fixed_point, length_fixed_point, speed_fixed_point"""
    record_op('scene_set_water_waves', *args)

def scene_set_flora_wind(*args) -> None:
    """scene_set_flora_wind, strength_fixed_point, gust_size_fixed_point, speed_fixed_point"""
    record_op('scene_set_flora_wind', *args)

def scene_rebake_sky_cube(*args) -> None:
    """scene_rebake_sky_cube"""
    record_op('scene_rebake_sky_cube', *args)

def scene_set_weather_direction(*args) -> None:
    """scene_set_weather_direction, angle"""
    record_op('scene_set_weather_direction', *args)

def edit_mode_get_num_selected_prop_instances(*args) -> None:
    """edit_mode_get_num_selected_prop_instances, destination"""
    record_op('edit_mode_get_num_selected_prop_instances', *args)

def edit_mode_get_selected_prop_instance(*args) -> None:
    """edit_mode_get_selected_prop_instance, destination, index"""
    record_op('edit_mode_get_selected_prop_instance', *args)

def edit_mode_select_prop_instance(*args) -> None:
    """edit_mode_select_prop_instance, prop_instance_no"""
    record_op('edit_mode_select_prop_instance', *args)

def edit_mode_deselect_prop_instance(*args) -> None:
    """edit_mode_deselect_prop_instance, prop_instance_no"""
    record_op('edit_mode_deselect_prop_instance', *args)

def edit_mode_get_highlighted_prop_instance(*args) -> None:
    """edit_mode_get_highlighted_prop_instance, destination"""
    record_op('edit_mode_get_highlighted_prop_instance', *args)

def edit_mode_set_highlighted_prop_instance(*args) -> None:
    """edit_mode_set_highlighted_prop_instance, [prop_instance_no]"""
    record_op('edit_mode_set_highlighted_prop_instance', *args)

def edit_mode_set_enabled(*args) -> None:
    """edit_mode_set_enabled, value"""
    record_op('edit_mode_set_enabled', *args)

def edit_mode_in_edit_objects_mode(*args) -> None:
    """edit_mode_in_edit_objects_mode"""
    record_op('edit_mode_in_edit_objects_mode', *args)

def edit_mode_get_mode(*args) -> None:
    """edit_mode_get_mode, destination"""
    record_op('edit_mode_get_mode', *args)

def edit_mode_window_open(*args) -> None:
    """edit_mode_window_open"""
    record_op('edit_mode_window_open', *args)

def update_material(*args) -> None:
    """update_material, material_name, new_material_name"""
    record_op('update_material', *args)

def reload_item_kinds(*args) -> None:
    """reload_item_kinds, [change_file], [file_name]"""
    record_op('reload_item_kinds', *args)

def reload_troops(*args) -> None:
    """reload_troops, [change_file], [file_name]"""
    record_op('reload_troops', *args)

def reload_parties(*args) -> None:
    """reload_parties, [change_file], [file_name]"""
    record_op('reload_parties', *args)

def menu_create_new(*args) -> None:
    """menu_create_new, destination, text, [mesh_name], [flags], [script_no], [script_param]"""
    record_op('menu_create_new', *args)

def menu_add_item(*args) -> None:
    """menu_add_item, menu_no, text, [conditions_script_no], [consequences_script_no], [script_param]"""
    record_op('menu_add_item', *args)

def menu_clear_items(*args) -> None:
    """menu_clear_items, menu_no"""
    record_op('menu_clear_items', *args)

def menu_clear_generated(*args) -> None:
    """menu_clear_generated"""
    record_op('menu_clear_generated', *args)

def overlay_get_val(*args) -> None:
    """overlay_get_val, destination, overlay_no"""
    record_op('overlay_get_val', *args)

def presentation_activate(*args) -> None:
    """presentation_activate, presentation_no"""
    record_op('presentation_activate', *args)

def overlay_button_set_type(*args) -> None:
    """overlay_button_set_type, overlay_no, toggle_or_not, deselectable_or_not"""
    record_op('overlay_button_set_type', *args)

def overlay_get_scroll_pos(*args) -> None:
    """overlay_get_scroll_pos, destination_fixed_point, overlay_no, [horizontal]"""
    record_op('overlay_get_scroll_pos', *args)

def overlay_set_scroll_pos(*args) -> None:
    """overlay_set_scroll_pos, overlay_no, value_fixed_point, [horizontal]"""
    record_op('overlay_set_scroll_pos', *args)

def overlay_enable(*args) -> None:
    """overlay_enable, overlay_no, enable_or_disable"""
    record_op('overlay_enable', *args)

def overlay_item_set_text(*args) -> None:
    """overlay_item_set_text, overlay_no, item_no, text"""
    record_op('overlay_item_set_text', *args)

def start_conversation_presentation(*args) -> None:
    """start_conversation_presentation, presentation_no"""
    record_op('start_conversation_presentation', *args)

def array_create(*args) -> None:
    """array_create, destination, type_id, Dim 0, [Dim 1], [Dim 2], [Dim 3], [Dim 4], [Dim 5], [Dim 6], [Dim 7], [Dim 8], [Dim 9], [Dim 10], [Dim 11], [Dim 12], [Dim 13]"""
    record_op('array_create', *args)

def array_free(*args) -> None:
    """array_free, arrayID"""
    record_op('array_free', *args)

def array_copy(*args) -> None:
    """array_copy, destination, source arrayID"""
    record_op('array_copy', *args)

def array_save_file(*args) -> None:
    """array_save_file, arrayID, file"""
    record_op('array_save_file', *args)

def array_load_file(*args) -> None:
    """array_load_file, destination, file"""
    record_op('array_load_file', *args)

def array_delete_file(*args) -> None:
    """array_delete_file, file"""
    record_op('array_delete_file', *args)

def array_set_val(*args) -> None:
    """array_set_val, arrayID, value, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    record_op('array_set_val', *args)

def array_set_val_all(*args) -> None:
    """array_set_val_all, arrayID, value"""
    record_op('array_set_val_all', *args)

def array_get_val(*args) -> None:
    """array_get_val, destination, arrayID, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    record_op('array_get_val', *args)

def array_push(*args) -> None:
    """array_push, destination arrayID, source"""
    record_op('array_push', *args)

def array_pop(*args) -> None:
    """array_pop, destination, arrayID"""
    record_op('array_pop', *args)

def array_resize_dim(*args) -> None:
    """array_resize_dim, arrayID, dimIndex, size"""
    record_op('array_resize_dim', *args)

def array_get_dim_size(*args) -> None:
    """array_get_dim_size, destination, arrayID, dimIndex"""
    record_op('array_get_dim_size', *args)

def array_get_dim_count(*args) -> None:
    """array_get_dim_count, destination, arrayID"""
    record_op('array_get_dim_count', *args)

def array_get_type_id(*args) -> None:
    """array_get_type_id, destination, arrayID"""
    record_op('array_get_type_id', *args)

def array_sort(*args) -> None:
    """array_sort, arrayID, sortMode, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    record_op('array_sort', *args)

def array_sort_custom(*args) -> None:
    """array_sort_custom, arrayID, cmpScript, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    record_op('array_sort_custom', *args)

def array_eq(*args) -> None:
    """array_eq, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    record_op('array_eq', *args)

def array_neq(*args) -> None:
    """array_neq, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    record_op('array_neq', *args)

def array_gt(*args) -> None:
    """array_gt, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    record_op('array_gt', *args)

def array_ge(*args) -> None:
    """array_ge, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    record_op('array_ge', *args)

def array_lt(*args) -> None:
    """array_lt, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    record_op('array_lt', *args)

def array_le(*args) -> None:
    """array_le, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    record_op('array_le', *args)

def lua_get_top(*args) -> None:
    """lua_get_top, destination"""
    record_op('lua_get_top', *args)

def lua_set_top(*args) -> None:
    """lua_set_top, index"""
    record_op('lua_set_top', *args)

def lua_insert(*args) -> None:
    """lua_insert, index"""
    record_op('lua_insert', *args)

def lua_remove(*args) -> None:
    """lua_remove, index"""
    record_op('lua_remove', *args)

def lua_pop(*args) -> None:
    """lua_pop, value"""
    record_op('lua_pop', *args)

def lua_to_int(*args) -> None:
    """lua_to_int, destination, index"""
    record_op('lua_to_int', *args)

def lua_to_str(*args) -> None:
    """lua_to_str, string_register, index"""
    record_op('lua_to_str', *args)

def lua_to_pos(*args) -> None:
    """lua_to_pos, pos_register, index"""
    record_op('lua_to_pos', *args)

def lua_push_int(*args) -> None:
    """lua_push_int, value"""
    record_op('lua_push_int', *args)

def lua_push_str(*args) -> None:
    """lua_push_str, string_1"""
    record_op('lua_push_str', *args)

def lua_push_pos(*args) -> None:
    """lua_push_pos, pos_register"""
    record_op('lua_push_pos', *args)

def lua_get_type(*args) -> None:
    """lua_get_type, destination, index"""
    record_op('lua_get_type', *args)

def lua_call(*args) -> None:
    """lua_call, func_name, num_args"""
    record_op('lua_call', *args)

def lua_triggerCallback(*args) -> None:
    """lua_triggerCallback, reference, triggerPart, [context]"""
    record_op('lua_triggerCallback', *args)

def lua_test(*args) -> None:
    """lua_test, index"""
    record_op('lua_test', *args)

def skin_set_blood_color(*args) -> None:
    """skin_set_blood_color, skin_no, color"""
    record_op('skin_set_blood_color', *args)

def skeleton_model_set_bone_body_section(*args) -> None:
    """skeleton_model_set_bone_body_section, skeleton_model_name, bone_no, body_section"""
    record_op('skeleton_model_set_bone_body_section', *args)

def skeleton_model_clean_body_sections(*args) -> None:
    """skeleton_model_clean_body_sections, skeleton_model_name"""
    record_op('skeleton_model_clean_body_sections', *args)


import re as _re


def __getattr__(name):
    """Record operations absent from the catalog by their numeric op_<code> name."""
    if _re.fullmatch(r'op_\d+', name):
        def operation(*args) -> None:
            record_op(name, *args)
        operation.__name__ = name
        return operation
    raise AttributeError(f'module {__name__!r} has no attribute {name!r}')
