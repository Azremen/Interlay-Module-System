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
from .base import Entity


# Type alias for parameters
Param = Union[int, str, VarRef, Entity]


# --- Operations ---

def call_script(p0: Param = 0, p1: Param = 0) -> None:
    """call_script, script_id, [script_param...]"""
    pass

def end_try() -> None:
    """end_try"""
    pass

def try_begin() -> None:
    """try_begin"""
    pass

def else_try_begin() -> None:
    """else_try_begin"""
    pass

def try_for_range(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """try_for_range, destination, lower_bound, upper_bound"""
    pass

def try_for_range_backwards(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """try_for_range_backwards, destination, lower_bound, upper_bound"""
    pass

def break_loop() -> None:
    """break_loop"""
    pass

def continue_loop() -> None:
    """continue_loop"""
    pass

def try_for_parties(p0: Param = 0) -> None:
    """try_for_parties, destination"""
    pass

def try_for_agents(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """try_for_agents, destination, [position_no], [radius_fixed_point]"""
    pass

def try_for_prop_instances(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """try_for_prop_instances, destination, [object_id], [object_type]"""
    pass

def try_for_players(p0: Param = 0, p1: Param = 0) -> None:
    """try_for_players, destination, [skip_server]"""
    pass

def try_for_dict_keys(p0: Param = 0, p1: Param = 0) -> None:
    """try_for_dict_keys, cur_key_string_register, dict"""
    pass

def store_script_param_1(p0: Param = 0) -> None:
    """store_script_param_1, destination"""
    pass

def store_script_param_2(p0: Param = 0) -> None:
    """store_script_param_2, destination"""
    pass

def store_script_param(p0: Param = 0, p1: Param = 0) -> None:
    """store_script_param, destination, script_param_index"""
    pass

def ge(p0: Param = 0, p1: Param = 0) -> None:
    """ge, value1, value2"""
    pass

def eq(p0: Param = 0, p1: Param = 0) -> None:
    """eq, value1, value2"""
    pass

def gt(p0: Param = 0, p1: Param = 0) -> None:
    """gt, value1, value2"""
    pass

def is_between(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """is_between, value, lower_bound, upper_bound"""
    pass

def entering_town(p0: Param = 0) -> None:
    """entering_town, town_id"""
    pass

def map_free() -> None:
    """map_free"""
    pass

def encountered_party_is_attacker() -> None:
    """encountered_party_is_attacker"""
    pass

def conversation_screen_is_active() -> None:
    """conversation_screen_is_active"""
    pass

def in_meta_mission() -> None:
    """in_meta_mission"""
    pass

def set_player_troop(p0: Param = 0) -> None:
    """set_player_troop, troop_id"""
    pass

def store_repeat_object(p0: Param = 0) -> None:
    """store_repeat_object, destination"""
    pass

def is_cheat_mode_enabled() -> None:
    """is_cheat_mode_enabled"""
    pass

def get_operation_set_version(p0: Param = 0) -> None:
    """get_operation_set_version, destination"""
    pass

def set_physics_delta_time(p0: Param = 0) -> None:
    """set_physics_delta_time, fixed_value"""
    pass

def set_result_string(p0: Param = 0) -> None:
    """set_result_string, string"""
    pass

def is_camera_in_first_person() -> None:
    """is_camera_in_first_person"""
    pass

def set_camera_in_first_person(p0: Param = 0) -> None:
    """set_camera_in_first_person, value"""
    pass

def game_key_get_mapped_key_name(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """game_key_get_mapped_key_name, string_register, game_key, [alternative]"""
    pass

def key_is_down(p0: Param = 0, p1: Param = 0) -> None:
    """key_is_down, key_code, [bypass_console_check]"""
    pass

def key_clicked(p0: Param = 0, p1: Param = 0) -> None:
    """key_clicked, key_code, [bypass_console_check]"""
    pass

def game_key_is_down(p0: Param = 0, p1: Param = 0) -> None:
    """game_key_is_down, game_key_code, [bypass_console_check]"""
    pass

def game_key_clicked(p0: Param = 0, p1: Param = 0) -> None:
    """game_key_clicked, game_key_code, [bypass_console_check]"""
    pass

def mouse_get_position(p0: Param = 0) -> None:
    """mouse_get_position, position"""
    pass

def omit_key_once(p0: Param = 0) -> None:
    """omit_key_once, key_code"""
    pass

def clear_omitted_keys() -> None:
    """clear_omitted_keys"""
    pass

def get_global_cloud_amount(p0: Param = 0) -> None:
    """get_global_cloud_amount, destination"""
    pass

def set_global_cloud_amount(p0: Param = 0) -> None:
    """set_global_cloud_amount, value"""
    pass

def get_global_haze_amount(p0: Param = 0) -> None:
    """get_global_haze_amount, destination"""
    pass

def set_global_haze_amount(p0: Param = 0) -> None:
    """set_global_haze_amount, value"""
    pass

def hero_can_join(p0: Param = 0) -> None:
    """hero_can_join, [party_id]"""
    pass

def hero_can_join_as_prisoner(p0: Param = 0) -> None:
    """hero_can_join_as_prisoner, [party_id]"""
    pass

def party_can_join() -> None:
    """party_can_join"""
    pass

def party_can_join_as_prisoner() -> None:
    """party_can_join_as_prisoner"""
    pass

def troops_can_join(p0: Param = 0) -> None:
    """troops_can_join, value"""
    pass

def troops_can_join_as_prisoner(p0: Param = 0) -> None:
    """troops_can_join_as_prisoner, value"""
    pass

def party_can_join_party(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_can_join_party, joiner_party_id, host_party_id, [flip_prisoners]"""
    pass

def party_end_battle(p0: Param = 0) -> None:
    """party_end_battle, party_no"""
    pass

def main_party_has_troop(p0: Param = 0) -> None:
    """main_party_has_troop, troop_id"""
    pass

def party_is_in_town(p0: Param = 0, p1: Param = 0) -> None:
    """party_is_in_town, party_id, town_party_id"""
    pass

def party_is_in_any_town(p0: Param = 0) -> None:
    """party_is_in_any_town, party_id"""
    pass

def party_is_active(p0: Param = 0) -> None:
    """party_is_active, party_id"""
    pass

def player_has_item(p0: Param = 0) -> None:
    """player_has_item, item_id"""
    pass

def troop_has_item_equipped(p0: Param = 0, p1: Param = 0) -> None:
    """troop_has_item_equipped, troop_id, item_id"""
    pass

def troop_is_mounted(p0: Param = 0) -> None:
    """troop_is_mounted, troop_id"""
    pass

def troop_is_guarantee_ranged(p0: Param = 0) -> None:
    """troop_is_guarantee_ranged, troop_id"""
    pass

def troop_is_guarantee_horse(p0: Param = 0) -> None:
    """troop_is_guarantee_horse, troop_id"""
    pass

def check_quest_active(p0: Param = 0) -> None:
    """check_quest_active, quest_id"""
    pass

def check_quest_finished(p0: Param = 0) -> None:
    """check_quest_finished, quest_id"""
    pass

def check_quest_succeeded(p0: Param = 0) -> None:
    """check_quest_succeeded, quest_id"""
    pass

def check_quest_failed(p0: Param = 0) -> None:
    """check_quest_failed, quest_id"""
    pass

def check_quest_concluded(p0: Param = 0) -> None:
    """check_quest_concluded, quest_id"""
    pass

def is_trial_version() -> None:
    """is_trial_version"""
    pass

def is_edit_mode_enabled() -> None:
    """is_edit_mode_enabled"""
    pass

def options_get_damage_to_player(p0: Param = 0) -> None:
    """options_get_damage_to_player, destination"""
    pass

def options_set_damage_to_player(p0: Param = 0) -> None:
    """options_set_damage_to_player, value"""
    pass

def options_get_damage_to_friends(p0: Param = 0) -> None:
    """options_get_damage_to_friends, destination"""
    pass

def options_set_damage_to_friends(p0: Param = 0) -> None:
    """options_set_damage_to_friends, value"""
    pass

def options_get_combat_ai(p0: Param = 0) -> None:
    """options_get_combat_ai, destination"""
    pass

def options_set_combat_ai(p0: Param = 0) -> None:
    """options_set_combat_ai, value"""
    pass

def options_get_campaign_ai(p0: Param = 0) -> None:
    """options_get_campaign_ai, destination"""
    pass

def options_set_campaign_ai(p0: Param = 0) -> None:
    """options_set_campaign_ai, value"""
    pass

def options_get_combat_speed(p0: Param = 0) -> None:
    """options_get_combat_speed, destination"""
    pass

def options_set_combat_speed(p0: Param = 0) -> None:
    """options_set_combat_speed, value"""
    pass

def options_get_battle_size(p0: Param = 0) -> None:
    """options_get_battle_size, destination"""
    pass

def options_set_battle_size(p0: Param = 0) -> None:
    """options_set_battle_size, value"""
    pass

def profile_get_banner_id(p0: Param = 0) -> None:
    """profile_get_banner_id, destination"""
    pass

def profile_set_banner_id(p0: Param = 0) -> None:
    """profile_set_banner_id, value"""
    pass

def get_achievement_stat(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """get_achievement_stat, destination, achievement_id, stat_index"""
    pass

def set_achievement_stat(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """set_achievement_stat, achievement_id, stat_index, value"""
    pass

def unlock_achievement(p0: Param = 0) -> None:
    """unlock_achievement, achievement_id"""
    pass

def send_message_to_url(p0: Param = 0, p1: Param = 0) -> None:
    """send_message_to_url, string_id, encode_url"""
    pass

def multiplayer_send_message_to_server(p0: Param = 0) -> None:
    """multiplayer_send_message_to_server, message_type"""
    pass

def multiplayer_send_int_to_server(p0: Param = 0, p1: Param = 0) -> None:
    """multiplayer_send_int_to_server, message_type, value"""
    pass

def multiplayer_send_2_int_to_server(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """multiplayer_send_2_int_to_server, message_type, value, value"""
    pass

def multiplayer_send_3_int_to_server(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """multiplayer_send_3_int_to_server, message_type, value, value, value"""
    pass

def multiplayer_send_4_int_to_server(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """multiplayer_send_4_int_to_server, message_type, value, value, value, value"""
    pass

def multiplayer_send_string_to_server(p0: Param = 0, p1: Param = 0) -> None:
    """multiplayer_send_string_to_server, message_type, string_id"""
    pass

def multiplayer_send_message_to_player(p0: Param = 0, p1: Param = 0) -> None:
    """multiplayer_send_message_to_player, player_id, message_type"""
    pass

def multiplayer_send_int_to_player(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """multiplayer_send_int_to_player, player_id, message_type, value"""
    pass

def multiplayer_send_2_int_to_player(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """multiplayer_send_2_int_to_player, player_id, message_type, value, value"""
    pass

def multiplayer_send_3_int_to_player(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """multiplayer_send_3_int_to_player, player_id, message_type, value, value, value"""
    pass

def multiplayer_send_4_int_to_player(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0) -> None:
    """multiplayer_send_4_int_to_player, player_id, message_type, value, value, value, value"""
    pass

def multiplayer_send_string_to_player(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """multiplayer_send_string_to_player, player_id, message_type, string_id"""
    pass

def get_max_players(p0: Param = 0) -> None:
    """get_max_players, destination"""
    pass

def player_is_active(p0: Param = 0) -> None:
    """player_is_active, player_id"""
    pass

def player_get_team_no(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_team_no, destination, player_id"""
    pass

def player_set_team_no(p0: Param = 0, p1: Param = 0) -> None:
    """player_set_team_no, player_id, team_id"""
    pass

def player_get_troop_id(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_troop_id, destination, player_id"""
    pass

def player_set_troop_id(p0: Param = 0, p1: Param = 0) -> None:
    """player_set_troop_id, player_id, troop_id"""
    pass

def player_get_agent_id(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_agent_id, destination, player_id"""
    pass

def player_get_gold(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_gold, destination, player_id"""
    pass

def player_set_gold(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """player_set_gold, player_id, value, max_value"""
    pass

def player_spawn_new_agent(p0: Param = 0, p1: Param = 0) -> None:
    """player_spawn_new_agent, player_id, entry_point"""
    pass

def player_add_spawn_item(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """player_add_spawn_item, player_id, item_slot_no, item_id"""
    pass

def multiplayer_get_my_team(p0: Param = 0) -> None:
    """multiplayer_get_my_team, destination"""
    pass

def multiplayer_get_my_troop(p0: Param = 0) -> None:
    """multiplayer_get_my_troop, destination"""
    pass

def multiplayer_set_my_troop(p0: Param = 0) -> None:
    """multiplayer_set_my_troop, destination"""
    pass

def multiplayer_get_my_gold(p0: Param = 0) -> None:
    """multiplayer_get_my_gold, destination"""
    pass

def multiplayer_get_my_player(p0: Param = 0) -> None:
    """multiplayer_get_my_player, destination"""
    pass

def multiplayer_clear_scene() -> None:
    """multiplayer_clear_scene"""
    pass

def multiplayer_is_server() -> None:
    """multiplayer_is_server"""
    pass

def multiplayer_is_dedicated_server() -> None:
    """multiplayer_is_dedicated_server"""
    pass

def game_in_multiplayer_mode() -> None:
    """game_in_multiplayer_mode"""
    pass

def multiplayer_make_everyone_enemy() -> None:
    """multiplayer_make_everyone_enemy"""
    pass

def player_control_agent(p0: Param = 0, p1: Param = 0) -> None:
    """player_control_agent, player_id, agent_id"""
    pass

def player_get_item_id(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """player_get_item_id, destination, player_id, item_slot_no"""
    pass

def player_get_banner_id(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_banner_id, destination, player_id"""
    pass

def game_get_reduce_campaign_ai(p0: Param = 0) -> None:
    """game_get_reduce_campaign_ai, destination"""
    pass

def multiplayer_find_spawn_point(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """multiplayer_find_spawn_point, destination, team_no, examine_all_spawn_points, is_horseman"""
    pass

def set_spawn_effector_scene_prop_kind(p0: Param = 0, p1: Param = 0) -> None:
    """set_spawn_effector_scene_prop_kind, team_no, scene_prop_kind_no"""
    pass

def set_spawn_effector_scene_prop_id(p0: Param = 0, p1: Param = 0) -> None:
    """set_spawn_effector_scene_prop_id, team_no, scene_prop_id"""
    pass

def player_set_is_admin(p0: Param = 0, p1: Param = 0) -> None:
    """player_set_is_admin, player_id, value"""
    pass

def player_is_admin(p0: Param = 0) -> None:
    """player_is_admin, player_id"""
    pass

def player_get_score(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_score, destination, player_id"""
    pass

def player_set_score(p0: Param = 0, p1: Param = 0) -> None:
    """player_set_score, player_id, value"""
    pass

def player_get_kill_count(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_kill_count, destination, player_id"""
    pass

def player_set_kill_count(p0: Param = 0, p1: Param = 0) -> None:
    """player_set_kill_count, player_id, value"""
    pass

def player_get_death_count(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_death_count, destination, player_id"""
    pass

def player_set_death_count(p0: Param = 0, p1: Param = 0) -> None:
    """player_set_death_count, player_id, value"""
    pass

def player_get_ping(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_ping, destination, player_id"""
    pass

def player_is_busy_with_menus(p0: Param = 0) -> None:
    """player_is_busy_with_menus, player_id"""
    pass

def player_get_is_muted(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_is_muted, destination, player_id"""
    pass

def player_set_is_muted(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """player_set_is_muted, player_id, value, [mute_for_everyone]"""
    pass

def player_get_unique_id(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_unique_id, destination, player_id"""
    pass

def player_get_gender(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_gender, destination, player_id"""
    pass

def team_get_bot_kill_count(p0: Param = 0, p1: Param = 0) -> None:
    """team_get_bot_kill_count, destination, team_id"""
    pass

def team_set_bot_kill_count(p0: Param = 0, p1: Param = 0) -> None:
    """team_get_bot_kill_count, destination, team_id"""
    pass

def team_get_bot_death_count(p0: Param = 0, p1: Param = 0) -> None:
    """team_get_bot_death_count, destination, team_id"""
    pass

def team_set_bot_death_count(p0: Param = 0, p1: Param = 0) -> None:
    """team_get_bot_death_count, destination, team_id"""
    pass

def team_get_kill_count(p0: Param = 0, p1: Param = 0) -> None:
    """team_get_kill_count, destination, team_id"""
    pass

def team_get_score(p0: Param = 0, p1: Param = 0) -> None:
    """team_get_score, destination, team_id"""
    pass

def team_set_score(p0: Param = 0, p1: Param = 0) -> None:
    """team_set_score, team_id, value"""
    pass

def team_set_faction(p0: Param = 0, p1: Param = 0) -> None:
    """team_set_faction, team_id, faction_id"""
    pass

def team_get_faction(p0: Param = 0, p1: Param = 0) -> None:
    """team_get_faction, destination, team_id"""
    pass

def player_save_picked_up_items_for_next_spawn(p0: Param = 0) -> None:
    """player_save_picked_up_items_for_next_spawn, player_id"""
    pass

def player_get_value_of_original_items(p0: Param = 0, p1: Param = 0) -> None:
    """player_get_value_of_original_items, destination, player_id"""
    pass

def player_item_slot_is_picked_up(p0: Param = 0, p1: Param = 0) -> None:
    """player_item_slot_is_picked_up, player_id, item_slot_no"""
    pass

def kick_player(p0: Param = 0) -> None:
    """kick_player, player_id"""
    pass

def ban_player(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """ban_player, player_id, value, player_id"""
    pass

def save_ban_info_of_player(p0: Param = 0) -> None:
    """save_ban_info_of_player, player_id"""
    pass

def ban_player_using_saved_ban_info() -> None:
    """ban_player_using_saved_ban_info"""
    pass

def start_multiplayer_mission(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """start_multiplayer_mission, mission_template_id, scene_id, started_manually"""
    pass

def server_add_message_to_log(p0: Param = 0) -> None:
    """server_add_message_to_log, string_id"""
    pass

def server_get_renaming_server_allowed(p0: Param = 0) -> None:
    """server_get_renaming_server_allowed, destination"""
    pass

def server_get_changing_game_type_allowed(p0: Param = 0) -> None:
    """server_get_changing_game_type_allowed, destination"""
    pass

def server_set_anti_cheat(p0: Param = 0) -> None:
    """server_set_anti_cheat, value"""
    pass

def server_get_combat_speed(p0: Param = 0) -> None:
    """server_get_combat_speed, destination"""
    pass

def server_set_combat_speed(p0: Param = 0) -> None:
    """server_set_combat_speed, value"""
    pass

def server_get_friendly_fire(p0: Param = 0) -> None:
    """server_get_friendly_fire, destination"""
    pass

def server_set_friendly_fire(p0: Param = 0) -> None:
    """server_set_friendly_fire, value"""
    pass

def server_get_control_block_dir(p0: Param = 0) -> None:
    """server_get_control_block_dir, destination"""
    pass

def server_set_control_block_dir(p0: Param = 0) -> None:
    """server_set_control_block_dir, value"""
    pass

def server_set_password(p0: Param = 0) -> None:
    """server_set_password, string_id"""
    pass

def server_get_add_to_game_servers_list(p0: Param = 0) -> None:
    """server_get_add_to_game_servers_list, destination"""
    pass

def server_set_add_to_game_servers_list(p0: Param = 0) -> None:
    """server_set_add_to_game_servers_list, value"""
    pass

def server_get_ghost_mode(p0: Param = 0) -> None:
    """server_get_ghost_mode, destination"""
    pass

def server_set_ghost_mode(p0: Param = 0) -> None:
    """server_set_ghost_mode, value"""
    pass

def server_set_name(p0: Param = 0) -> None:
    """server_set_name, string_id"""
    pass

def server_get_max_num_players(p0: Param = 0) -> None:
    """server_get_max_num_players, destination"""
    pass

def server_set_max_num_players(p0: Param = 0, p1: Param = 0) -> None:
    """server_set_max_num_players, max_players, [max_private_players]"""
    pass

def server_set_welcome_message(p0: Param = 0) -> None:
    """server_set_welcome_message, string_id"""
    pass

def server_get_melee_friendly_fire(p0: Param = 0) -> None:
    """server_get_melee_friendly_fire, destination"""
    pass

def server_set_melee_friendly_fire(p0: Param = 0) -> None:
    """server_set_melee_friendly_fire, value"""
    pass

def server_get_friendly_fire_damage_self_ratio(p0: Param = 0) -> None:
    """server_get_friendly_fire_damage_self_ratio, destination"""
    pass

def server_set_friendly_fire_damage_self_ratio(p0: Param = 0) -> None:
    """server_set_friendly_fire_damage_self_ratio, value"""
    pass

def server_get_friendly_fire_damage_friend_ratio(p0: Param = 0) -> None:
    """server_get_friendly_fire_damage_friend_ratio, destination"""
    pass

def server_set_friendly_fire_damage_friend_ratio(p0: Param = 0) -> None:
    """server_set_friendly_fire_damage_friend_ratio, value"""
    pass

def server_get_anti_cheat(p0: Param = 0) -> None:
    """server_get_anti_cheat, destination"""
    pass

def troop_set_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_set_slot, troop_id, slot_no, value"""
    pass

def party_set_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_set_slot, party_id, slot_no, value"""
    pass

def faction_set_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """faction_set_slot, faction_id, slot_no, value"""
    pass

def scene_set_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_set_slot, scene_id, slot_no, value"""
    pass

def party_template_set_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_template_set_slot, party_template_id, slot_no, value"""
    pass

def agent_set_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_slot, agent_id, slot_no, value"""
    pass

def quest_set_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """quest_set_slot, quest_id, slot_no, value"""
    pass

def item_set_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """item_set_slot, item_id, slot_no, value"""
    pass

def player_set_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """player_set_slot, player_id, slot_no, value"""
    pass

def team_set_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_set_slot, team_id, slot_no, value"""
    pass

def scene_prop_set_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_prop_set_slot, scene_prop_instance_id, slot_no, value"""
    pass

def troop_get_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_get_slot, destination, troop_id, slot_no"""
    pass

def party_get_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_get_slot, destination, party_id, slot_no"""
    pass

def faction_get_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """faction_get_slot, destination, faction_id, slot_no"""
    pass

def scene_get_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_get_slot, destination, scene_id, slot_no"""
    pass

def party_template_get_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_template_get_slot, destination, party_template_id, slot_no"""
    pass

def agent_get_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_slot, destination, agent_id, slot_no"""
    pass

def quest_get_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """quest_get_slot, destination, quest_id, slot_no"""
    pass

def item_get_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """item_get_slot, destination, item_id, slot_no"""
    pass

def player_get_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """player_get_slot, destination, player_id, slot_no"""
    pass

def team_get_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_get_slot, destination, player_id, slot_no"""
    pass

def scene_prop_get_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_prop_get_slot, destination, scene_prop_instance_id, slot_no"""
    pass

def troop_slot_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_slot_eq, troop_id, slot_no, value"""
    pass

def party_slot_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_slot_eq, party_id, slot_no, value"""
    pass

def faction_slot_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """faction_slot_eq, faction_id, slot_no, value"""
    pass

def scene_slot_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_slot_eq, scene_id, slot_no, value"""
    pass

def party_template_slot_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_template_slot_eq, party_template_id, slot_no, value"""
    pass

def agent_slot_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_slot_eq, agent_id, slot_no, value"""
    pass

def quest_slot_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """quest_slot_eq, quest_id, slot_no, value"""
    pass

def item_slot_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """item_slot_eq, item_id, slot_no, value"""
    pass

def player_slot_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """player_slot_eq, player_id, slot_no, value"""
    pass

def team_slot_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_slot_eq, team_id, slot_no, value"""
    pass

def scene_prop_slot_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_prop_slot_eq, scene_prop_instance_id, slot_no, value"""
    pass

def troop_slot_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_slot_ge, troop_id, slot_no, value"""
    pass

def party_slot_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_slot_ge, party_id, slot_no, value"""
    pass

def faction_slot_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """faction_slot_ge, faction_id, slot_no, value"""
    pass

def scene_slot_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_slot_ge, scene_id, slot_no, value"""
    pass

def party_template_slot_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_template_slot_ge, party_template_id, slot_no, value"""
    pass

def agent_slot_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_slot_ge, agent_id, slot_no, value"""
    pass

def quest_slot_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """quest_slot_ge, quest_id, slot_no, value"""
    pass

def item_slot_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """item_slot_ge, item_id, slot_no, value"""
    pass

def player_slot_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """player_slot_ge, player_id, slot_no, value"""
    pass

def team_slot_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_slot_ge, team_id, slot_no, value"""
    pass

def scene_prop_slot_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_prop_slot_ge, scene_prop_instance_id, slot_no, value"""
    pass

def play_sound_at_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """play_sound_at_position, sound_id, position, [options]"""
    pass

def play_sound(p0: Param = 0, p1: Param = 0) -> None:
    """play_sound, sound_id, [options]"""
    pass

def play_track(p0: Param = 0, p1: Param = 0) -> None:
    """play_track, track_id, [options]"""
    pass

def play_cue_track(p0: Param = 0) -> None:
    """play_cue_track, track_id"""
    pass

def music_set_situation(p0: Param = 0) -> None:
    """music_set_situation, situation_type"""
    pass

def music_set_culture(p0: Param = 0) -> None:
    """music_set_culture, culture_type"""
    pass

def stop_all_sounds(p0: Param = 0) -> None:
    """stop_all_sounds, [options]"""
    pass

def store_last_sound_channel(p0: Param = 0) -> None:
    """store_last_sound_channel, destination"""
    pass

def stop_sound_channel(p0: Param = 0) -> None:
    """stop_sound_channel, sound_channel_no"""
    pass

def copy_position(p0: Param = 0, p1: Param = 0) -> None:
    """copy_position, position_target, position_source"""
    pass

def init_position(p0: Param = 0) -> None:
    """init_position, position"""
    pass

def get_trigger_object_position(p0: Param = 0) -> None:
    """get_trigger_object_position, position"""
    pass

def get_angle_between_positions(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """get_angle_between_positions, destination_fixed_point, position_no_1, position_no_2"""
    pass

def position_has_line_of_sight_to_position(p0: Param = 0, p1: Param = 0) -> None:
    """position_has_line_of_sight_to_position, position_no_1, position_no_2"""
    pass

def get_distance_between_positions(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """get_distance_between_positions, destination, position_no_1, position_no_2"""
    pass

def get_distance_between_positions_in_meters(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """get_distance_between_positions_in_meters, destination, position_no_1, position_no_2"""
    pass

def get_sq_distance_between_positions(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """get_sq_distance_between_positions, destination, position_no_1, position_no_2"""
    pass

def get_sq_distance_between_positions_in_meters(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """get_sq_distance_between_positions_in_meters, destination, position_no_1, position_no_2"""
    pass

def position_is_behind_position(p0: Param = 0, p1: Param = 0) -> None:
    """position_is_behind_position, position_base, position_to_check"""
    pass

def get_sq_distance_between_position_heights(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """get_sq_distance_between_position_heights, destination, position_no_1, position_no_2"""
    pass

def position_transform_position_to_parent(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_transform_position_to_parent, position_dest, position_anchor, position_relative_to_anchor"""
    pass

def position_transform_position_to_local(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_transform_position_to_local, position_dest, position_anchor, position_source"""
    pass

def position_copy_rotation(p0: Param = 0, p1: Param = 0) -> None:
    """position_copy_rotation, position_target, position_source"""
    pass

def position_copy_origin(p0: Param = 0, p1: Param = 0) -> None:
    """position_copy_origin, position_target, position_source"""
    pass

def position_move_x(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_move_x, position, movement, [value]"""
    pass

def position_move_y(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_move_y, position, movement,[value]"""
    pass

def position_move_z(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_move_z, position, movement,[value]"""
    pass

def position_rotate_x(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_rotate_x, position_register, angle, [use_global_axis]"""
    pass

def position_rotate_y(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_rotate_y, position_register, angle, [use_global_axis]"""
    pass

def position_rotate_z(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_rotate_z, position_register, angle, [use_global_axis]"""
    pass

def position_get_x(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_x, destination_fixed_point, position"""
    pass

def position_get_y(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_y, destination_fixed_point, position"""
    pass

def position_get_z(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_z, destination_fixed_point, position"""
    pass

def position_set_x(p0: Param = 0, p1: Param = 0) -> None:
    """position_set_x, position, value_fixed_point"""
    pass

def position_set_y(p0: Param = 0, p1: Param = 0) -> None:
    """position_set_y, position, value_fixed_point"""
    pass

def position_set_z(p0: Param = 0, p1: Param = 0) -> None:
    """position_set_z, position, value_fixed_point"""
    pass

def position_rotate_z_floating(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_rotate_z_floating, position_register, angle_fixed_point, [use_global_axis]"""
    pass

def position_get_scale_x(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_scale_x, destination_fixed_point, position"""
    pass

def position_get_scale_y(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_scale_y, destination_fixed_point, position"""
    pass

def position_get_scale_z(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_scale_z, destination_fixed_point, position"""
    pass

def position_rotate_x_floating(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_rotate_x_floating, position_register, angle_fixed_point, [use_global_axis]"""
    pass

def position_rotate_y_floating(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_rotate_y_floating, position_register, angle_fixed_point, [use_global_axis]"""
    pass

def position_get_rotation_around_z(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_rotation_around_z, destination, position"""
    pass

def position_normalize_origin(p0: Param = 0, p1: Param = 0) -> None:
    """position_normalize_origin, destination_fixed_point, position"""
    pass

def position_get_rotation_around_x(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_rotation_around_x, destination, position"""
    pass

def position_get_rotation_around_y(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_rotation_around_y, destination, position"""
    pass

def position_set_scale_x(p0: Param = 0, p1: Param = 0) -> None:
    """position_set_scale_x, position, value_fixed_point"""
    pass

def position_set_scale_y(p0: Param = 0, p1: Param = 0) -> None:
    """position_set_scale_y, position, value_fixed_point"""
    pass

def position_set_scale_z(p0: Param = 0, p1: Param = 0) -> None:
    """position_set_scale_z, position, value_fixed_point"""
    pass

def position_get_screen_projection(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_screen_projection, position_screen, position_world"""
    pass

def mouse_get_world_projection(p0: Param = 0, p1: Param = 0) -> None:
    """mouse_get_world_projection, position_no_1, position_no_2"""
    pass

def position_set_z_to_ground_level(p0: Param = 0) -> None:
    """position_set_z_to_ground_level, position"""
    pass

def position_get_distance_to_terrain(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_distance_to_terrain, destination_fixed_point, position"""
    pass

def position_get_distance_to_ground_level(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_distance_to_ground_level, destination_fixed_point, position"""
    pass

def start_presentation(p0: Param = 0) -> None:
    """start_presentation, presentation_id"""
    pass

def start_background_presentation(p0: Param = 0) -> None:
    """start_background_presentation, presentation_id"""
    pass

def presentation_set_duration(p0: Param = 0) -> None:
    """presentation_set_duration, duration-in-1/100-seconds"""
    pass

def is_presentation_active(p0: Param = 0) -> None:
    """is_presentation_active, presentation_id"""
    pass

def create_text_overlay(p0: Param = 0, p1: Param = 0) -> None:
    """create_text_overlay, destination, string_id"""
    pass

def create_mesh_overlay(p0: Param = 0, p1: Param = 0) -> None:
    """create_mesh_overlay, destination, mesh_id"""
    pass

def create_button_overlay(p0: Param = 0, p1: Param = 0) -> None:
    """create_button_overlay, destination, string_id"""
    pass

def create_image_button_overlay(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """create_image_button_overlay, destination, mesh_id, mesh_id"""
    pass

def create_slider_overlay(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """create_slider_overlay, destination, min_value, max_value"""
    pass

def create_progress_overlay(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """create_progress_overlay, destination, min_value, max_value"""
    pass

def create_combo_button_overlay(p0: Param = 0) -> None:
    """create_combo_button_overlay, destination"""
    pass

def create_text_box_overlay(p0: Param = 0) -> None:
    """create_text_box_overlay, destination"""
    pass

def create_check_box_overlay(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """create_check_box_overlay, destination, checkbox_off_mesh, checkbox_on_mesh"""
    pass

def create_simple_text_box_overlay(p0: Param = 0) -> None:
    """create_simple_text_box_overlay, destination"""
    pass

def overlay_set_text(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_text, overlay_id, string_id"""
    pass

def overlay_set_color(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_color, overlay_id, color"""
    pass

def overlay_set_alpha(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_alpha, overlay_id, alpha"""
    pass

def overlay_set_hilight_color(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_hilight_color, overlay_id, color"""
    pass

def overlay_set_hilight_alpha(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_hilight_alpha, overlay_id, alpha"""
    pass

def overlay_set_size(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_size, overlay_id, position"""
    pass

def overlay_set_position(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_position, overlay_id, position"""
    pass

def overlay_set_val(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_val, overlay_id, value"""
    pass

def overlay_set_boundaries(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """overlay_set_boundaries, overlay_id, min_value, max_value"""
    pass

def overlay_set_area_size(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_area_size, overlay_id, position"""
    pass

def overlay_set_mesh_rotation(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_mesh_rotation, overlay_id, position"""
    pass

def overlay_add_item(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_add_item, overlay_id, string_id"""
    pass

def overlay_animate_to_color(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """overlay_animate_to_color, overlay_id, duration-in-1/1000-seconds, color"""
    pass

def overlay_animate_to_alpha(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """overlay_animate_to_alpha, overlay_id, duration-in-1/1000-seconds, color"""
    pass

def overlay_animate_to_highlight_color(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """overlay_animate_to_highlight_color, overlay_id, duration-in-1/1000-seconds, color"""
    pass

def overlay_animate_to_highlight_alpha(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """overlay_animate_to_highlight_alpha, overlay_id, duration-in-1/1000-seconds, color"""
    pass

def overlay_animate_to_size(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """overlay_animate_to_size, overlay_id, duration-in-1/1000-seconds, position"""
    pass

def overlay_animate_to_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """overlay_animate_to_position, overlay_id, duration-in-1/1000-seconds, position"""
    pass

def create_image_button_overlay_with_tableau_material(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """create_image_button_overlay_with_tableau_material, destination, mesh_id, tableau_material_id, value"""
    pass

def create_mesh_overlay_with_tableau_material(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """create_mesh_overlay_with_tableau_material, destination, mesh_id, tableau_material_id, value"""
    pass

def create_game_button_overlay(p0: Param = 0, p1: Param = 0) -> None:
    """create_game_button_overlay, destination, string_id"""
    pass

def create_in_game_button_overlay(p0: Param = 0, p1: Param = 0) -> None:
    """create_in_game_button_overlay, destination, string_id"""
    pass

def create_number_box_overlay(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """create_number_box_overlay, destination, min_value, max_value"""
    pass

def create_listbox_overlay(p0: Param = 0) -> None:
    """create_list_box_overlay, destination"""
    pass

def create_mesh_overlay_with_item_id(p0: Param = 0, p1: Param = 0) -> None:
    """create_mesh_overlay_with_item_id, destination, item_id"""
    pass

def set_container_overlay(p0: Param = 0) -> None:
    """set_container_overlay, overlay_id"""
    pass

def overlay_get_position(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_get_position, position, overlay_id"""
    pass

def overlay_set_display(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_display, overlay_id, value"""
    pass

def create_combo_label_overlay(p0: Param = 0) -> None:
    """create_combo_label_overlay, destination"""
    pass

def overlay_obtain_focus(p0: Param = 0) -> None:
    """overlay_obtain_focus, overlay_id"""
    pass

def overlay_set_tooltip(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_tooltip, overlay_id, string_id"""
    pass

def overlay_set_container_overlay(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_container_overlay, overlay_id, container_overlay_id"""
    pass

def overlay_set_additional_render_height(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_additional_render_height, overlay_id, height_adder"""
    pass

def overlay_set_material(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_material, overlay_id, string_no"""
    pass

def show_object_details_overlay(p0: Param = 0) -> None:
    """show_object_details_overlay, value"""
    pass

def show_item_details(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """show_item_details, item_id, position, price_multiplier_percentile"""
    pass

def close_item_details() -> None:
    """close_item_details"""
    pass

def show_item_details_with_modifier(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """show_item_details_with_modifier, item_id, item_modifier, position, price_multiplier_percentile"""
    pass

def context_menu_add_item(p0: Param = 0, p1: Param = 0) -> None:
    """context_menu_add_item, string_id, value"""
    pass

def auto_save() -> None:
    """auto_save"""
    pass

def allow_ironman(p0: Param = 0) -> None:
    """allow_ironman, value"""
    pass

def get_average_game_difficulty(p0: Param = 0) -> None:
    """get_average_game_difficulty, destination"""
    pass

def get_level_boundary(p0: Param = 0, p1: Param = 0) -> None:
    """get_level_boundary, destination, level_no"""
    pass

def all_enemies_defeated(p0: Param = 0) -> None:
    """all_enemies_defeated, [time-value]"""
    pass

def is_vanilla_warband() -> None:
    """is_vanilla_warband"""
    pass

def num_active_teams_le(p0: Param = 0) -> None:
    """num_active_teams_le, value"""
    pass

def main_hero_fallen() -> None:
    """main_hero_fallen"""
    pass

def finish_party_battle_mode() -> None:
    """finish_party_battle_mode"""
    pass

def set_party_battle_mode() -> None:
    """set_party_battle_mode"""
    pass

def set_camera_follow_party(p0: Param = 0) -> None:
    """set_camera_follow_party, party_id"""
    pass

def start_map_conversation(p0: Param = 0) -> None:
    """start_map_conversation,troop_id"""
    pass

def rest_for_hours(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """rest_for_hours, rest_time_in_hours, [time_speed_multiplier], [remain_attackable]"""
    pass

def rest_for_hours_interactive(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """rest_for_hours_interactive, rest_time_in_hours, [time_speed_multiplier], [remain_attackable]"""
    pass

def add_xp_to_troop(p0: Param = 0, p1: Param = 0) -> None:
    """add_xp_to_troop, value, [troop_id]"""
    pass

def add_gold_as_xp(p0: Param = 0, p1: Param = 0) -> None:
    """add_gold_as_xp, value, [troop_id]"""
    pass

def add_xp_as_reward(p0: Param = 0) -> None:
    """add_xp_as_reward, value"""
    pass

def add_gold_to_party(p0: Param = 0, p1: Param = 0) -> None:
    """add_gold_to_party, value, party_id"""
    pass

def set_party_creation_random_limits(p0: Param = 0, p1: Param = 0) -> None:
    """set_party_creation_random_limits, min_value, max_value"""
    pass

def add_info_page_note_tableau_mesh(p0: Param = 0, p1: Param = 0) -> None:
    """add_info_page_note_tableau_mesh, info_page_id, tableau_material_id"""
    pass

def add_info_page_note_from_dialog(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """add_info_page_note_from_dialog, info_page_id, note_slot_no, expires_with_time"""
    pass

def add_info_page_note_from_sreg(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """add_info_page_note_from_sreg, info_page_id, note_slot_no, string_id, expires_with_time"""
    pass

def troop_set_note_available(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_note_available, troop_id, value"""
    pass

def faction_set_note_available(p0: Param = 0, p1: Param = 0) -> None:
    """faction_set_note_available, faction_id, value"""
    pass

def party_set_note_available(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_note_available, party_id, value"""
    pass

def quest_set_note_available(p0: Param = 0, p1: Param = 0) -> None:
    """quest_set_note_available, quest_id, value"""
    pass

def spawn_around_party(p0: Param = 0, p1: Param = 0) -> None:
    """spawn_around_party, party_id, party_template_id"""
    pass

def set_spawn_radius(p0: Param = 0) -> None:
    """set_spawn_radius, value"""
    pass

def display_debug_message(p0: Param = 0, p1: Param = 0) -> None:
    """display_debug_message, string_id, [hex_colour_code]"""
    pass

def display_log_message(p0: Param = 0, p1: Param = 0) -> None:
    """display_log_message, string_id, [hex_colour_code]"""
    pass

def display_message(p0: Param = 0, p1: Param = 0) -> None:
    """display_message, string_id,[hex_colour_code]"""
    pass

def set_show_messages(p0: Param = 0) -> None:
    """set_show_messages, value"""
    pass

def add_troop_note_tableau_mesh(p0: Param = 0, p1: Param = 0) -> None:
    """add_troop_note_tableau_mesh, troop_id, tableau_material_id"""
    pass

def add_faction_note_tableau_mesh(p0: Param = 0, p1: Param = 0) -> None:
    """add_faction_note_tableau_mesh, faction_id, tableau_material_id"""
    pass

def add_party_note_tableau_mesh(p0: Param = 0, p1: Param = 0) -> None:
    """add_party_note_tableau_mesh, party_id, tableau_material_id"""
    pass

def add_quest_note_tableau_mesh(p0: Param = 0, p1: Param = 0) -> None:
    """add_quest_note_tableau_mesh, quest_id, tableau_material_id"""
    pass

def add_quest_note_from_dialog(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """add_quest_note_from_dialog, quest_id, note_slot_no, expires_with_time"""
    pass

def add_quest_note_from_sreg(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """add_quest_note_from_sreg, quest_id, note_slot_no, string_id, expires_with_time"""
    pass

def add_troop_note_from_dialog(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """add_troop_note_from_dialog, troop_id, note_slot_no, expires_with_time"""
    pass

def add_faction_note_from_dialog(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """add_faction_note_from_dialog, faction_id, note_slot_no, expires_with_time"""
    pass

def add_party_note_from_dialog(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """add_party_note_from_dialog, party_id, note_slot_no, expires_with_time"""
    pass

def add_troop_note_from_sreg(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """add_troop_note_from_sreg, troop_id, note_slot_no, string_id, expires_with_time"""
    pass

def add_faction_note_from_sreg(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """add_faction_note_from_sreg, faction_id, note_slot_no, string_id, expires_with_time"""
    pass

def add_party_note_from_sreg(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """add_party_note_from_sreg, party_id, note_slot_no, string_id, expires_with_time"""
    pass

def dialog_box(p0: Param = 0, p1: Param = 0) -> None:
    """dialog_box, text_string_id, [title_string_id]"""
    pass

def question_box(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """question_box, string_id, [yes_string_id], [no_string_id]"""
    pass

def tutorial_message(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """tutorial_message, string_id, [color], [auto_close_time]"""
    pass

def tutorial_message_set_position(p0: Param = 0, p1: Param = 0) -> None:
    """tutorial_message_set_position, position_x, position_y"""
    pass

def tutorial_message_set_size(p0: Param = 0, p1: Param = 0) -> None:
    """tutorial_message_set_size, size_x, size_y"""
    pass

def tutorial_message_set_center_justify(p0: Param = 0) -> None:
    """tutorial_message_set_center_justify, value"""
    pass

def tutorial_message_set_background(p0: Param = 0) -> None:
    """tutorial_message_set_background, value"""
    pass

def set_tooltip_text(p0: Param = 0) -> None:
    """set_tooltip_text, string_id"""
    pass

def reset_price_rates() -> None:
    """reset_price_rates"""
    pass

def set_price_rate_for_item(p0: Param = 0, p1: Param = 0) -> None:
    """set_price_rate_for_item, item_id, value_percentage"""
    pass

def set_price_rate_for_item_type(p0: Param = 0, p1: Param = 0) -> None:
    """set_price_rate_for_item_type, item_type_id, value_percentage"""
    pass

def party_join() -> None:
    """party_join"""
    pass

def party_join_as_prisoner() -> None:
    """party_join_as_prisoner"""
    pass

def troop_join(p0: Param = 0) -> None:
    """troop_join, troop_id"""
    pass

def troop_join_as_prisoner(p0: Param = 0) -> None:
    """troop_join_as_prisoner, troop_id"""
    pass

def remove_member_from_party(p0: Param = 0, p1: Param = 0) -> None:
    """remove_member_from_party, troop_id, [party_id]"""
    pass

def remove_regular_prisoners(p0: Param = 0) -> None:
    """remove_regular_prisoners, party_id"""
    pass

def remove_troops_from_companions(p0: Param = 0, p1: Param = 0) -> None:
    """remove_troops_from_companions, troop_id, value"""
    pass

def remove_troops_from_prisoners(p0: Param = 0, p1: Param = 0) -> None:
    """remove_troops_from_prisoners, troop_id, value"""
    pass

def heal_party(p0: Param = 0) -> None:
    """heal_party, party_id"""
    pass

def disable_party(p0: Param = 0) -> None:
    """disable_party, party_id"""
    pass

def enable_party(p0: Param = 0) -> None:
    """enable_party, party_id"""
    pass

def remove_party(p0: Param = 0) -> None:
    """remove_party, party_id"""
    pass

def add_companion_party(p0: Param = 0) -> None:
    """add_companion_party, troop_id_hero"""
    pass

def add_troop_to_site(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """add_troop_to_site, troop_id, scene_id, entry_no"""
    pass

def remove_troop_from_site(p0: Param = 0, p1: Param = 0) -> None:
    """remove_troop_from_site, troop_id, scene_id"""
    pass

def modify_visitors_at_site(p0: Param = 0) -> None:
    """modify_visitors_at_site, scene_id"""
    pass

def reset_visitors() -> None:
    """reset_visitors"""
    pass

def set_visitor(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """set_visitor, mission_template_spawn_record, troop_id, [dna]"""
    pass

def set_visitors(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """set_visitors, mission_template_spawn_record, troop_id, number_of_troops"""
    pass

def add_visitors_to_current_scene(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """add_visitors_to_current_scene, mission_template_spawn_record, troop_id, number_of_troops, team_no, group_no"""
    pass

def scene_set_day_time(p0: Param = 0) -> None:
    """scene_set_day_time, value"""
    pass

def set_relation(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """set_relation, faction_id_1, faction_id_2, value"""
    pass

def faction_set_name(p0: Param = 0, p1: Param = 0) -> None:
    """faction_set_name, faction_id, string"""
    pass

def faction_set_color(p0: Param = 0, p1: Param = 0) -> None:
    """faction_set_color, faction_id, color_code"""
    pass

def faction_get_color(p0: Param = 0, p1: Param = 0) -> None:
    """faction_get_color, destination, faction_id"""
    pass

def start_quest(p0: Param = 0, p1: Param = 0) -> None:
    """start_quest, quest_id, giver_troop_id"""
    pass

def complete_quest(p0: Param = 0) -> None:
    """complete_quest, quest_id"""
    pass

def succeed_quest(p0: Param = 0) -> None:
    """succeed_quest, quest_id"""
    pass

def fail_quest(p0: Param = 0) -> None:
    """fail_quest, quest_id"""
    pass

def cancel_quest(p0: Param = 0) -> None:
    """cancel_quest, quest_id"""
    pass

def set_quest_progression(p0: Param = 0, p1: Param = 0) -> None:
    """set_quest_progression, quest_id, value"""
    pass

def conclude_quest(p0: Param = 0) -> None:
    """conclude_quest, quest_id"""
    pass

def setup_quest_text(p0: Param = 0) -> None:
    """setup_quest_text, quest_id"""
    pass

def setup_quest_giver(p0: Param = 0, p1: Param = 0) -> None:
    """setup_quest_giver, quest_id, string_id"""
    pass

def start_encounter(p0: Param = 0) -> None:
    """start_encounter, party_id"""
    pass

def leave_encounter() -> None:
    """leave_encounter"""
    pass

def encounter_attack() -> None:
    """encounter_attack"""
    pass

def select_enemy(p0: Param = 0) -> None:
    """select_enemy, value"""
    pass

def set_passage_menu(p0: Param = 0) -> None:
    """set_passage_menu, value"""
    pass

def auto_set_meta_mission_at_end_commited() -> None:
    """auto_set_meta_mission_at_end_commited"""
    pass

def end_current_battle() -> None:
    """end_current_battle"""
    pass

def set_mercenary_source_party(p0: Param = 0) -> None:
    """set_mercenary_source_party, party_id"""
    pass

def set_merchandise_modifier_quality(p0: Param = 0) -> None:
    """set_merchandise_modifier_quality, value"""
    pass

def set_merchandise_max_value(p0: Param = 0) -> None:
    """set_merchandise_max_value, value"""
    pass

def reset_item_probabilities(p0: Param = 0) -> None:
    """reset_item_probabilities, value"""
    pass

def set_item_probability_in_merchandise(p0: Param = 0, p1: Param = 0) -> None:
    """set_item_probability_in_merchandise, item_id, value"""
    pass

def troop_set_name(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_name, troop_id, string_no"""
    pass

def troop_set_plural_name(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_plural_name, troop_id, string_no"""
    pass

def troop_set_face_key_from_current_profile(p0: Param = 0) -> None:
    """troop_set_face_key_from_current_profile, troop_id"""
    pass

def troop_set_type(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_type, troop_id, skin"""
    pass

def troop_get_type(p0: Param = 0, p1: Param = 0) -> None:
    """troop_get_type, destination, troop_id"""
    pass

def troop_is_hero(p0: Param = 0) -> None:
    """troop_is_hero, troop_id"""
    pass

def troop_is_wounded(p0: Param = 0) -> None:
    """troop_is_wounded, troop_id"""
    pass

def troop_set_auto_equip(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_auto_equip, troop_id, value"""
    pass

def troop_ensure_inventory_space(p0: Param = 0, p1: Param = 0) -> None:
    """troop_ensure_inventory_space, troop_id, value"""
    pass

def troop_sort_inventory(p0: Param = 0) -> None:
    """troop_sort_inventory, troop_id"""
    pass

def troop_add_merchandise(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_add_merchandise, troop_id, item_type_id, value"""
    pass

def troop_add_merchandise_with_faction(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """troop_add_merchandise_with_faction, troop_id, faction_id, item_type_id, value"""
    pass

def troop_get_xp(p0: Param = 0, p1: Param = 0) -> None:
    """troop_get_xp, destination, troop_id"""
    pass

def troop_get_class(p0: Param = 0, p1: Param = 0) -> None:
    """troop_get_class, destination, troop_id"""
    pass

def troop_set_class(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_class, troop_id, value"""
    pass

def troop_raise_attribute(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_raise_attribute, troop_id, attribute_id, value"""
    pass

def troop_raise_skill(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_raise_skill, troop_id, skill_id, value"""
    pass

def troop_raise_proficiency(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_raise_proficiency, troop_id, proficiency_no, value"""
    pass

def troop_raise_proficiency_linear(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_raise_proficiency_linear, troop_id, proficiency_no, value"""
    pass

def troop_add_proficiency_points(p0: Param = 0, p1: Param = 0) -> None:
    """troop_add_proficiency_points, troop_id, value"""
    pass

def troop_add_gold(p0: Param = 0, p1: Param = 0) -> None:
    """troop_add_gold, troop_id, value"""
    pass

def troop_remove_gold(p0: Param = 0, p1: Param = 0) -> None:
    """troop_remove_gold, troop_id, value"""
    pass

def troop_add_item(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_add_item, troop_id, item_id, [modifier]"""
    pass

def troop_remove_item(p0: Param = 0, p1: Param = 0) -> None:
    """troop_remove_item, troop_id, item_id"""
    pass

def troop_clear_inventory(p0: Param = 0) -> None:
    """troop_clear_inventory, troop_id"""
    pass

def troop_equip_items(p0: Param = 0) -> None:
    """troop_equip_items, troop_id"""
    pass

def troop_inventory_slot_set_item_amount(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_inventory_slot_set_item_amount, troop_id, inventory_slot_no, value"""
    pass

def troop_add_items(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_add_items, troop_id, item_id, number"""
    pass

def troop_remove_items(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_remove_items, troop_id, item_id, number"""
    pass

def troop_inventory_slot_get_item_amount(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_inventory_slot_get_item_amount, destination, troop_id, inventory_slot_no"""
    pass

def troop_inventory_slot_get_item_max_amount(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_inventory_slot_get_item_max_amount, destination, troop_id, inventory_slot_no"""
    pass

def troop_loot_troop(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_loot_troop, target_troop, source_troop_id, probability"""
    pass

def troop_get_inventory_capacity(p0: Param = 0, p1: Param = 0) -> None:
    """troop_get_inventory_capacity, destination, troop_id"""
    pass

def troop_get_inventory_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_get_inventory_slot, destination, troop_id, inventory_slot_no"""
    pass

def troop_get_inventory_slot_modifier(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_get_inventory_slot_modifier, destination, troop_id, inventory_slot_no"""
    pass

def troop_set_inventory_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_set_inventory_slot, troop_id, inventory_slot_no, item_id"""
    pass

def troop_set_inventory_slot_modifier(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_set_inventory_slot_modifier, troop_id, inventory_slot_no, imod_value"""
    pass

def troop_set_faction(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_faction, troop_id, faction_id"""
    pass

def troop_set_age(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_age, troop_id, age_slider_pos"""
    pass

def troop_set_health(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_health, troop_id, relative health (0-100"""
    pass

def troop_get_upgrade_troop(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_get_upgrade_troop, destination, troop_id, upgrade_path"""
    pass

def item_get_type(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_type, destination, item_id"""
    pass

def party_get_num_companions(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_num_companions, destination, party_id"""
    pass

def party_get_num_prisoners(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_num_prisoners, destination, party_id"""
    pass

def party_set_flags(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_set_flags, party_id, flag, clear_or_set"""
    pass

def party_set_marshall(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_marshall, party_id, value"""
    pass

def party_set_extra_text(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_extra_text, party_id, string"""
    pass

def party_set_aggressiveness(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_aggressiveness, party_id, number"""
    pass

def party_set_courage(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_courage, party_id, number"""
    pass

def party_get_current_terrain(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_current_terrain, destination, party_id"""
    pass

def party_get_template_id(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_template_id, destination, party_id"""
    pass

def party_add_members(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_add_members, party_id, troop_id, number"""
    pass

def party_add_prisoners(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_add_prisoners, party_id, troop_id, number"""
    pass

def party_add_leader(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_add_leader, party_id, troop_id, [number]"""
    pass

def party_force_add_members(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_force_add_members, party_id, troop_id, number"""
    pass

def party_force_add_prisoners(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_force_add_prisoners, party_id, troop_id, number"""
    pass

def party_remove_members(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_remove_members, party_id, troop_id, number"""
    pass

def party_remove_prisoners(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_remove_prisoners, party_id, troop_id, number"""
    pass

def party_clear(p0: Param = 0) -> None:
    """party_clear, party_id"""
    pass

def party_wound_members(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_wound_members, party_id, troop_id, number"""
    pass

def party_remove_members_wounded_first(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_remove_members_wounded_first, party_id, troop_id, number"""
    pass

def party_set_faction(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_faction, party_id, faction_id"""
    pass

def party_relocate_near_party(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_relocate_near_party, relocated_party_id, target_party_id, spawn_radius"""
    pass

def party_get_position(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_position, dest_position, party_id"""
    pass

def party_set_position(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_position, party_id, position"""
    pass

def map_get_random_position_around_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """map_get_random_position_around_position, dest_position_no, source_position_no, radius"""
    pass

def map_get_land_position_around_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """map_get_land_position_around_position, dest_position_no, source_position_no, radius"""
    pass

def map_get_water_position_around_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """map_get_water_position_around_position, dest_position_no, source_position_no, radius"""
    pass

def party_count_members_of_type(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_count_members_of_type, destination, party_id, troop_id"""
    pass

def party_count_companions_of_type(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_count_companions_of_type, destination, party_id, troop_id"""
    pass

def party_count_prisoners_of_type(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_count_prisoners_of_type, destination, party_id, troop_id"""
    pass

def party_get_free_companions_capacity(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_free_companions_capacity, destination, party_id"""
    pass

def party_get_free_prisoners_capacity(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_free_prisoners_capacity, destination, party_id"""
    pass

def party_get_ai_initiative(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_ai_initiative, destination, party_id"""
    pass

def party_set_ai_initiative(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_ai_initiative, party_id, value"""
    pass

def party_set_ai_behavior(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_ai_behavior, party_id, ai_bhvr"""
    pass

def party_set_ai_object(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_ai_object, party_id, object_party_id"""
    pass

def party_set_ai_target_position(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_ai_target_position, party_id, position"""
    pass

def party_set_ai_patrol_radius(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_ai_patrol_radius, party_id, radius_in_km"""
    pass

def party_ignore_player(p0: Param = 0, p1: Param = 0) -> None:
    """party_ignore_player, party_id, duration_in_hours"""
    pass

def party_set_bandit_attraction(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_bandit_attraction, party_id, attaraction"""
    pass

def party_get_helpfulness(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_helpfulness, destination, party_id"""
    pass

def party_set_helpfulness(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_helpfulness, party_id, number"""
    pass

def party_set_ignore_with_player_party(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_ignore_with_player_party, party_id, value"""
    pass

def party_get_ignore_with_player_party(p0: Param = 0) -> None:
    """party_get_ignore_with_player_party, party_id"""
    pass

def party_get_num_companion_stacks(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_num_companion_stacks, destination, party_id"""
    pass

def party_get_num_prisoner_stacks(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_num_prisoner_stacks, destination, party_id"""
    pass

def party_stack_get_troop_id(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_stack_get_troop_id, destination, party_id, stack_no"""
    pass

def party_stack_get_size(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_stack_get_size, destination, party_id, stack_no"""
    pass

def party_stack_get_num_wounded(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_stack_get_num_wounded, destination, party_id, stack_no"""
    pass

def party_stack_get_troop_dna(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_stack_get_troop_dna, destination, party_id, stack_no"""
    pass

def party_prisoner_stack_get_troop_id(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_prisoner_stack_get_troop_id, destination, party_id, stack_no"""
    pass

def party_prisoner_stack_get_size(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_prisoner_stack_get_size, destination, party_id, stack_no"""
    pass

def party_prisoner_stack_get_troop_dna(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_prisoner_stack_get_troop_dna, destination, party_id, stack_no"""
    pass

def party_attach_to_party(p0: Param = 0, p1: Param = 0) -> None:
    """party_attach_to_party, party_id, party_id_to_attach_to"""
    pass

def party_detach(p0: Param = 0) -> None:
    """party_detach, party_id"""
    pass

def party_collect_attachments_to_party(p0: Param = 0, p1: Param = 0) -> None:
    """party_collect_attachments_to_party, source_party_id, collected_party_id"""
    pass

def party_quick_attach_to_current_battle(p0: Param = 0, p1: Param = 0) -> None:
    """party_quick_attach_to_current_battle, party_id, side"""
    pass

def party_get_cur_town(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_cur_town, destination, party_id"""
    pass

def party_leave_cur_battle(p0: Param = 0) -> None:
    """party_leave_cur_battle, party_id"""
    pass

def party_set_next_battle_simulation_time(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_next_battle_simulation_time, party_id, next_simulation_time_in_hours"""
    pass

def party_set_name(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_name, party_id, string"""
    pass

def party_add_xp_to_stack(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_add_xp_to_stack, party_id, stack_no, xp_amount"""
    pass

def party_get_morale(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_morale, destination, party_id"""
    pass

def party_set_morale(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_morale, party_id, value"""
    pass

def party_upgrade_with_xp(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_upgrade_with_xp, party_id, xp_amount, upgrade_path"""
    pass

def party_add_xp(p0: Param = 0, p1: Param = 0) -> None:
    """party_add_xp, party_id, xp_amount"""
    pass

def party_add_template(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_add_template, party_id, party_template_id, [reverse_prisoner_status]"""
    pass

def party_set_icon(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_icon, party_id, map_icon_id"""
    pass

def party_set_banner_icon(p0: Param = 0, p1: Param = 0) -> None:
    """party_set_banner_icon, party_id, map_icon_id"""
    pass

def party_add_particle_system(p0: Param = 0, p1: Param = 0) -> None:
    """party_add_particle_system, party_id, particle_system_id"""
    pass

def party_clear_particle_systems(p0: Param = 0) -> None:
    """party_clear_particle_systems, party_id"""
    pass

def party_get_battle_opponent(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_battle_opponent, destination, party_id"""
    pass

def party_get_icon(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_icon, destination, party_id"""
    pass

def party_set_extra_icon(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0) -> None:
    """party_set_extra_icon, party_id, map_icon_id, vertical_offset_fixed_point, up_down_frequency_fixed_point, rotate_frequency_fixed_point, fade_in_out_frequency_fixed_point"""
    pass

def party_get_skill_level(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_get_skill_level, destination, party_id, skill_no"""
    pass

def agent_get_speed(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_speed, position, agent_id"""
    pass

def get_battle_advantage(p0: Param = 0) -> None:
    """get_battle_advantage, destination"""
    pass

def set_battle_advantage(p0: Param = 0) -> None:
    """set_battle_advantage, value"""
    pass

def agent_refill_wielded_shield_hit_points(p0: Param = 0) -> None:
    """agent_refill_wielded_shield_hit_points, agent_id"""
    pass

def agent_is_in_special_mode(p0: Param = 0) -> None:
    """agent_is_in_special_mode, agent_id"""
    pass

def party_get_attached_to(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_attached_to, destination, party_id"""
    pass

def party_get_num_attached_parties(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_num_attached_parties, destination, party_id"""
    pass

def party_get_attached_party_with_rank(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_get_attached_party_with_rank, destination, party_id, attached_party_index"""
    pass

def inflict_casualties_to_party_group(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """inflict_casualties_to_party_group, parent_party_id, damage_amount, party_id_to_add_causalties_to"""
    pass

def distribute_party_among_party_group(p0: Param = 0, p1: Param = 0) -> None:
    """distribute_party_among_party_group, party_to_be_distributed, group_root_party"""
    pass

def agent_is_routed(p0: Param = 0) -> None:
    """agent_is_routed, agent_id"""
    pass

def get_player_agent_no(p0: Param = 0) -> None:
    """get_player_agent_no, destination"""
    pass

def get_player_agent_kill_count(p0: Param = 0, p1: Param = 0) -> None:
    """get_player_agent_kill_count, destination, [get_wounded]"""
    pass

def agent_is_alive(p0: Param = 0) -> None:
    """agent_is_alive, agent_id"""
    pass

def agent_is_wounded(p0: Param = 0) -> None:
    """agent_is_wounded, agent_id"""
    pass

def agent_is_human(p0: Param = 0) -> None:
    """agent_is_human, agent_id"""
    pass

def get_player_agent_own_troop_kill_count(p0: Param = 0, p1: Param = 0) -> None:
    """get_player_agent_own_troop_kill_count, destination, [get_wounded]"""
    pass

def agent_is_ally(p0: Param = 0) -> None:
    """agent_is_ally, agent_id"""
    pass

def agent_is_non_player(p0: Param = 0) -> None:
    """agent_is_non_player, agent_id"""
    pass

def agent_is_defender(p0: Param = 0) -> None:
    """agent_is_defender, agent_id"""
    pass

def agent_get_look_position(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_look_position, position, agent_id"""
    pass

def agent_get_position(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_position, position, agent_id"""
    pass

def agent_set_position(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_position, agent_id, position"""
    pass

def agent_is_active(p0: Param = 0) -> None:
    """agent_is_active, agent_id"""
    pass

def agent_set_look_target_agent(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_look_target_agent, watcher_agent_id, observed_agent_id"""
    pass

def agent_get_horse(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_horse, destination, agent_id"""
    pass

def agent_get_rider(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_rider, destination, horse_agent_id"""
    pass

def agent_get_party_id(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_party_id, destination, agent_id"""
    pass

def agent_get_entry_no(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_entry_no, destination, agent_id"""
    pass

def agent_get_troop_id(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_troop_id, destination, agent_id"""
    pass

def agent_get_item_id(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_item_id, destination, horse_agent_id"""
    pass

def store_agent_hit_points(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_agent_hit_points, destination, agent_id, [absolute]"""
    pass

def agent_set_hit_points(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_hit_points, agent_id, value,[absolute]"""
    pass

def agent_deliver_damage_to_agent(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """agent_deliver_damage_to_agent, agent_id_deliverer, agent_id, [damage_amount], [weapon_item_id]"""
    pass

def agent_get_kill_count(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_kill_count, destination, agent_id, [get_wounded]"""
    pass

def agent_get_player_id(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_player_id, destination, agent_id"""
    pass

def agent_set_invulnerable_shield(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_invulnerable_shield, agent_id, value"""
    pass

def agent_get_wielded_item(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_wielded_item, destination, agent_id, hand_no"""
    pass

def agent_get_ammo(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_ammo, destination, agent_id, value"""
    pass

def agent_refill_ammo(p0: Param = 0) -> None:
    """agent_refill_ammo, agent_id"""
    pass

def agent_has_item_equipped(p0: Param = 0, p1: Param = 0) -> None:
    """agent_has_item_equipped, agent_id, item_id"""
    pass

def agent_set_scripted_destination(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """agent_set_scripted_destination, agent_id, position, [auto_set_z_to_ground_level], [no_rethink]"""
    pass

def agent_get_scripted_destination(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_scripted_destination, position, agent_id"""
    pass

def agent_force_rethink(p0: Param = 0) -> None:
    """agent_force_rethink, agent_id"""
    pass

def agent_set_no_death_knock_down_only(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_no_death_knock_down_only, agent_id, value"""
    pass

def agent_set_horse_speed_factor(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_horse_speed_factor, agent_id, speed_multiplier-in-1/100"""
    pass

def agent_clear_scripted_mode(p0: Param = 0) -> None:
    """agent_clear_scripted_mode, agent_id"""
    pass

def agent_set_speed_limit(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_speed_limit, agent_id, speed_limit(kilometers/hour"""
    pass

def agent_ai_set_always_attack_in_melee(p0: Param = 0, p1: Param = 0) -> None:
    """agent_ai_set_always_attack_in_melee, agent_id, value"""
    pass

def agent_get_simple_behavior(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_simple_behavior, destination, agent_id"""
    pass

def agent_get_combat_state(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_combat_state, destination, agent_id"""
    pass

def agent_set_animation(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_animation, agent_id, anim_id, [channel_no]"""
    pass

def agent_set_stand_animation(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_stand_animation, agent_id, anim_id"""
    pass

def agent_set_walk_forward_animation(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_walk_forward_animation, agent_id, anim_id"""
    pass

def agent_set_animation_progress(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_animation_progress, agent_no, value_fixed_point, [channel_no]"""
    pass

def agent_set_look_target_position(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_look_target_position, agent_id, position"""
    pass

def agent_set_attack_action(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_attack_action, agent_id, direction_value, action_value"""
    pass

def agent_set_defend_action(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_defend_action, agent_id, value, duration-in-1/1000-seconds"""
    pass

def agent_set_wielded_item(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_wielded_item, agent_id, item_id"""
    pass

def agent_set_scripted_destination_no_attack(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_scripted_destination_no_attack, agent_id, position, auto_set_z_to_ground_level"""
    pass

def agent_fade_out(p0: Param = 0) -> None:
    """agent_fade_out, agent_id"""
    pass

def agent_play_sound(p0: Param = 0, p1: Param = 0) -> None:
    """agent_play_sound, agent_id, sound_id"""
    pass

def agent_start_running_away(p0: Param = 0, p1: Param = 0) -> None:
    """agent_start_running_away, agent_id, [position_no]"""
    pass

def agent_stop_running_away(p0: Param = 0) -> None:
    """agent_stop_run_away, agent_id"""
    pass

def agent_ai_set_aggressiveness(p0: Param = 0, p1: Param = 0) -> None:
    """agent_ai_set_aggressiveness, agent_id, value"""
    pass

def agent_set_kick_allowed(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_kick_allowed, agent_id, value"""
    pass

def remove_agent(p0: Param = 0) -> None:
    """remove_agent, agent_id"""
    pass

def agent_get_attached_scene_prop(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_attached_scene_prop, destination, agent_id, [no]"""
    pass

def agent_set_attached_scene_prop(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """agent_set_attached_scene_prop, agent_id, scene_prop_id, [no], [bone_no], [use_bone_rotation]"""
    pass

def agent_set_attached_scene_prop_x(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_attached_scene_prop_x, agent_id, value, [no]"""
    pass

def agent_set_attached_scene_prop_z(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_attached_scene_prop_z, agent_id, value, [no]"""
    pass

def agent_get_time_elapsed_since_removed(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_time_elapsed_since_removed, destination, agent_id"""
    pass

def agent_get_number_of_enemies_following(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_number_of_enemies_following, destination, agent_id"""
    pass

def agent_set_no_dynamics(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_no_dynamics, agent_id, value"""
    pass

def agent_get_attack_action(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_attack_action, destination, agent_id"""
    pass

def agent_get_defend_action(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_defend_action, destination, agent_id"""
    pass

def agent_get_group(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_group, destination, agent_id"""
    pass

def agent_set_group(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_group, agent_id, player_leader_id"""
    pass

def agent_get_action_dir(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_action_dir, destination, agent_id"""
    pass

def agent_get_animation(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_animation, destination, agent_id, body_part"""
    pass

def agent_is_in_parried_animation(p0: Param = 0) -> None:
    """agent_is_in_parried_animation, agent_id"""
    pass

def agent_get_team(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_team, destination, agent_id"""
    pass

def agent_set_team(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_team, agent_id, value"""
    pass

def agent_get_class(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_class , destination, agent_id"""
    pass

def agent_get_division(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_division , destination, agent_id"""
    pass

def agent_unequip_item(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_unequip_item, agent_id, item_id, [weapon_slot_no]"""
    pass

def class_is_listening_order(p0: Param = 0, p1: Param = 0) -> None:
    """class_is_listening_order, team_no, sub_class"""
    pass

def agent_set_ammo(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_ammo, agent_id, item_id, value"""
    pass

def agent_add_offer_with_timeout(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_add_offer_with_timeout, agent_id, offerer_agent_id, duration-in-1/1000-seconds"""
    pass

def agent_check_offer_from_agent(p0: Param = 0, p1: Param = 0) -> None:
    """agent_check_offer_from_agent, agent_id, offerer_agent_id"""
    pass

def agent_equip_item(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """agent_equip_item, agent_id, item_id, [weapon_slot_no], [modifier]"""
    pass

def entry_point_get_position(p0: Param = 0, p1: Param = 0) -> None:
    """entry_point_get_position, position, entry_no"""
    pass

def entry_point_set_position(p0: Param = 0, p1: Param = 0) -> None:
    """entry_point_set_position, entry_no, position"""
    pass

def entry_point_is_auto_generated(p0: Param = 0) -> None:
    """entry_point_is_auto_generated, entry_no"""
    pass

def agent_set_division(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_division, agent_id, value"""
    pass

def team_get_hold_fire_order(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_get_hold_fire_order, destination, team_no, division"""
    pass

def team_get_movement_order(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_get_movement_order, destination, team_no, division"""
    pass

def team_get_riding_order(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_get_riding_order, destination, team_no, division"""
    pass

def team_get_weapon_usage_order(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_get_weapon_usage_order, destination, team_no, division"""
    pass

def teams_are_enemies(p0: Param = 0, p1: Param = 0) -> None:
    """teams_are_enemies, team_no, team_no_2"""
    pass

def close_order_menu() -> None:
    """close_order_menu"""
    pass

def team_give_order(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_give_order, team_no, division, order_id"""
    pass

def team_set_order_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_set_order_position, team_no, division, position"""
    pass

def team_get_leader(p0: Param = 0, p1: Param = 0) -> None:
    """team_get_leader, destination, team_no"""
    pass

def team_set_leader(p0: Param = 0, p1: Param = 0) -> None:
    """team_set_leader, team_no, new_leader_agent_id"""
    pass

def team_get_order_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_get_order_position, position, team_no, division"""
    pass

def team_set_order_listener(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_set_order_listener, team_no, division, [add_to_listeners]"""
    pass

def team_set_relation(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_set_relation, team_no, team_no_2, value"""
    pass

def set_rain(p0: Param = 0, p1: Param = 0) -> None:
    """set_rain, rain-type, strength"""
    pass

def set_fog_distance(p0: Param = 0, p1: Param = 0) -> None:
    """set_fog_distance, distance_in_meters, [fog_color]"""
    pass

def get_scene_boundaries(p0: Param = 0, p1: Param = 0) -> None:
    """get_scene_boundaries, position_min, position_max"""
    pass

def scene_prop_enable_after_time(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_enable_after_time, scene_prop_id, time_period"""
    pass

def scene_prop_has_agent_on_it(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_has_agent_on_it, scene_prop_instance_id, agent_id"""
    pass

def agent_clear_relations_with_agents(p0: Param = 0) -> None:
    """agent_clear_relations_with_agents, agent_id"""
    pass

def agent_add_relation_with_agent(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_add_relation_with_agent, agent_id, agent_id, value"""
    pass

def agent_get_item_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_item_slot, destination, agent_id, value"""
    pass

def ai_mesh_face_group_show_hide(p0: Param = 0, p1: Param = 0) -> None:
    """ai_mesh_face_group_show_hide, group_no, value"""
    pass

def agent_is_alarmed(p0: Param = 0) -> None:
    """agent_is_alarmed, agent_id"""
    pass

def agent_set_is_alarmed(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_is_alarmed, agent_id, value"""
    pass

def agent_stop_sound(p0: Param = 0) -> None:
    """agent_stop_sound, agent_id"""
    pass

def agent_set_attached_scene_prop_y(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_attached_scene_prop_y, agent_id, value, [no]"""
    pass

def scene_prop_get_num_instances(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_get_num_instances, destination, scene_prop_id"""
    pass

def scene_prop_get_instance(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_prop_get_instance, destination, scene_prop_id, instance_no"""
    pass

def scene_prop_get_visibility(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_get_visibility, destination, scene_prop_id"""
    pass

def scene_prop_set_visibility(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_set_visibility, scene_prop_id, value"""
    pass

def scene_prop_set_hit_points(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_set_hit_points, scene_prop_id, value"""
    pass

def scene_prop_get_hit_points(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_get_hit_points, destination, scene_prop_id"""
    pass

def scene_prop_get_max_hit_points(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_get_max_hit_points, destination, scene_prop_id"""
    pass

def scene_prop_get_team(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_get_team, value, scene_prop_id"""
    pass

def scene_prop_set_team(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_set_team, scene_prop_id, value"""
    pass

def scene_prop_set_prune_time(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_set_prune_time, scene_prop_id, value"""
    pass

def scene_prop_set_cur_hit_points(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_set_cur_hit_points, scene_prop_id, value"""
    pass

def scene_prop_fade_out(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_prop_fade_out, prop_instance_id, fade_out_time, [meta_mesh]"""
    pass

def scene_prop_fade_in(p0: Param = 0, p1: Param = 0) -> None:
    """scene_prop_fade_in, scene_prop_id, fade_in_time"""
    pass

def agent_get_ammo_for_slot(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_ammo_for_slot, destination, agent_id, slot_no"""
    pass

def agent_is_in_line_of_sight(p0: Param = 0, p1: Param = 0) -> None:
    """agent_is_in_line_of_sight, agent_id, position_no"""
    pass

def agent_deliver_damage_to_agent_advanced(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """agent_deliver_damage_to_agent_advanced, destination, attacker_agent_id, agent_id, value, [weapon_item_id]"""
    pass

def team_get_gap_distance(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_get_gap_distance, destination, team_no, sub_class"""
    pass

def add_missile(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0) -> None:
    """add_missile, agent_id, starting_position, starting_speed_fixed_point, weapon_item_id, weapon_item_modifier, missile_item_id, missile_item_modifier"""
    pass

def scene_item_get_num_instances(p0: Param = 0, p1: Param = 0) -> None:
    """scene_item_get_num_instances, destination, item_id"""
    pass

def scene_item_get_instance(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_item_get_instance, destination, item_id, instance_no"""
    pass

def scene_spawned_item_get_num_instances(p0: Param = 0, p1: Param = 0) -> None:
    """scene_spawned_item_get_num_instances, destination, item_id"""
    pass

def scene_spawned_item_get_instance(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_spawned_item_get_instance, destination, item_id, instance_no"""
    pass

def scene_allows_mounted_units() -> None:
    """scene_allows_mounted_units"""
    pass

def class_set_name(p0: Param = 0, p1: Param = 0) -> None:
    """class_set_name, sub_class, string_id"""
    pass

def prop_instance_is_valid(p0: Param = 0) -> None:
    """prop_instance_is_valid, scene_prop_instance_id"""
    pass

def prop_instance_get_variation_id(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_get_variation_id, destination, scene_prop_id"""
    pass

def prop_instance_get_variation_id_2(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_get_variation_id_2, destination, scene_prop_id"""
    pass

def prop_instance_get_position(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_get_position, position, scene_prop_id"""
    pass

def prop_instance_get_starting_position(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_get_starting_position, position, scene_prop_id"""
    pass

def prop_instance_get_scale(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_get_scale, position, scene_prop_id"""
    pass

def prop_instance_get_scene_prop_kind(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_get_scene_prop_kind, destination, scene_prop_id"""
    pass

def prop_instance_set_scale(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """prop_instance_set_scale, scene_prop_id, value_x_fixed_point, value_y_fixed_point, value_z_fixed_point"""
    pass

def prop_instance_set_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """prop_instance_set_position, scene_prop_id, position, [dont_send_to_clients]"""
    pass

def prop_instance_animate_to_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """prop_instance_animate_to_position, scene_prop_id, position, duration-in-1/100-seconds"""
    pass

def prop_instance_stop_animating(p0: Param = 0) -> None:
    """prop_instance_stop_animating, scene_prop_id"""
    pass

def prop_instance_is_animating(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_is_animating, destination, scene_prop_id"""
    pass

def prop_instance_get_animation_target_position(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_get_animation_target_position, pos, scene_prop_id"""
    pass

def prop_instance_enable_physics(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_enable_physics, scene_prop_id, value"""
    pass

def prop_instance_rotate_to_position(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """prop_instance_rotate_to_position, scene_prop_id, position, duration-in-1/100-seconds, total_rotate_angle_fixed_point"""
    pass

def prop_instance_initialize_rotation_angles(p0: Param = 0) -> None:
    """prop_instance_initialize_rotation_angles, scene_prop_id"""
    pass

def prop_instance_refill_hit_points(p0: Param = 0) -> None:
    """prop_instance_refill_hit_points, scene_prop_id"""
    pass

def prop_instance_dynamics_set_properties(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_dynamics_set_properties, scene_prop_id, position"""
    pass

def prop_instance_dynamics_set_velocity(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_dynamics_set_velocity, scene_prop_id, position"""
    pass

def prop_instance_dynamics_set_omega(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_dynamics_set_omega, scene_prop_id, position"""
    pass

def prop_instance_dynamics_apply_impulse(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_dynamics_apply_impulse, scene_prop_id, position"""
    pass

def prop_instance_receive_damage(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """prop_instance_receive_damage, prop_instance_no, agent_no, damage, [advanced]"""
    pass

def prop_instance_intersects_with_prop_instance(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_intersects_with_prop_instance, checked_scene_prop_id, scene_prop_id"""
    pass

def prop_instance_play_sound(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """prop_instance_play_sound, scene_prop_id, sound_id, [flags]"""
    pass

def prop_instance_stop_sound(p0: Param = 0) -> None:
    """prop_instance_stop_sound, scene_prop_id"""
    pass

def prop_instance_clear_attached_missiles(p0: Param = 0) -> None:
    """prop_instance_clear_attached_missiles, scene_prop_id"""
    pass

def prop_instance_add_particle_system(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """prop_instance_add_particle_system, scene_prop_id, par_sys_id, position_no"""
    pass

def prop_instance_stop_all_particle_systems(p0: Param = 0) -> None:
    """prop_instance_stop_all_particle_systems, scene_prop_id"""
    pass

def replace_prop_instance(p0: Param = 0, p1: Param = 0) -> None:
    """replace_prop_instance, scene_prop_id, new_scene_prop_id"""
    pass

def replace_scene_props(p0: Param = 0, p1: Param = 0) -> None:
    """replace_scene_props, old_scene_prop_id, new_scene_prop_id"""
    pass

def replace_scene_items_with_scene_props(p0: Param = 0, p1: Param = 0) -> None:
    """replace_scene_items_with_scene_props, old_item_id, new_scene_prop_id"""
    pass

def cast_ray(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """cast_ray, destination, hit_position_register, ray_position_register, [ray_length_fixed_point]"""
    pass

def set_mission_result(p0: Param = 0) -> None:
    """set_mission_result, value"""
    pass

def finish_mission(p0: Param = 0) -> None:
    """finish_mission, delay_in_seconds"""
    pass

def set_jump_mission(p0: Param = 0) -> None:
    """set_jump_mission, mission_template_id"""
    pass

def set_jump_entry(p0: Param = 0) -> None:
    """set_jump_entry, entry_no"""
    pass

def start_mission_conversation(p0: Param = 0) -> None:
    """start_mission_conversation, troop_id"""
    pass

def add_reinforcements_to_entry(p0: Param = 0, p1: Param = 0) -> None:
    """add_reinforcements_to_entry, mission_template_spawn_record, wave_size"""
    pass

def mission_enable_talk() -> None:
    """mission_enable_talk"""
    pass

def mission_disable_talk() -> None:
    """mission_disable_talk"""
    pass

def mission_tpl_entry_set_override_flags(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """mission_tpl_entry_set_override_flags, mission_template_id, entry_no, value"""
    pass

def mission_tpl_entry_clear_override_items(p0: Param = 0, p1: Param = 0) -> None:
    """mission_tpl_entry_clear_override_items, mission_template_id, entry_no"""
    pass

def mission_tpl_entry_add_override_item(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """mission_tpl_entry_add_override_item, mission_template_id, entry_no, item_kind_id"""
    pass

def mission_tpl_are_all_agents_spawned() -> None:
    """mission_tpl_are_all_agents_spawned"""
    pass

def set_current_color(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """set_current_color, red_value, green_value, blue_value"""
    pass

def set_position_delta(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """set_position_delta, value, value, value"""
    pass

def add_point_light(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """add_point_light, [flicker_magnitude], [flicker_interval], [range]"""
    pass

def add_point_light_to_entity(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """add_point_light_to_entity, [flicker_magnitude], [flicker_interval], [range]"""
    pass

def cur_item_add_mesh(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """cur_item_add_mesh, mesh_name_string, [lod_begin], [lod_end], [vertex-color]"""
    pass

def particle_system_add_new(p0: Param = 0, p1: Param = 0) -> None:
    """particle_system_add_new, par_sys_id,[position]"""
    pass

def particle_system_emit(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """particle_system_emit, par_sys_id, value_num_particles, value_period"""
    pass

def particle_system_burst(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """particle_system_burst, par_sys_id, position, [percentage_burst_strength]"""
    pass

def set_spawn_position(p0: Param = 0) -> None:
    """set_spawn_position, position"""
    pass

def spawn_item(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """spawn_item, item_kind_id, item_modifier, [seconds_before_pruning]"""
    pass

def spawn_agent(p0: Param = 0) -> None:
    """spawn_agent, troop_id"""
    pass

def spawn_horse(p0: Param = 0, p1: Param = 0) -> None:
    """spawn_horse, item_kind_id, item_modifier"""
    pass

def spawn_scene_prop(p0: Param = 0) -> None:
    """spawn_scene_prop, scene_prop_id"""
    pass

def particle_system_burst_no_sync(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """particle_system_burst_without_sync,par_sys_id,position_no,[percentage_burst_strength]"""
    pass

def spawn_item_without_refill(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """spawn_item_without_refill, item_kind_id, item_modifier, [seconds_before_pruning]"""
    pass

def agent_get_item_cur_ammo(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_item_cur_ammo, destination, agent_id, slot_no"""
    pass

def cur_item_set_material(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """cur_item_set_material, string_no, sub_mesh_no, [lod_begin], [lod_end]"""
    pass

def cur_tableau_add_tableau_mesh(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """cur_tableau_add_tableau_mesh, tableau_material_id, value, position_register_no"""
    pass

def cur_item_set_tableau_material(p0: Param = 0, p1: Param = 0) -> None:
    """cur_item_set_tableu_material, tableau_material_id, instance_code"""
    pass

def cur_scene_prop_set_tableau_material(p0: Param = 0, p1: Param = 0) -> None:
    """cur_scene_prop_set_tableau_material, tableau_material_id, instance_code"""
    pass

def cur_map_icon_set_tableau_material(p0: Param = 0, p1: Param = 0) -> None:
    """cur_map_icon_set_tableau_material, tableau_material_id, instance_code"""
    pass

def cur_tableau_render_as_alpha_mask() -> None:
    """cur_tableau_render_as_alpha_mask"""
    pass

def cur_tableau_set_background_color(p0: Param = 0) -> None:
    """cur_tableau_set_background_color, value"""
    pass

def cur_agent_set_banner_tableau_material(p0: Param = 0) -> None:
    """cur_agent_set_banner_tableau_material, tableau_material_id"""
    pass

def cur_tableau_set_ambient_light(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """cur_tableau_set_ambient_light, red_fixed_point, green_fixed_point, blue_fixed_point"""
    pass

def cur_tableau_set_camera_position(p0: Param = 0) -> None:
    """cur_tableau_set_camera_position, position"""
    pass

def cur_tableau_set_camera_parameters(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """cur_tableau_set_camera_parameters, is_perspective, camera_width_times_1000, camera_height_times_1000, camera_near_times_1000, camera_far_times_1000"""
    pass

def cur_tableau_add_point_light(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """cur_tableau_add_point_light, position, red_fixed_point, green_fixed_point, blue_fixed_point"""
    pass

def cur_tableau_add_sun_light(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """cur_tableau_add_sun_light, position, red_fixed_point, green_fixed_point, blue_fixed_point"""
    pass

def cur_tableau_add_mesh(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """cur_tableau_add_mesh, mesh_id, position, value_fixed_point, value_fixed_point"""
    pass

def cur_tableau_add_mesh_with_vertex_color(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """cur_tableau_add_mesh_with_vertex_color, mesh_id, position, value_fixed_point, value_fixed_point, value"""
    pass

def cur_tableau_add_map_icon(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """cur_tableau_add_map_icon, map_icon_id, position, value_fixed_point"""
    pass

def cur_tableau_add_troop(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """cur_tableau_add_troop, troop_id, position, animation_id, instance_no"""
    pass

def cur_tableau_add_horse(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """cur_tableau_add_horse, item_id, position, animation_id"""
    pass

def cur_tableau_set_override_flags(p0: Param = 0) -> None:
    """cur_tableau_set_override_flags, value"""
    pass

def cur_tableau_clear_override_items() -> None:
    """cur_tableau_clear_override_items"""
    pass

def cur_tableau_add_override_item(p0: Param = 0) -> None:
    """cur_tableau_add_override_item, item_kind_id"""
    pass

def cur_tableau_add_mesh_with_scale_and_vertex_color(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """cur_tableau_add_mesh_with_scale_and_vertex_color, mesh_id, position, scale_position, value_fixed_point, value"""
    pass

def mission_cam_set_mode(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """mission_cam_set_mode, mission_cam_mode, duration-in-1/1000-seconds, value"""
    pass

def mission_get_time_speed(p0: Param = 0) -> None:
    """mission_get_time_speed, destination_fixed_point"""
    pass

def mission_set_time_speed(p0: Param = 0) -> None:
    """mission_set_time_speed, value_fixed_point"""
    pass

def mission_time_speed_move_to_value(p0: Param = 0, p1: Param = 0) -> None:
    """mission_time_speed_move_to_value, value_fixed_point, duration-in-1/1000-seconds"""
    pass

def mission_set_duel_mode(p0: Param = 0) -> None:
    """mission_set_duel_mode, value"""
    pass

def mission_cam_set_screen_color(p0: Param = 0) -> None:
    """mission_cam_set_screen_color, value"""
    pass

def mission_cam_animate_to_screen_color(p0: Param = 0, p1: Param = 0) -> None:
    """mission_cam_animate_to_screen_color, value, duration-in-1/1000-seconds"""
    pass

def mission_cam_get_position(p0: Param = 0) -> None:
    """mission_cam_get_position, position_register_no"""
    pass

def mission_cam_set_position(p0: Param = 0) -> None:
    """mission_cam_set_position, position_register_no"""
    pass

def mission_cam_animate_to_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """mission_cam_animate_to_position, position_register_no, duration-in-1/1000-seconds, value"""
    pass

def mission_cam_get_aperture(p0: Param = 0) -> None:
    """mission_cam_get_aperture, destination"""
    pass

def mission_cam_set_aperture(p0: Param = 0) -> None:
    """mission_cam_set_aperture, value"""
    pass

def mission_cam_animate_to_aperture(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """mission_cam_animate_to_aperture, value, duration-in-1/1000-seconds, value"""
    pass

def mission_cam_animate_to_position_and_aperture(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """mission_cam_animate_to_position_and_aperture, position_register_no, value, duration-in-1/1000-seconds, value"""
    pass

def mission_cam_set_target_agent(p0: Param = 0, p1: Param = 0) -> None:
    """mission_cam_set_target_agent, agent_id, value"""
    pass

def mission_cam_clear_target_agent() -> None:
    """mission_cam_clear_target_agent"""
    pass

def mission_cam_set_animation(p0: Param = 0) -> None:
    """mission_cam_set_animation, anim_id"""
    pass

def talk_info_show(p0: Param = 0) -> None:
    """talk_info_show, hide_or_show"""
    pass

def talk_info_set_relation_bar(p0: Param = 0) -> None:
    """talk_info_set_relation_bar, value"""
    pass

def talk_info_set_line(p0: Param = 0, p1: Param = 0) -> None:
    """talk_info_set_line, line_no, string_no"""
    pass

def set_background_mesh(p0: Param = 0) -> None:
    """set_background_mesh, mesh_id"""
    pass

def set_game_menu_tableau_mesh(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """set_game_menu_tableau_mesh, tableau_material_id, value, position_register_no"""
    pass

def change_screen_return() -> None:
    """change_screen_return"""
    pass

def change_screen_loot(p0: Param = 0) -> None:
    """change_screen_loot, troop_id"""
    pass

def change_screen_trade(p0: Param = 0) -> None:
    """change_screen_trade, [troop_id]"""
    pass

def change_screen_exchange_members(p0: Param = 0, p1: Param = 0) -> None:
    """change_screen_exchange_members, [exchange_leader], [party_id]"""
    pass

def change_screen_trade_prisoners() -> None:
    """change_screen_trade_prisoners"""
    pass

def change_screen_buy_mercenaries() -> None:
    """change_screen_buy_mercenaries"""
    pass

def change_screen_view_character() -> None:
    """change_screen_view_character"""
    pass

def change_screen_training() -> None:
    """change_screen_training"""
    pass

def change_screen_mission() -> None:
    """change_screen_mission"""
    pass

def change_screen_map_conversation(p0: Param = 0) -> None:
    """change_screen_map_conversation, troop_id"""
    pass

def change_screen_exchange_with_party(p0: Param = 0) -> None:
    """change_screen_exchange_with_party, party_id"""
    pass

def change_screen_equip_other(p0: Param = 0) -> None:
    """change_screen_equip_other, [troop_id]"""
    pass

def change_screen_map() -> None:
    """change_screen_map"""
    pass

def change_screen_notes(p0: Param = 0, p1: Param = 0) -> None:
    """change_screen_notes, note_type, object_id"""
    pass

def change_screen_quit() -> None:
    """change_screen_quit"""
    pass

def change_screen_give_members(p0: Param = 0) -> None:
    """change_screen_give_members, [party_id]"""
    pass

def change_screen_controls() -> None:
    """change_screen_controls"""
    pass

def change_screen_options() -> None:
    """change_screen_options"""
    pass

def jump_to_menu(p0: Param = 0) -> None:
    """jump_to_menu, menu_id"""
    pass

def disable_menu_option() -> None:
    """disable_menu_option"""
    pass

def agent_get_damage_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_damage_modifier, destination, agent_id"""
    pass

def agent_get_accuracy_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_accuracy_modifier, destination, agent_id"""
    pass

def agent_get_speed_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_speed_modifier, destination, agent_id"""
    pass

def agent_get_reload_speed_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_reload_speed_modifier, destination, agent_id"""
    pass

def agent_get_use_speed_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_use_speed_modifier, destination, agent_id"""
    pass

def store_trigger_param(p0: Param = 0, p1: Param = 0) -> None:
    """store_trigger_param, destination, trigger_param_no"""
    pass

def store_trigger_param_1(p0: Param = 0) -> None:
    """store_trigger_param_1, destination"""
    pass

def store_trigger_param_2(p0: Param = 0) -> None:
    """store_trigger_param_2, destination"""
    pass

def store_trigger_param_3(p0: Param = 0) -> None:
    """store_trigger_param_3, destination"""
    pass

def set_trigger_result(p0: Param = 0) -> None:
    """set_trigger_result, value"""
    pass

def agent_get_bone_position(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """agent_get_bone_position, position_no, agent_no, bone_no, [local_or_global]"""
    pass

def agent_ai_set_interact_with_player(p0: Param = 0, p1: Param = 0) -> None:
    """agent_ai_set_interact_with_player, agent_no, value"""
    pass

def agent_ai_get_look_target(p0: Param = 0, p1: Param = 0) -> None:
    """agent_ai_get_look_target, destination, agent_id"""
    pass

def agent_ai_get_move_target(p0: Param = 0, p1: Param = 0) -> None:
    """agent_ai_get_move_target, destination, agent_id"""
    pass

def agent_ai_get_behavior_target(p0: Param = 0, p1: Param = 0) -> None:
    """agent_ai_get_behavior_target, destination, agent_id"""
    pass

def agent_ai_set_can_crouch(p0: Param = 0, p1: Param = 0) -> None:
    """agent_ai_set_can_crouch, agent_id, value"""
    pass

def agent_set_max_hit_points(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_max_hit_points, agent_id, value, [absolute]"""
    pass

def agent_set_damage_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_damage_modifier, agent_id, value"""
    pass

def agent_set_accuracy_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_accuracy_modifier, agent_id, value"""
    pass

def agent_set_speed_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_speed_modifier, agent_id, value"""
    pass

def agent_set_reload_speed_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_reload_speed_modifier, agent_id, value"""
    pass

def agent_set_use_speed_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_use_speed_modifier, agent_id, value"""
    pass

def agent_set_visibility(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_visibility, agent_id, value"""
    pass

def agent_get_crouch_mode(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_crouch_mode, destination, agent_id"""
    pass

def agent_set_crouch_mode(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_crouch_mode, agent_id, value"""
    pass

def agent_set_ranged_damage_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_ranged_damage_modifier, agent_id, value"""
    pass

def val_lshift(p0: Param = 0, p1: Param = 0) -> None:
    """val_lshift, destination, value"""
    pass

def val_rshift(p0: Param = 0, p1: Param = 0) -> None:
    """val_rshift, destination, value"""
    pass

def val_add(p0: Param = 0, p1: Param = 0) -> None:
    """val_add, destination, value"""
    pass

def val_sub(p0: Param = 0, p1: Param = 0) -> None:
    """val_sub, destination, value"""
    pass

def val_mul(p0: Param = 0, p1: Param = 0) -> None:
    """val_mul, destination, value"""
    pass

def val_div(p0: Param = 0, p1: Param = 0) -> None:
    """val_div, destination, value"""
    pass

def val_mod(p0: Param = 0, p1: Param = 0) -> None:
    """val_mod, destination, value"""
    pass

def val_min(p0: Param = 0, p1: Param = 0) -> None:
    """val_min, destination, value"""
    pass

def val_max(p0: Param = 0, p1: Param = 0) -> None:
    """val_max, destination, value"""
    pass

def val_clamp(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """val_clamp, destination, lower_bound, upper_bound"""
    pass

def val_abs(p0: Param = 0) -> None:
    """val_abs, destination"""
    pass

def val_or(p0: Param = 0, p1: Param = 0) -> None:
    """val_or, destination, value"""
    pass

def val_and(p0: Param = 0, p1: Param = 0) -> None:
    """val_and, destination, value"""
    pass

def store_or(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_or, destination, value, value"""
    pass

def store_and(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_and, destination, value, value"""
    pass

def store_mod(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_mod, destination, value, value"""
    pass

def store_add(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_add, destination, value, value"""
    pass

def store_sub(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_sub, destination, value, value"""
    pass

def store_mul(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_mul, destination, value, value"""
    pass

def store_div(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_div, destination, value, value"""
    pass

def set_fixed_point_multiplier(p0: Param = 0) -> None:
    """set_fixed_point_multiplier, value"""
    pass

def store_sqrt(p0: Param = 0, p1: Param = 0) -> None:
    """store_sqrt, destination_fixed_point, value_fixed_point"""
    pass

def store_pow(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_pow, destination_fixed_point, value_fixed_point, power_fixed_point"""
    pass

def store_sin(p0: Param = 0, p1: Param = 0) -> None:
    """store_sin, destination_fixed_point, value_fixed_point"""
    pass

def store_cos(p0: Param = 0, p1: Param = 0) -> None:
    """store_cos, destination_fixed_point, value_fixed_point"""
    pass

def store_tan(p0: Param = 0, p1: Param = 0) -> None:
    """store_tan, destination_fixed_point, value_fixed_point"""
    pass

def convert_to_fixed_point(p0: Param = 0) -> None:
    """convert_to_fixed_point, destination_fixed_point"""
    pass

def convert_from_fixed_point(p0: Param = 0) -> None:
    """convert_from_fixed_point, destination"""
    pass

def assign(p0: Param = 0, p1: Param = 0) -> None:
    """assign, destination, value"""
    pass

def shuffle_range(p0: Param = 0, p1: Param = 0) -> None:
    """shuffle_range, reg_no, reg_no"""
    pass

def store_random(p0: Param = 0, p1: Param = 0) -> None:
    """store_random, destination, upper_range"""
    pass

def store_random_in_range(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_random_in_range, destination, range_low, range_high"""
    pass

def store_asin(p0: Param = 0, p1: Param = 0) -> None:
    """store_asin, destination_fixed_point, value_fixed_point"""
    pass

def store_acos(p0: Param = 0, p1: Param = 0) -> None:
    """store_acos, destination_fixed_point, value_fixed_point"""
    pass

def store_atan(p0: Param = 0, p1: Param = 0) -> None:
    """store_atan, destination_fixed_point, value_fixed_point"""
    pass

def store_atan2(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_atan2, destination_fixed_point, y_fixed_point, x_fixed_point"""
    pass

def store_troop_gold(p0: Param = 0, p1: Param = 0) -> None:
    """store_troop_gold, destination, troop_id"""
    pass

def store_num_free_stacks(p0: Param = 0, p1: Param = 0) -> None:
    """store_num_free_stacks, destination, party_id"""
    pass

def store_num_free_prisoner_stacks(p0: Param = 0, p1: Param = 0) -> None:
    """store_num_free_prisoner_stacks, destination, party_id"""
    pass

def store_party_size(p0: Param = 0, p1: Param = 0) -> None:
    """store_party_size, destination,[party_id]"""
    pass

def store_party_size_wo_prisoners(p0: Param = 0, p1: Param = 0) -> None:
    """store_party_size_wo_prisoners, destination, [party_id]"""
    pass

def store_troop_kind_count(p0: Param = 0, p1: Param = 0) -> None:
    """store_troop_kind_count, destination, troop_type_id"""
    pass

def store_num_regular_prisoners(p0: Param = 0, p1: Param = 0) -> None:
    """store_num_regular_prisoners, destination, party_id"""
    pass

def store_troop_count_companions(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_troop_count_companions, destination, troop_id, [party_id]"""
    pass

def store_troop_count_prisoners(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_troop_count_prisoners, destination, troop_id, [party_id]"""
    pass

def store_item_kind_count(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_item_kind_count, destination, item_id, [troop_id]"""
    pass

def store_free_inventory_capacity(p0: Param = 0, p1: Param = 0) -> None:
    """store_free_inventory_capacity, destination, [troop_id]"""
    pass

def store_skill_level(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_skill_level, destination, skill_id, [troop_id]"""
    pass

def store_character_level(p0: Param = 0, p1: Param = 0) -> None:
    """store_character_level, destination, [troop_id]"""
    pass

def store_attribute_level(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_attribute_level, destination, troop_id, attribute_id"""
    pass

def store_faction_of_troop(p0: Param = 0, p1: Param = 0) -> None:
    """store_faction_of_troop, destination, troop_id"""
    pass

def store_troop_health(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_troop_health, destination, troop_id, [absolute]"""
    pass

def store_proficiency_level(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_proficiency_level, destination, troop_id, attribute_id"""
    pass

def store_main_party_wounded(p0: Param = 0) -> None:
    """store_main_party_wounded, destination"""
    pass

def store_relation(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_relation, destination, faction_id_1, faction_id_2"""
    pass

def set_conversation_speaker_troop(p0: Param = 0) -> None:
    """set_conversation_speaker_troop, troop_id"""
    pass

def set_conversation_speaker_agent(p0: Param = 0) -> None:
    """set_conversation_speaker_agent, agent_id"""
    pass

def store_conversation_agent(p0: Param = 0) -> None:
    """store_conversation_agent, destination"""
    pass

def store_conversation_troop(p0: Param = 0) -> None:
    """store_conversation_troop, destination"""
    pass

def store_partner_faction(p0: Param = 0) -> None:
    """store_partner_faction, destination"""
    pass

def store_encountered_party(p0: Param = 0) -> None:
    """store_encountered_party, destination"""
    pass

def store_encountered_party2(p0: Param = 0) -> None:
    """store_encountered_party2, destination"""
    pass

def store_faction_of_party(p0: Param = 0, p1: Param = 0) -> None:
    """store_faction_of_party, destination, party_id"""
    pass

def set_encountered_party(p0: Param = 0) -> None:
    """set_encountered_party, party_no"""
    pass

def store_current_scene(p0: Param = 0) -> None:
    """store_current_scene, destination"""
    pass

def store_zoom_amount(p0: Param = 0) -> None:
    """store_zoom_amount, destination_fixed_point"""
    pass

def set_zoom_amount(p0: Param = 0) -> None:
    """set_zoom_amount, value_fixed_point"""
    pass

def is_zoom_disabled() -> None:
    """is_zoom_disabled"""
    pass

def store_item_value(p0: Param = 0, p1: Param = 0) -> None:
    """store_item_value, destination, item_id"""
    pass

def store_troop_value(p0: Param = 0, p1: Param = 0) -> None:
    """store_troop_value, destination, troop_id"""
    pass

def store_partner_quest(p0: Param = 0) -> None:
    """store_partner_quest, destination"""
    pass

def store_random_quest_in_range(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_random_quest_in_range, destination, lower_bound, upper_bound"""
    pass

def store_random_troop_to_raise(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_random_troop_to_raise, destination, lower_bound, upper_bound"""
    pass

def store_random_troop_to_capture(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_random_troop_to_capture, destination, lower_bound, upper_bound"""
    pass

def store_random_party_in_range(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_random_party_in_range, destination, lower_bound, upper_bound"""
    pass

def store01_random_parties_in_range(p0: Param = 0, p1: Param = 0) -> None:
    """store01_random_parties_in_range, lower_bound, upper_bound"""
    pass

def store_random_horse(p0: Param = 0) -> None:
    """store_random_horse, destination"""
    pass

def store_random_equipment(p0: Param = 0) -> None:
    """store_random_equipment, destination"""
    pass

def store_random_armor(p0: Param = 0) -> None:
    """store_random_armor, destination"""
    pass

def store_quest_number(p0: Param = 0, p1: Param = 0) -> None:
    """store_quest_number, destination, quest_id"""
    pass

def store_quest_item(p0: Param = 0, p1: Param = 0) -> None:
    """store_quest_item, destination, item_id"""
    pass

def store_quest_troop(p0: Param = 0, p1: Param = 0) -> None:
    """store_quest_troop, destination, troop_id"""
    pass

def store_current_hours(p0: Param = 0) -> None:
    """store_current_hours, destination"""
    pass

def store_time_of_day(p0: Param = 0) -> None:
    """store_time_of_day, destination"""
    pass

def store_current_day(p0: Param = 0) -> None:
    """store_current_day, destination"""
    pass

def is_currently_night() -> None:
    """is_currently_night"""
    pass

def store_distance_to_party_from_party(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_distance_to_party_from_party, destination, party_id, party_id"""
    pass

def get_party_ai_behavior(p0: Param = 0, p1: Param = 0) -> None:
    """get_party_ai_behavior, destination, party_id"""
    pass

def get_party_ai_object(p0: Param = 0, p1: Param = 0) -> None:
    """get_party_ai_object, destination, party_id"""
    pass

def party_get_ai_target_position(p0: Param = 0, p1: Param = 0) -> None:
    """party_get_ai_target_position, position, party_id"""
    pass

def get_party_ai_current_behavior(p0: Param = 0, p1: Param = 0) -> None:
    """get_party_ai_current_behavior, destination, party_id"""
    pass

def get_party_ai_current_object(p0: Param = 0, p1: Param = 0) -> None:
    """get_party_ai_current_object, destination, party_id"""
    pass

def store_num_parties_created(p0: Param = 0, p1: Param = 0) -> None:
    """store_num_parties_created, destination, party_template_id"""
    pass

def store_num_parties_destroyed(p0: Param = 0, p1: Param = 0) -> None:
    """store_num_parties_destroyed, destination, party_template_id"""
    pass

def store_num_parties_destroyed_by_player(p0: Param = 0, p1: Param = 0) -> None:
    """store_num_parties_destroyed_by_player, destination, party_template_id"""
    pass

def store_num_parties_of_template(p0: Param = 0, p1: Param = 0) -> None:
    """store_num_parties_of_template, destination, party_template_id"""
    pass

def store_random_party_of_template(p0: Param = 0, p1: Param = 0) -> None:
    """store_random_party_of_template, destination, party_template_id"""
    pass

def str_is_empty(p0: Param = 0) -> None:
    """str_is_empty, string_register"""
    pass

def str_clear(p0: Param = 0) -> None:
    """str_clear, string_register"""
    pass

def str_store_string(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_string, string_register, string_id"""
    pass

def str_store_string_reg(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_string_reg, string_register, string_no"""
    pass

def str_store_troop_name(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_troop_name, string_register, troop_id"""
    pass

def str_store_troop_name_plural(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_troop_name_plural, string_register, troop_id"""
    pass

def str_store_troop_name_by_count(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """str_store_troop_name_by_count, string_register, troop_id, number"""
    pass

def str_store_item_name(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_item_name, string_register, item_id"""
    pass

def str_store_item_name_plural(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_item_name_plural, string_register, item_id"""
    pass

def str_store_item_name_by_count(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_item_name_by_count, string_register, item_id"""
    pass

def str_store_party_name(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_party_name, string_register, party_id"""
    pass

def str_store_agent_name(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_agent_name, string_register, agent_id"""
    pass

def str_store_faction_name(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_faction_name, string_register, faction_id"""
    pass

def str_store_quest_name(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_quest_name, string_register, quest_id"""
    pass

def str_store_info_page_name(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_info_page_name, string_register, info_page_id"""
    pass

def str_store_date(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_date, string_register, number_of_hours_to_add_to_the_current_date"""
    pass

def str_store_troop_name_link(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_troop_name_link, string_register, troop_id"""
    pass

def str_store_party_name_link(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_party_name_link, string_register, party_id"""
    pass

def str_store_faction_name_link(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_faction_name_link, string_register, faction_id"""
    pass

def str_store_quest_name_link(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_quest_name_link, string_register, quest_id"""
    pass

def str_store_info_page_name_link(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_info_page_name_link, string_register, info_page_id"""
    pass

def str_store_class_name(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_class_name, string_register, class_id"""
    pass

def str_store_player_username(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_player_username, string_register, player_id"""
    pass

def str_store_server_password(p0: Param = 0) -> None:
    """str_store_server_password, string_register"""
    pass

def str_store_server_name(p0: Param = 0) -> None:
    """str_store_server_name, string_register"""
    pass

def str_store_welcome_message(p0: Param = 0) -> None:
    """str_store_welcome_message, string_register"""
    pass

def str_encode_url(p0: Param = 0) -> None:
    """str_encode_url, string_register"""
    pass

def store_remaining_team_no(p0: Param = 0) -> None:
    """store_remaining_team_no, destination"""
    pass

def store_mission_timer_a_msec(p0: Param = 0) -> None:
    """store_mission_timer_a_msec, destination"""
    pass

def store_mission_timer_b_msec(p0: Param = 0) -> None:
    """store_mission_timer_b_msec, destination"""
    pass

def store_mission_timer_c_msec(p0: Param = 0) -> None:
    """store_mission_timer_c_msec, destination"""
    pass

def store_mission_timer_a(p0: Param = 0) -> None:
    """store_mission_timer_a, destination"""
    pass

def store_mission_timer_b(p0: Param = 0) -> None:
    """store_mission_timer_b, destination"""
    pass

def store_mission_timer_c(p0: Param = 0) -> None:
    """store_mission_timer_c, destination"""
    pass

def reset_mission_timer_a() -> None:
    """reset_mission_timer_a"""
    pass

def reset_mission_timer_b() -> None:
    """reset_mission_timer_b"""
    pass

def reset_mission_timer_c() -> None:
    """reset_mission_timer_c"""
    pass

def set_cheer_at_no_enemy(p0: Param = 0) -> None:
    """set_cheer_at_no_enemy, value"""
    pass

def store_enemy_count(p0: Param = 0) -> None:
    """store_enemy_count, destination"""
    pass

def store_friend_count(p0: Param = 0) -> None:
    """store_friend_count, destination"""
    pass

def store_ally_count(p0: Param = 0) -> None:
    """store_ally_count, destination"""
    pass

def store_defender_count(p0: Param = 0) -> None:
    """store_defender_count, destination"""
    pass

def store_attacker_count(p0: Param = 0) -> None:
    """store_attacker_count, destination"""
    pass

def store_normalized_team_count(p0: Param = 0, p1: Param = 0) -> None:
    """store_normalized_team_count, destination, team_no"""
    pass

def set_postfx(p0: Param = 0) -> None:
    """set_postfx, postfx_params-ID"""
    pass

def set_river_shader_to_mud(p0: Param = 0) -> None:
    """set_river_shader_to_mud, ???"""
    pass

def show_troop_details(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """show_troop_details, troop_id, position, troop_price"""
    pass

def set_skybox(p0: Param = 0, p1: Param = 0) -> None:
    """set_skybox, non_hdr_skybox_index, hdr_skybox_index"""
    pass

def set_startup_sun_light(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """set_startup_sun_light, r, g, b"""
    pass

def set_startup_ambient_light(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """set_startup_ambient_light, r, g, b"""
    pass

def set_startup_ground_ambient_light(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """set_startup_ground_ambient_light, r, g, b"""
    pass

def rebuild_shadow_map() -> None:
    """rebuild_shadow_map"""
    pass

def get_startup_sun_light(p0: Param = 0) -> None:
    """get_startup_sun_light, position_no"""
    pass

def get_startup_ambient_light(p0: Param = 0) -> None:
    """get_startup_ambient_light, position_no"""
    pass

def get_startup_ground_ambient_light(p0: Param = 0) -> None:
    """get_startup_ground_ambient_light, position_no"""
    pass

def set_shader_param_int(p0: Param = 0, p1: Param = 0) -> None:
    """set_shader_param_int, parameter_name, value"""
    pass

def set_shader_param_float(p0: Param = 0, p1: Param = 0) -> None:
    """set_shader_param_float, parameter_name, value_fixed_point"""
    pass

def set_shader_param_float4(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """set_shader_param_float4, parameter_name, valuex, valuey, valuez, valuew"""
    pass

def set_shader_param_float4x4(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0) -> None:
    """set_shader_param_float4x4, parameter_name, [0][0], [0][1], [0][2], [1][0], [1][1], [1][2], [2][0], [2][1], [2][2], [3][0], [3][1], [3][2]"""
    pass

def prop_instance_deform_to_time(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_deform_to_time, prop_instance_no, value"""
    pass

def prop_instance_deform_in_range(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """prop_instance_deform_in_range, prop_instance_no, start_frame, end_frame, duration-in-1/1000-seconds"""
    pass

def prop_instance_deform_in_cycle_loop(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """prop_instance_deform_in_cycle_loop, prop_instance_no, start_frame, end_frame, duration-in-1/1000-seconds"""
    pass

def prop_instance_get_current_deform_progress(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_get_current_deform_progress, destination, prop_instance_no"""
    pass

def prop_instance_get_current_deform_frame(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_get_current_deform_frame, destination, prop_instance_no"""
    pass

def prop_instance_set_material(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """prop_instance_set_material, prop_instance_no, sub_mesh_no, string_register"""
    pass

def agent_ai_get_num_cached_enemies(p0: Param = 0, p1: Param = 0) -> None:
    """agent_ai_get_num_cached_enemies, destination, agent_no"""
    pass

def agent_ai_get_cached_enemy(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_ai_get_cached_enemy, destination, agent_no, cache_index"""
    pass

def item_get_weight(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_weight, destination_fixed_point, item_kind_no"""
    pass

def item_get_value(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_value, destination, item_kind_no"""
    pass

def item_get_difficulty(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_difficulty, destination, item_kind_no"""
    pass

def item_get_head_armor(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_head_armor, destination, item_kind_no"""
    pass

def item_get_body_armor(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_body_armor, destination, item_kind_no"""
    pass

def item_get_leg_armor(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_leg_armor, destination, item_kind_no"""
    pass

def item_get_hit_points(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_hit_points, destination, item_kind_no"""
    pass

def item_get_weapon_length(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_weapon_length, destination, item_kind_no"""
    pass

def item_get_speed_rating(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_speed_rating, destination, item_kind_no"""
    pass

def item_get_missile_speed(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_missile_speed, destination, item_kind_no"""
    pass

def item_get_max_ammo(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_max_ammo, destination, item_kind_no"""
    pass

def item_get_accuracy(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_accuracy, destination, item_kind_no"""
    pass

def item_get_shield_height(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_shield_height, destination_fixed_point, item_kind_no"""
    pass

def item_get_horse_scale(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_horse_scale, destination_fixed_point, item_kind_no"""
    pass

def item_get_horse_speed(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_horse_speed, destination, item_kind_no"""
    pass

def item_get_horse_maneuver(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_horse_maneuver, destination, item_kind_no"""
    pass

def item_get_food_quality(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_food_quality, destination, item_kind_no"""
    pass

def item_get_abundance(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_abundance, destination, item_kind_no"""
    pass

def item_get_thrust_damage(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_thrust_damage, destination, item_kind_no"""
    pass

def item_get_thrust_damage_type(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_thrust_damage_type, destination, item_kind_no"""
    pass

def item_get_swing_damage(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_swing_damage, destination, item_kind_no"""
    pass

def item_get_swing_damage_type(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_swing_damage_type, destination, item_kind_no"""
    pass

def item_get_horse_charge_damage(p0: Param = 0, p1: Param = 0) -> None:
    """item_get_horse_charge_damage, destination, item_kind_no"""
    pass

def item_has_property(p0: Param = 0, p1: Param = 0) -> None:
    """item_has_property, item_kind_no, property"""
    pass

def item_has_capability(p0: Param = 0, p1: Param = 0) -> None:
    """item_has_capability, item_kind_no, capability"""
    pass

def item_has_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """item_has_modifier, item_kind_no, item_modifier_no"""
    pass

def item_has_faction(p0: Param = 0, p1: Param = 0) -> None:
    """item_has_faction, item_kind_no, faction_no"""
    pass

def str_store_player_face_keys(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_player_face_keys, string_no, player_id"""
    pass

def player_set_face_keys(p0: Param = 0, p1: Param = 0) -> None:
    """player_set_face_keys, player_id, string_no"""
    pass

def str_store_agent_face_keys(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_agent_face_keys, string_no, agent_id"""
    pass

def str_store_troop_face_keys(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """str_store_troop_face_keys, string_no, troop_no, [alt]"""
    pass

def troop_set_face_keys(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_set_face_keys, troop_no, string_no, [alt]"""
    pass

def face_keys_get_hair(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_get_hair, destination, string_no"""
    pass

def face_keys_set_hair(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_set_hair, string_no, value"""
    pass

def face_keys_get_beard(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_get_beard, destination, string_no"""
    pass

def face_keys_set_beard(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_set_beard, string_no, value"""
    pass

def face_keys_get_face_texture(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_get_face_texture, destination, string_no"""
    pass

def face_keys_set_face_texture(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_set_face_texture, string_no, value"""
    pass

def face_keys_get_hair_texture(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_get_hair_texture, destination, string_no"""
    pass

def face_keys_set_hair_texture(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_set_hair_texture, string_no, value"""
    pass

def face_keys_get_hair_color(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_get_hair_color, destination, string_no"""
    pass

def face_keys_set_hair_color(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_set_hair_color, string_no, value"""
    pass

def face_keys_get_age(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_get_age, destination, string_no"""
    pass

def face_keys_set_age(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_set_age, string_no, value"""
    pass

def face_keys_get_skin_color(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_get_skin_color, destination, string_no"""
    pass

def face_keys_set_skin_color(p0: Param = 0, p1: Param = 0) -> None:
    """face_keys_set_skin_color, string_no, value"""
    pass

def face_keys_get_morph_key(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """face_keys_get_morph_key, destination, string_no, key_no"""
    pass

def face_keys_set_morph_key(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """face_keys_set_morph_key, string_no, key_no, value"""
    pass

def val_shr(p0: Param = 0, p1: Param = 0) -> None:
    """val_shr, value, shift"""
    pass

def store_shr(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_shr, destination, value, shift"""
    pass

def val_lshr(p0: Param = 0, p1: Param = 0) -> None:
    """val_lshr, value, shift"""
    pass

def store_lshr(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_lshr, destination, value, shift"""
    pass

def val_shl(p0: Param = 0, p1: Param = 0) -> None:
    """val_shl, value, shift"""
    pass

def store_shl(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_shl, destination, value, shift"""
    pass

def val_xor(p0: Param = 0, p1: Param = 0) -> None:
    """val_xor, value1, value2"""
    pass

def store_xor(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """store_xor, destination, value1, value2"""
    pass

def val_not(p0: Param = 0) -> None:
    """val_not, value"""
    pass

def store_not(p0: Param = 0, p1: Param = 0) -> None:
    """store_not, destination, value"""
    pass

def player_set_skin(p0: Param = 0, p1: Param = 0) -> None:
    """player_set_skin, player_no, skin_no"""
    pass

def player_stop_controlling_agent(p0: Param = 0) -> None:
    """player_stop_controlling_agent, player_no"""
    pass

def player_set_banner_id(p0: Param = 0, p1: Param = 0) -> None:
    """player_set_banner_id, player_no, banner_no"""
    pass

def player_set_username(p0: Param = 0, p1: Param = 0) -> None:
    """player_set_username, player_no, string_no"""
    pass

def player_temp_ban(p0: Param = 0, p1: Param = 0) -> None:
    """player_temp_ban, player_no, ban_time"""
    pass

def register_get(p0: Param = 0, p1: Param = 0) -> None:
    """register_get, destination, index"""
    pass

def register_set(p0: Param = 0, p1: Param = 0) -> None:
    """register_set, index, value"""
    pass

def store_wse_version(p0: Param = 0, p1: Param = 0) -> None:
    """store_wse_version, destination, component"""
    pass

def item_slot_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """item_slot_gt, item_kind_no, slot_no, value"""
    pass

def party_template_slot_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_template_slot_gt, party_template_no, slot_no, value"""
    pass

def troop_slot_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_slot_gt, troop_no, slot_no, value"""
    pass

def faction_slot_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """faction_slot_gt, faction_no, slot_no, value"""
    pass

def quest_slot_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """quest_slot_gt, quest_no, slot_no, value"""
    pass

def scene_slot_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_slot_gt, site_no, slot_no, value"""
    pass

def party_slot_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_slot_gt, party_no, slot_no, value"""
    pass

def player_slot_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """player_slot_gt, player_no, slot_no, value"""
    pass

def team_slot_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """team_slot_gt, team_no, slot_no, value"""
    pass

def agent_slot_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_slot_gt, agent_no, slot_no, value"""
    pass

def scene_prop_slot_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_prop_slot_gt, prop_instance_no, slot_no, value"""
    pass

def store_current_trigger(p0: Param = 0) -> None:
    """store_current_trigger, destination"""
    pass

def return_values(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0, p15: Param = 0) -> None:
    """return_values, [value_1], [value_2], [value_3], [value_4], [value_5], [value_6], [value_7], [value_8], [value_9], [value_10], [value_11], [value_12], [value_13], [value_14], [value_15], [value_16]"""
    pass

def store_num_return_values(p0: Param = 0) -> None:
    """store_num_return_values, destination"""
    pass

def store_return_value(p0: Param = 0, p1: Param = 0) -> None:
    """store_return_value, destination, [value]"""
    pass

def set_forced_lod(p0: Param = 0) -> None:
    """set_forced_lod, lod_level"""
    pass

def send_message_to_url_advanced(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0) -> None:
    """send_message_to_url_advanced, url_string, user_agent_string, [success_callback_script_no], [failure_callback_script_no], [skip_parsing], [timeout]"""
    pass

def mtsrand(p0: Param = 0) -> None:
    """mtsrand, value"""
    pass

def mtrand(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """mtrand, destination, min, max"""
    pass

def get_time(p0: Param = 0, p1: Param = 0) -> None:
    """get_time, destination, [local]"""
    pass

def order_flag_is_active() -> None:
    """order_flag_is_active"""
    pass

def play_bink_file(p0: Param = 0, p1: Param = 0) -> None:
    """play_bink_file, path_from_module_directory, [duration_in_ms]"""
    pass

def process_advanced_url_messages() -> None:
    """process_advanced_url_messages"""
    pass

def sleep_ms(p0: Param = 0) -> None:
    """sleep_ms, time"""
    pass

def timer_reset(p0: Param = 0, p1: Param = 0) -> None:
    """timer_reset, timer_register_no, [use_game_time]"""
    pass

def timer_get_elapsed_time(p0: Param = 0, p1: Param = 0) -> None:
    """timer_get_elapsed_time, destination, timer_register_no"""
    pass

def shell_open_url(p0: Param = 0) -> None:
    """shell_open_url, url"""
    pass

def set_main_party(p0: Param = 0) -> None:
    """set_main_party, party_no"""
    pass

def get_main_party(p0: Param = 0) -> None:
    """get_main_party, destination"""
    pass

def make_screenshot(p0: Param = 0, p1: Param = 0) -> None:
    """make_screenshot, format, file"""
    pass

def send_post_message_to_url_advanced(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0) -> None:
    """send_post_message_to_url_advanced, url_string, user_agent_string, post_data, [success_callback_script_no], [failure_callback_script_no], [skip_parsing], [timeout]"""
    pass

def set_random_seed(p0: Param = 0) -> None:
    """set_random_seed, value"""
    pass

def store_application_time(p0: Param = 0) -> None:
    """store_application_time, destination"""
    pass

def is_party_skill(p0: Param = 0) -> None:
    """is_party_skill, skill_no"""
    pass

def game_key_get_key(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """game_key_get_key, destination, game_key_no, [alternarive], [modifier]"""
    pass

def key_released(p0: Param = 0, p1: Param = 0) -> None:
    """key_released, key, [bypass_console_check]"""
    pass

def game_key_released(p0: Param = 0, p1: Param = 0) -> None:
    """game_key_released, game_key_no, [bypass_console_check]"""
    pass

def dict_create(p0: Param = 0) -> None:
    """dict_create, destination"""
    pass

def dict_free(p0: Param = 0) -> None:
    """dict_free, dict"""
    pass

def dict_load_file(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """dict_load_file, dict, file, [mode], [ini]"""
    pass

def dict_load_dict(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """dict_load_dict, dict_1, dict_2, [mode]"""
    pass

def dict_save(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """dict_save, dict, file, [ini]"""
    pass

def dict_clear(p0: Param = 0) -> None:
    """dict_clear, dict"""
    pass

def dict_is_empty(p0: Param = 0) -> None:
    """dict_is_empty, dict"""
    pass

def dict_has_key(p0: Param = 0, p1: Param = 0) -> None:
    """dict_has_key, dict, key"""
    pass

def dict_get_size(p0: Param = 0, p1: Param = 0) -> None:
    """dict_get_size, destination, dict"""
    pass

def dict_delete_file(p0: Param = 0, p1: Param = 0) -> None:
    """dict_delete_file, file, [ini]"""
    pass

def dict_get_str(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """dict_get_str, string_register, dict, key, [default]"""
    pass

def dict_get_int(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """dict_get_int, destination, dict, key, [default]"""
    pass

def dict_set_str(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """dict_set_str, dict, key, string_no"""
    pass

def dict_set_int(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """dict_set_int, dict, key, value"""
    pass

def dict_get_key_by_iterator(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """dict_get_key_by_iterator, string_register, dict, iterator"""
    pass

def dict_get_pos(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """dict_get_pos, position_register, dict, key, [default_position_register]"""
    pass

def dict_set_pos(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """dict_set_pos, dict, key, position_register"""
    pass

def dict_load_file_json(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """dict_load_file_json, dict, file, [mode]"""
    pass

def dict_save_json(p0: Param = 0, p1: Param = 0) -> None:
    """dict_save_json, dict, file"""
    pass

def dict_from_url_encoded_json(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """dict_from_url_encoded_json, dict, string, [mode]"""
    pass

def dict_to_url_encoded_json(p0: Param = 0, p1: Param = 0) -> None:
    """dict_to_url_encoded_json, string_register, dict"""
    pass

def dict_erase(p0: Param = 0, p1: Param = 0) -> None:
    """dict_erase, dict, key"""
    pass

def dict_delete_file_json(p0: Param = 0) -> None:
    """dict_delete_file_json, file"""
    pass

def agent_get_item_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_item_modifier, destination, agent_no"""
    pass

def agent_get_item_slot_modifier(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_item_slot_modifier, destination, agent_no, item_slot_no"""
    pass

def agent_get_animation_progress(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_animation_progress, destination, agent_no, [channel_no]"""
    pass

def agent_get_dna(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_dna, destination, agent_no"""
    pass

def agent_get_ground_scene_prop(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_ground_scene_prop, destination, agent_no"""
    pass

def agent_set_item_slot_ammo(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_item_slot_ammo, agent_no, item_slot_no, value"""
    pass

def agent_get_item_slot_hit_points(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_item_slot_hit_points, destination, agent_no, item_slot_no"""
    pass

def agent_set_item_slot_hit_points(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_item_slot_hit_points, agent_no, item_slot_no, value"""
    pass

def agent_get_wielded_item_slot_no(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_wielded_item_slot_no, destination, agent_no, [hand_no]"""
    pass

def agent_get_scale(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_scale, destination_fixed_point, agent_no"""
    pass

def agent_set_forced_lod(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_forced_lod, agent_no, lod_level"""
    pass

def agent_get_item_slot_flags(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_item_slot_flags, destination, agent_no, item_slot_no"""
    pass

def agent_ai_get_move_target_position(p0: Param = 0, p1: Param = 0) -> None:
    """agent_ai_get_move_target_position, position_register, agent_no"""
    pass

def agent_set_horse(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_horse, agent_no, horse_agent_no"""
    pass

def agent_ai_set_simple_behavior(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_ai_set_simple_behavior, agent_no, simple_behavior, [guaranteed_time]"""
    pass

def agent_accelerate(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_accelerate, agent_no, position_register_no, [movement_timer_fixed_point]"""
    pass

def agent_set_item_slot_modifier(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_item_slot_modifier, agent_no, item_slot_no, item_modifier_no"""
    pass

def agent_body_meta_mesh_set_vertex_keys_time_point(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_body_meta_mesh_set_vertex_keys_time_point, agent_no, body_meta_mesh, time_point"""
    pass

def agent_body_meta_mesh_set_visibility(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_body_meta_mesh_set_visibility, agent_no, body_meta_mesh, value"""
    pass

def agent_set_personal_animation(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_personal_animation, agent_no, anim_no, anim_no"""
    pass

def agent_get_personal_animation(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_get_personal_animation, destination, agent_no, anim_no"""
    pass

def agent_set_default_animations(p0: Param = 0) -> None:
    """agent_set_default_animations, agent_no"""
    pass

def agent_cancel_current_animation(p0: Param = 0, p1: Param = 0) -> None:
    """agent_cancel_current_animation, agent_no, channel_no"""
    pass

def agent_get_ranged_damage_modifier(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_ranged_damage_modifier, destination, agent_no"""
    pass

def agent_add_stun(p0: Param = 0, p1: Param = 0) -> None:
    """agent_add_stun, agent_no, duration"""
    pass

def agent_body_meta_mesh_deform_in_range(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """agent_body_meta_mesh_deform_in_range, agent_no, body_meta_mesh, start_frame, end_frame, time_period"""
    pass

def agent_body_meta_mesh_deform_in_cycle_loop(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """agent_body_meta_mesh_deform_in_cycle_loop, agent_no, body_meta_mesh, start_frame, end_frame, time_period"""
    pass

def agent_body_meta_mesh_get_current_deform_progress(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_body_meta_mesh_get_current_deform_progress, destination, agent_no, body_meta_mesh"""
    pass

def agent_body_meta_mesh_get_current_deform_frame(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_body_meta_mesh_get_current_deform_frame, destination, agent_no, body_meta_mesh"""
    pass

def agent_set_footstep_sound(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """agent_set_footstep_sound, agent_no, type, sound_no"""
    pass

def agent_get_horse_rotation_velocity(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_horse_rotation_velocity, destination_fixed_point, agent_no"""
    pass

def agent_get_current_vertical_speed(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_current_vertical_speed, destination, agent_no"""
    pass

def agent_set_current_vertical_speed(p0: Param = 0, p1: Param = 0) -> None:
    """agent_set_current_vertical_speed, agent_no, value"""
    pass

def agent_get_position_in_group(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_position_in_group, position_register, agent_no"""
    pass

def agent_get_current_ai_mesh_face_group(p0: Param = 0, p1: Param = 0) -> None:
    """agent_get_current_ai_mesh_face_group, destination, agent_no"""
    pass

def multiplayer_send_chat_message_to_player(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """multiplayer_send_chat_message_to_player, player_no, sender_player_no, text, [type]"""
    pass

def multiplayer_send_composite_message_to_player(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """multiplayer_send_composite_message_to_player, player_no, message_type, message_register"""
    pass

def multiplayer_send_composite_message_to_server(p0: Param = 0, p1: Param = 0) -> None:
    """multiplayer_send_composite_message_to_server, message_type, message_register"""
    pass

def multiplayer_get_cur_profile(p0: Param = 0) -> None:
    """multiplayer_get_cur_profile, destination"""
    pass

def multiplayer_get_num_profiles(p0: Param = 0) -> None:
    """multiplayer_get_num_profiles, destination"""
    pass

def multiplayer_message_init(p0: Param = 0) -> None:
    """multiplayer_message_init, message_register"""
    pass

def multiplayer_message_put_string(p0: Param = 0, p1: Param = 0) -> None:
    """multiplayer_message_put_string, message_register, string"""
    pass

def multiplayer_message_put_int(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """multiplayer_message_put_int, message_register, value, [num_bits]"""
    pass

def multiplayer_message_put_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """multiplayer_message_put_position, message_register, position_register, [local]"""
    pass

def multiplayer_message_put_coordinate(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """multiplayer_message_put_coordinate, message_register, position_register, [local]"""
    pass

def multiplayer_cur_message_get_string(p0: Param = 0) -> None:
    """multiplayer_cur_message_get_string, string_register"""
    pass

def multiplayer_cur_message_get_int(p0: Param = 0, p1: Param = 0) -> None:
    """multiplayer_cur_message_get_int, destination, [num_bits]"""
    pass

def multiplayer_cur_message_get_position(p0: Param = 0, p1: Param = 0) -> None:
    """multiplayer_cur_message_get_position, position_register, [local]"""
    pass

def multiplayer_cur_message_get_coordinate(p0: Param = 0, p1: Param = 0) -> None:
    """multiplayer_cur_message_get_coordinate, position_register, [local]"""
    pass

def multiplayer_cur_profile_get_skin(p0: Param = 0) -> None:
    """multiplayer_cur_profile_get_skin, destination"""
    pass

def multiplayer_connect_to_server(p0: Param = 0, p1: Param = 0) -> None:
    """multiplayer_connect_to_server, address, password"""
    pass

def server_set_password_admin(p0: Param = 0) -> None:
    """server_set_password_admin, password"""
    pass

def server_set_password_private(p0: Param = 0) -> None:
    """server_set_password_private, password"""
    pass

def server_map_rotation_get_count(p0: Param = 0) -> None:
    """server_map_rotation_get_count, destination"""
    pass

def server_map_rotation_get_index(p0: Param = 0) -> None:
    """server_map_rotation_get_index, destination"""
    pass

def server_map_rotation_set_index(p0: Param = 0) -> None:
    """server_map_rotation_set_index, index"""
    pass

def server_map_rotation_get_map(p0: Param = 0, p1: Param = 0) -> None:
    """server_map_rotation_get_map, destination, index"""
    pass

def server_map_rotation_add_map(p0: Param = 0, p1: Param = 0) -> None:
    """server_map_rotation_add_map, site_no, [index]"""
    pass

def server_map_rotation_remove_map(p0: Param = 0) -> None:
    """server_map_rotation_remove_map, [index]"""
    pass

def server_get_horse_friendly_fire(p0: Param = 0) -> None:
    """server_get_horse_friendly_fire, destination"""
    pass

def server_set_horse_friendly_fire(p0: Param = 0) -> None:
    """server_set_horse_friendly_fire, value"""
    pass

def server_get_show_crosshair(p0: Param = 0) -> None:
    """server_get_show_crosshair, destination"""
    pass

def server_set_show_crosshair(p0: Param = 0) -> None:
    """server_set_show_crosshair, value"""
    pass

def get_server_option_at_connect(p0: Param = 0, p1: Param = 0) -> None:
    """get_server_option_at_connect, destination, [index]"""
    pass

def server_set_password_rcon(p0: Param = 0) -> None:
    """server_set_password_rcon, password"""
    pass

def execute_server_console_command(p0: Param = 0, p1: Param = 0) -> None:
    """execute_server_console_command, string_register, command"""
    pass

def add_anonymous_player(p0: Param = 0, p1: Param = 0) -> None:
    """add_anonymous_player, unique_id, name"""
    pass

def remove_anonymous_player(p0: Param = 0) -> None:
    """remove_anonymous_player, unique_id"""
    pass

def clear_anonymous_players() -> None:
    """clear_anonymous_players"""
    pass

def store_cur_mission_template_no(p0: Param = 0) -> None:
    """store_cur_mission_template_no, destination"""
    pass

def set_show_use_tooltip(p0: Param = 0, p1: Param = 0) -> None:
    """set_show_use_tooltip, tooltip_type, [value]"""
    pass

def set_ally_collision_threshold(p0: Param = 0, p1: Param = 0) -> None:
    """set_ally_collision_threshold, low_boundary, high_boundary"""
    pass

def particle_system_remove(p0: Param = 0) -> None:
    """particle_system_remove, [particle_system_no]"""
    pass

def get_spectated_agent_no(p0: Param = 0) -> None:
    """get_spectated_agent_no, destination"""
    pass

def prop_instance_set_forced_lod(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_set_forced_lod, prop_instance_no, lod_level"""
    pass

def prop_instance_set_variation_id(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_set_variation_id, prop_instance_no, value"""
    pass

def prop_instance_set_variation_id_2(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_set_variation_id_2, prop_instance_no, value"""
    pass

def stop_time(p0: Param = 0) -> None:
    """stop_time, value"""
    pass

def missile_get_path_point_position(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """missile_get_path_point_position, position_register, path_point_no, missile_no"""
    pass

def get_water_level(p0: Param = 0) -> None:
    """get_water_level, destination_fixed_point"""
    pass

def missile_remove_on_hit() -> None:
    """missile_remove_on_hit"""
    pass

def missile_is_valid(p0: Param = 0) -> None:
    """missile_is_valid, missile_no"""
    pass

def missile_get_cur_position(p0: Param = 0, p1: Param = 0) -> None:
    """missile_get_cur_position, position_register, missile_no"""
    pass

def set_prop_collision_threshold(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """set_prop_collision_threshold, attack_direction, low_boundary, high_boundary"""
    pass

def get_camera_position(p0: Param = 0) -> None:
    """get_camera_position, position_register_no"""
    pass

def prop_instance_remove_particle_system(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_remove_particle_system, prop_instance_no, [particle_system_no]"""
    pass

def prop_instance_remove_light(p0: Param = 0) -> None:
    """prop_instance_remove_light, prop_instance_no"""
    pass

def prop_instance_get_sound_progress(p0: Param = 0, p1: Param = 0) -> None:
    """prop_instance_get_sound_progress, destination, scene_prop_id"""
    pass

def set_horse_friendly_fire(p0: Param = 0) -> None:
    """set_horse_friendly_fire, value"""
    pass

def troop_get_skill_points(p0: Param = 0, p1: Param = 0) -> None:
    """troop_get_skill_points, destination, troop_no"""
    pass

def troop_set_skill_points(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_skill_points, troop_no, value"""
    pass

def troop_get_attribute_points(p0: Param = 0, p1: Param = 0) -> None:
    """troop_get_attribute_points, destination, troop_no"""
    pass

def troop_set_attribute_points(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_attribute_points, troop_no, value"""
    pass

def troop_get_proficiency_points(p0: Param = 0, p1: Param = 0) -> None:
    """troop_get_proficiency_points, destination, troop_no"""
    pass

def troop_set_proficiency_points(p0: Param = 0, p1: Param = 0) -> None:
    """troop_set_proficiency_points, troop_no, value"""
    pass

def troop_has_flag(p0: Param = 0, p1: Param = 0) -> None:
    """troop_has_flag, troop_no, flag"""
    pass

def troop_set_skill(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_set_skill, troop_no, skill_no, value"""
    pass

def troop_set_attribute(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_set_attribute, troop_no, attribute, value"""
    pass

def troop_set_proficiency(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """troop_set_proficiency, troop_no, proficiency, value"""
    pass

def item_set_thrust_damage(p0: Param = 0, p1: Param = 0) -> None:
    """item_set_thrust_damage, item_kind_no, value"""
    pass

def item_set_thrust_damage_type(p0: Param = 0, p1: Param = 0) -> None:
    """item_set_thrust_damage_type, item_kind_no, value"""
    pass

def item_set_swing_damage(p0: Param = 0, p1: Param = 0) -> None:
    """item_set_swing_damage, item_kind_no, value"""
    pass

def item_set_swing_damage_type(p0: Param = 0, p1: Param = 0) -> None:
    """item_set_swing_damage_type, item_kind_no, value"""
    pass

def item_set_head_armor(p0: Param = 0, p1: Param = 0) -> None:
    """item_set_head_armor, item_kind_no, value"""
    pass

def item_set_body_armor(p0: Param = 0, p1: Param = 0) -> None:
    """item_set_body_armor, item_kind_no, value"""
    pass

def item_set_leg_armor(p0: Param = 0, p1: Param = 0) -> None:
    """item_set_leg_armor, item_kind_no, value"""
    pass

def item_set_speed_rating(p0: Param = 0, p1: Param = 0) -> None:
    """item_set_speed_rating, item_kind_no, value"""
    pass

def item_set_missile_speed(p0: Param = 0, p1: Param = 0) -> None:
    """item_set_missile_speed, item_kind_no, value"""
    pass

def item_set_horse_blood_particles(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """item_set_horse_blood_particles, item_kind_no, particle_1_no, particle_2_no"""
    pass

def item_set_horse_blood_color(p0: Param = 0, p1: Param = 0) -> None:
    """item_set_horse_blood_color, item_kind_no, color"""
    pass

def cur_item_mesh_set_color(p0: Param = 0, p1: Param = 0) -> None:
    """cur_item_mesh_set_color, mesh_no, color"""
    pass

def cur_item_add_mesh_with_material(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """cur_item_add_mesh_with_material, mesh_name_string_no, material_name_string_no, [lod_begin], [lod_end], [color]"""
    pass

def party_stack_get_experience(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_stack_get_experience, destination, party_no, party_stack_no"""
    pass

def party_stack_get_num_upgradeable(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_stack_get_num_upgradeable, destination, party_no, party_stack_no"""
    pass

def party_has_flag(p0: Param = 0, p1: Param = 0) -> None:
    """party_has_flag, party_no, flag"""
    pass

def party_heal_members(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_heal_members, party_no, troop_no, number"""
    pass

def party_switch_stacks(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """party_switch_stacks, party_no, party_stack_no_1, party_stack_no_2"""
    pass

def party_stack_upgrade(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """party_stack_upgrade, party_no, party_stack_no, amount, upgrade_path"""
    pass

def position_get_vector_to_position(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """position_get_vector_to_position, destination_fixed_point, dest_position_register, position_register_1, position_register_2"""
    pass

def position_align_to_ground(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """position_align_to_ground, position_register, [point_up], [set_z_to_ground_level]"""
    pass

def position_get_length(p0: Param = 0, p1: Param = 0) -> None:
    """position_get_length, destination_fixed_point, position_register"""
    pass

def get_dot_product_of_positions(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """get_dot_product_of_positions, destination_fixed_point, position_register_1, position_register_2"""
    pass

def get_cross_product_of_positions(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """get_cross_product_of_positions, dest_position_register, position_register_1, position_register_2"""
    pass

def str_equals(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """str_equals, string_1, string_2, [case_insensitive]"""
    pass

def str_contains(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """str_contains, string_1, string_2, [case_insensitive]"""
    pass

def str_starts_with(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """str_starts_with, string_1, string_2, [case_insensitive]"""
    pass

def str_ends_with(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """str_ends_with, string_1, string_2, [case_insensitive]"""
    pass

def str_is_alpha(p0: Param = 0, p1: Param = 0) -> None:
    """str_is_alpha, string_1, [index]"""
    pass

def str_is_digit(p0: Param = 0, p1: Param = 0) -> None:
    """str_is_digit, string_1, [index]"""
    pass

def str_is_whitespace(p0: Param = 0, p1: Param = 0) -> None:
    """str_is_whitespace, string_1, [index]"""
    pass

def str_length(p0: Param = 0, p1: Param = 0) -> None:
    """str_length, destination, string_1"""
    pass

def str_index_of(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """str_index_of, destination, string_1, string_2, [start], [end]"""
    pass

def str_last_index_of(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """str_last_index_of, destination, string_1, string_2, [start], [end]"""
    pass

def str_get_char(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """str_get_char, destination, string_1, [index]"""
    pass

def str_to_num(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """str_to_num, destination_fixed_point, string_1, [use_fixed_point_multiplier]"""
    pass

def str_compare(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """str_compare, destination, string_1, string_2, [case_insensitive]"""
    pass

def str_split(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0) -> None:
    """str_split, destination, string_register, string_1, delimiter, [skip_empty], [max]"""
    pass

def str_sort(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """str_sort, string_register, [count], [case_insensitive], [descending]"""
    pass

def str_store_lower(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_lower, string_register, string_1"""
    pass

def str_store_upper(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_upper, string_register, string_1"""
    pass

def str_store_trim(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """str_store_trim, string_register, string_1, [trim_mode]"""
    pass

def str_store_replace(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """str_store_replace, string_register, string_1, string_2, string_3"""
    pass

def str_store_md5(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_md5, string_register, string_1"""
    pass

def str_store_substring(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """str_store_substring, string_register, string_1, [start], [length]"""
    pass

def str_store_reverse(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_reverse, string_register, string_1"""
    pass

def str_store_join(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """str_store_join, string_register, start_string_register, count, [delimiter]"""
    pass

def str_store_replace_spaces_with_underscores(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_replace_spaces_with_underscores, string_register, string_1"""
    pass

def str_store_replace_underscores_with_spaces(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_replace_underscores_with_spaces, string_register, string_1"""
    pass

def str_store_multiplayer_profile_name(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_multiplayer_profile_name, string_register, profile_no"""
    pass

def str_store_module_setting(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """str_store_module_setting, string_register, setting, section"""
    pass

def str_store_server_password_admin(p0: Param = 0) -> None:
    """str_store_server_password_admin, string_register"""
    pass

def str_store_server_password_private(p0: Param = 0) -> None:
    """str_store_server_password_private, string_register"""
    pass

def str_store_overlay_text(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_overlay_text, string_register, overlay_no"""
    pass

def str_store_player_ip(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_player_ip, string_register, player_no"""
    pass

def str_store_game_variable(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_game_variable, string_register, variable"""
    pass

def str_store_skill_name(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_skill_name, string_register, skill_no"""
    pass

def str_store_float(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """str_store_float, string_register, fp_register, [precision]"""
    pass

def str_sanitize(p0: Param = 0) -> None:
    """str_sanitize, string_register"""
    pass

def str_store_item_id(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_item_id, string_register, item_no"""
    pass

def str_is_integer(p0: Param = 0) -> None:
    """str_is_integer, string_1"""
    pass

def str_store_multiplayer_profile_face_keys(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_multiplayer_profile_face_keys, string_register, profile_no"""
    pass

def str_store_server_password_rcon(p0: Param = 0) -> None:
    """str_store_server_password_rcon, string_register"""
    pass

def str_store_item_mesh_name(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_item_mesh_name, string_register, item_no"""
    pass

def str_regex_match(p0: Param = 0, p1: Param = 0) -> None:
    """str_regex_match, string_1, string_regex"""
    pass

def str_regex_search(p0: Param = 0, p1: Param = 0) -> None:
    """str_regex_search, string_1, string_regex"""
    pass

def str_regex_get_matches(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """str_regex_get_matches, destination, string_register, string_1, string_regex, [max]"""
    pass

def str_store_regex_replace(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """str_store_regex_replace, string_register, string_1, string_regex, string_2"""
    pass

def str_decode_url(p0: Param = 0, p1: Param = 0) -> None:
    """str_decode_url, string_register, string_1"""
    pass

def str_store_skill_desc(p0: Param = 0, p1: Param = 0) -> None:
    """str_store_skill_desc, string_register, skill_no"""
    pass

def options_get_verbose_casualties(p0: Param = 0) -> None:
    """options_get_verbose_casualties, destination"""
    pass

def options_set_verbose_casualties(p0: Param = 0) -> None:
    """options_set_verbose_casualties, value"""
    pass

def options_get_cheat_mode(p0: Param = 0) -> None:
    """options_get_cheat_mode, destination"""
    pass

def options_set_cheat_mode(p0: Param = 0) -> None:
    """options_set_cheat_mode, value"""
    pass

def options_get_realistic_headshots(p0: Param = 0) -> None:
    """options_get_realistic_headshots, destination"""
    pass

def options_set_realistic_headshots(p0: Param = 0) -> None:
    """options_set_realistic_headshots, value"""
    pass

def fld(p0: Param = 0, p1: Param = 0) -> None:
    """fld, fp_register, value_fixed_point"""
    pass

def fld_str(p0: Param = 0, p1: Param = 0) -> None:
    """fld_str, fp_register, string"""
    pass

def fld_pos_x(p0: Param = 0, p1: Param = 0) -> None:
    """fld_pos_x, fp_register, position_register_no"""
    pass

def fld_pos_y(p0: Param = 0, p1: Param = 0) -> None:
    """fld_pos_y, fp_register, position_register_no"""
    pass

def fld_pos_z(p0: Param = 0, p1: Param = 0) -> None:
    """fld_pos_z, fp_register, position_register_no"""
    pass

def fst(p0: Param = 0, p1: Param = 0) -> None:
    """fst, destination_fixed_point, fp_register"""
    pass

def fcpy(p0: Param = 0, p1: Param = 0) -> None:
    """fcpy, fp_register_1, fp_register_2"""
    pass

def feq(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """feq, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def fgt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fgt, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def flt(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """flt, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def fge(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fge, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def fle(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fle, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def fsub(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fsub, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def fmul(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fmul, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def fdiv(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fdiv, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def fmin(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fmin, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def fmax(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fmax, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def fclamp(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0) -> None:
    """fclamp, destination_fp_register, fp_register_1, fp_register_2, fp_register_3"""
    pass

def fsqrt(p0: Param = 0, p1: Param = 0) -> None:
    """fsqrt, destination_fp_register, fp_register"""
    pass

def fabs(p0: Param = 0, p1: Param = 0) -> None:
    """fabs, destination_fp_register, fp_register"""
    pass

def fceil(p0: Param = 0, p1: Param = 0) -> None:
    """fceil, destination_fp_register, fp_register"""
    pass

def ffloor(p0: Param = 0, p1: Param = 0) -> None:
    """ffloor, destination_fp_register, fp_register"""
    pass

def fexp(p0: Param = 0, p1: Param = 0) -> None:
    """fexp, destination_fp_register, fp_register"""
    pass

def fpow(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fpow, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def fln(p0: Param = 0, p1: Param = 0) -> None:
    """fln, destination_fp_register, fp_register"""
    pass

def flog(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """flog, destination_fp_register, fp_register, [base]"""
    pass

def fmod(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fmod, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def fsin(p0: Param = 0, p1: Param = 0) -> None:
    """fsin, destination_fp_register, fp_register"""
    pass

def fcos(p0: Param = 0, p1: Param = 0) -> None:
    """fcos, destination_fp_register, fp_register"""
    pass

def ftan(p0: Param = 0, p1: Param = 0) -> None:
    """ftan, destination_fp_register, fp_register"""
    pass

def fsinh(p0: Param = 0, p1: Param = 0) -> None:
    """fsinh, destination_fp_register, fp_register"""
    pass

def fcosh(p0: Param = 0, p1: Param = 0) -> None:
    """fcosh, destination_fp_register, fp_register"""
    pass

def ftanh(p0: Param = 0, p1: Param = 0) -> None:
    """ftanh, destination_fp_register, fp_register"""
    pass

def fasin(p0: Param = 0, p1: Param = 0) -> None:
    """fasin, destination_fp_register, fp_register"""
    pass

def facos(p0: Param = 0, p1: Param = 0) -> None:
    """facos, destination_fp_register, fp_register"""
    pass

def fatan(p0: Param = 0, p1: Param = 0) -> None:
    """fatan, destination_fp_register, fp_register"""
    pass

def fatan2(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fatan2, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def feval(p0: Param = 0) -> None:
    """feval, expression_string"""
    pass

def fadd(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """fadd, destination_fp_register, fp_register_1, fp_register_2"""
    pass

def scene_set_flags(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_flags, scene_no, flags"""
    pass

def scene_set_water_level(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_water_level, scene_no, water_level_fixed_point"""
    pass

def scene_set_bounds(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """scene_set_bounds, scene_no, min_x_fixed_point, min_y_fixed_point, max_x_fixed_point, max_y_fixed_point"""
    pass

def scene_set_outer_terrain(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_outer_terrain, scene_no, outer_terrain_mesh_name"""
    pass

def scene_set_terrain_seed(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_terrain_seed, scene_no, value"""
    pass

def scene_set_river_seed(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_river_seed, scene_no, value"""
    pass

def scene_set_flora_seed(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_flora_seed, scene_no, value"""
    pass

def scene_set_deep_water(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_deep_water, scene_no, value"""
    pass

def scene_set_place_river(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_place_river, scene_no, value"""
    pass

def scene_set_disable_grass(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_disable_grass, scene_no, value"""
    pass

def scene_set_valley_size(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_valley_size, scene_no, value"""
    pass

def scene_set_hill_height(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_hill_height, scene_no, value"""
    pass

def scene_set_ruggedness(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_ruggedness, scene_no, value"""
    pass

def scene_set_vegetation(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_vegetation, scene_no, value"""
    pass

def scene_set_size(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """scene_set_size, scene_no, x, y"""
    pass

def scene_set_region_type(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_region_type, scene_no, value"""
    pass

def scene_set_region_detail(p0: Param = 0, p1: Param = 0) -> None:
    """scene_set_region_detail, scene_no, value"""
    pass

def edit_mode_get_num_selected_prop_instances(p0: Param = 0) -> None:
    """edit_mode_get_num_selected_prop_instances, destination"""
    pass

def edit_mode_get_selected_prop_instance(p0: Param = 0, p1: Param = 0) -> None:
    """edit_mode_get_selected_prop_instance, destination, index"""
    pass

def edit_mode_select_prop_instance(p0: Param = 0) -> None:
    """edit_mode_select_prop_instance, prop_instance_no"""
    pass

def edit_mode_deselect_prop_instance(p0: Param = 0) -> None:
    """edit_mode_deselect_prop_instance, prop_instance_no"""
    pass

def edit_mode_get_highlighted_prop_instance(p0: Param = 0) -> None:
    """edit_mode_get_highlighted_prop_instance, destination"""
    pass

def edit_mode_set_highlighted_prop_instance(p0: Param = 0) -> None:
    """edit_mode_set_highlighted_prop_instance, [prop_instance_no]"""
    pass

def edit_mode_set_enabled(p0: Param = 0) -> None:
    """edit_mode_set_enabled, value"""
    pass

def update_material(p0: Param = 0, p1: Param = 0) -> None:
    """update_material, material_name, new_material_name"""
    pass

def menu_create_new(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0) -> None:
    """menu_create_new, destination, text, [mesh_name], [flags], [script_no], [script_param]"""
    pass

def menu_add_item(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0) -> None:
    """menu_add_item, menu_no, text, [conditions_script_no], [consequences_script_no], [script_param]"""
    pass

def menu_clear_items(p0: Param = 0) -> None:
    """menu_clear_items, menu_no"""
    pass

def menu_clear_generated() -> None:
    """menu_clear_generated"""
    pass

def overlay_get_val(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_get_val, destination, overlay_no"""
    pass

def presentation_activate(p0: Param = 0) -> None:
    """presentation_activate, presentation_no"""
    pass

def overlay_button_set_type(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """overlay_button_set_type, overlay_no, toggle_or_not, deselectable_or_not"""
    pass

def overlay_get_scroll_pos(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_get_scroll_pos, destination_fixed_point, overlay_no"""
    pass

def overlay_set_scroll_pos(p0: Param = 0, p1: Param = 0) -> None:
    """overlay_set_scroll_pos, overlay_no, value_fixed_point"""
    pass

def array_create(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0, p15: Param = 0) -> None:
    """array_create, destination, type_id, Dim 0, [Dim 1], [Dim 2], [Dim 3], [Dim 4], [Dim 5], [Dim 6], [Dim 7], [Dim 8], [Dim 9], [Dim 10], [Dim 11], [Dim 12], [Dim 13]"""
    pass

def array_free(p0: Param = 0) -> None:
    """array_free, arrayID"""
    pass

def array_copy(p0: Param = 0, p1: Param = 0) -> None:
    """array_copy, destination, source arrayID"""
    pass

def array_save_file(p0: Param = 0, p1: Param = 0) -> None:
    """array_save_file, arrayID, file"""
    pass

def array_load_file(p0: Param = 0, p1: Param = 0) -> None:
    """array_load_file, destination, file"""
    pass

def array_delete_file(p0: Param = 0) -> None:
    """array_delete_file, file"""
    pass

def array_set_val(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0, p15: Param = 0) -> None:
    """array_set_val, arrayID, value, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    pass

def array_set_val_all(p0: Param = 0, p1: Param = 0) -> None:
    """array_set_val_all, arrayID, value"""
    pass

def array_get_val(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0, p15: Param = 0) -> None:
    """array_get_val, destination, arrayID, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    pass

def array_push(p0: Param = 0, p1: Param = 0) -> None:
    """array_push, destination arrayID, source"""
    pass

def array_pop(p0: Param = 0, p1: Param = 0) -> None:
    """array_pop, destination, arrayID"""
    pass

def array_resize_dim(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """array_resize_dim, arrayID, dimIndex, size"""
    pass

def array_get_dim_size(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """array_get_dim_size, destination, arrayID, dimIndex"""
    pass

def array_get_dim_count(p0: Param = 0, p1: Param = 0) -> None:
    """array_get_dim_count, destination, arrayID"""
    pass

def array_get_type_id(p0: Param = 0, p1: Param = 0) -> None:
    """array_get_type_id, destination, arrayID"""
    pass

def array_sort(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0) -> None:
    """array_sort, arrayID, sortMode, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    pass

def array_sort_custom(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0) -> None:
    """array_sort_custom, arrayID, cmpScript, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    pass

def array_eq(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0, p15: Param = 0) -> None:
    """array_eq, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    pass

def array_neq(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0, p15: Param = 0) -> None:
    """array_neq, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    pass

def array_gt(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0, p15: Param = 0) -> None:
    """array_gt, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    pass

def array_ge(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0, p15: Param = 0) -> None:
    """array_ge, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    pass

def array_lt(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0, p15: Param = 0) -> None:
    """array_lt, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    pass

def array_le(p0: Param = 0, p1: Param = 0, p2: Param = 0, p3: Param = 0, p4: Param = 0, p5: Param = 0, p6: Param = 0, p7: Param = 0, p8: Param = 0, p9: Param = 0, p10: Param = 0, p11: Param = 0, p12: Param = 0, p13: Param = 0, p14: Param = 0, p15: Param = 0) -> None:
    """array_le, arrayID, value_1, Index 0, [Index 1], [Index 2], [Index 3], [Index 4], [Index 5], [Index 6], [Index 7], [Index 8], [Index 9], [Index 10], [Index 11], [Index 12], [Index 13]"""
    pass

def lua_get_top(p0: Param = 0) -> None:
    """lua_get_top, destination"""
    pass

def lua_set_top(p0: Param = 0) -> None:
    """lua_set_top, index"""
    pass

def lua_insert(p0: Param = 0) -> None:
    """lua_insert, index"""
    pass

def lua_remove(p0: Param = 0) -> None:
    """lua_remove, index"""
    pass

def lua_pop(p0: Param = 0) -> None:
    """lua_pop, value"""
    pass

def lua_to_int(p0: Param = 0, p1: Param = 0) -> None:
    """lua_to_int, destination, index"""
    pass

def lua_to_str(p0: Param = 0, p1: Param = 0) -> None:
    """lua_to_str, string_register, index"""
    pass

def lua_to_pos(p0: Param = 0, p1: Param = 0) -> None:
    """lua_to_pos, pos_register, index"""
    pass

def lua_push_int(p0: Param = 0) -> None:
    """lua_push_int, value"""
    pass

def lua_push_str(p0: Param = 0) -> None:
    """lua_push_str, string_1"""
    pass

def lua_push_pos(p0: Param = 0) -> None:
    """lua_push_pos, pos_register"""
    pass

def lua_get_type(p0: Param = 0) -> None:
    """lua_get_type, destination"""
    pass

def lua_call(p0: Param = 0, p1: Param = 0) -> None:
    """lua_call, func_name, num_args"""
    pass

def lua_triggerCallback(p0: Param = 0, p1: Param = 0, p2: Param = 0) -> None:
    """lua_triggerCallback, reference, triggerPart, [context]"""
    pass

def skin_set_blood_color(p0: Param = 0, p1: Param = 0) -> None:
    """skin_set_blood_color, skin_no, color"""
    pass
