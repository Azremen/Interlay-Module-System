# Format coverage

The PK input snapshot contains 32 TXT files. Module-system scope covers 31:
**18 supported**, **13 remaining**, and one independent configuration file outside scope.
Supported means TXT → IR0 → Python → IR0 → TXT data reconstruction.
The inventory follows `src/catalog.py`.

## Supported

| TXT | Canonical IR | Source package | Notes |
| --- | --- | --- | --- |
| `scripts.txt` | `scripts.json` | `src/scripts/` | Implemented |
| `strings.txt` | `texts.json` | `src/texts/` | Implemented |
| `quick_strings.txt` | `texts.json` | `src/texts/` | Implemented |
| `simple_triggers.txt` | `simple_triggers.json` | `src/triggers/` | Implemented |
| `triggers.txt` | `triggers.json` | `src/triggers/` | Implemented |
| `mission_templates.txt` | `mission_templates.json` | `src/mission_templates/` | Implemented |
| `presentations.txt` | `presentations.json` | `src/presentations/` | Implemented |
| `scene_props.txt` | `scene_props.json` | `src/scene_props/` | Implemented |
| `troops.txt` | `troops.json` | `src/troops/` | Implemented |
| `item_kinds1.txt` | `items.json` | `src/items/` | Implemented |
| `map_icons.txt` | `map_icons.json` | `src/map_icons/` | Implemented; nonempty synthetic fixtures cover the empty PK table |
| `tableau_materials.txt` | `tableau_materials.json` | `src/tableau_materials/` | Implemented |
| `menus.txt` | `menus.json` | `src/menus/` | Implemented; nonempty synthetic fixtures cover the empty PK table |
| `conversation.txt` | `dialogues.json` | `src/dialogues/` | Implemented; nonempty synthetic fixtures cover the empty PK table |
| `actions.txt` | `animations.json` | `src/animations/` | Implemented; explicit action groups and sequence definitions |
| `sounds.txt` | `sounds.json` | `src/sounds/` | Implemented; explicit file and event tables, no deduplication |
| `variables.txt` | `variables.json` | `src/variables.py` | Optional name sidecar |
| `dialog_states.txt` | `dialogues.json` | `src/dialogues/` | Optional name sidecar |

## Remaining

| Group | TXT | Status |
| --- | --- | --- |
| Simple tables | `factions.txt` | Not implemented |
| Simple tables | `quests.txt` | Not implemented |
| Simple tables | `skills.txt` | Not implemented |
| Simple tables | `info_pages.txt` | Not implemented |
| Simple tables | `meshes.txt` | Not implemented |
| Simple tables | `music.txt` | Not implemented |
| Linked tables | `party_templates.txt` | Not implemented |
| Linked tables | `parties.txt` | Not implemented |
| Linked tables | `scenes.txt` | Not implemented |
| Larger structures | `particle_systems.txt` | Not implemented |
| Larger structures | `skins.txt` | Not implemented |
| Larger structures | `postfx.txt` | Not implemented |
| Separate formats | `map.txt` | Not implemented |

## Outside scope

`game_variables.txt` is an independent configuration file, not module-system
source. It is not imported, compiled, exported, or counted in the backlog.

## Verification

- Generic fixtures cover all eleven entity formats together and fresh source builds.
- PK reconstruction checks eighteen outputs and preserves original inputs.
- Sound-specific fixtures preserve both tables and explicit declaration identity.
- Example projects must continue to build. Game runtime behavior has not been tested.
