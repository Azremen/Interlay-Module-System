# Format coverage

The current PK input snapshot has 32 TXT files: 16 supported and 16 remaining.
Supported means TXT → IR0 → Python → IR0 → TXT data reconstruction. No new
TXT format was added during reintegration. This inventory follows `src/catalog.py`.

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
| `variables.txt` | `variables.json` | `src/variables.py` | Optional name sidecar |
| `dialog_states.txt` | `dialogues.json` | `src/dialogues/` | Optional name sidecar |

## Remaining

These groups organize later work; no placeholder codec is treated as support.

| Group | TXT | Status |
| --- | --- | --- |
| Simple tables | `factions.txt` | Not implemented |
| Simple tables | `quests.txt` | Not implemented |
| Simple tables | `skills.txt` | Not implemented |
| Simple tables | `info_pages.txt` | Not implemented |
| Simple tables | `meshes.txt` | Not implemented |
| Simple tables | `music.txt` | Not implemented |
| Linked tables | `sounds.txt` | Not implemented |
| Linked tables | `party_templates.txt` | Not implemented |
| Linked tables | `parties.txt` | Not implemented |
| Linked tables | `scenes.txt` | Not implemented |
| Larger structures | `actions.txt` | Not implemented |
| Larger structures | `particle_systems.txt` | Not implemented |
| Larger structures | `skins.txt` | Not implemented |
| Larger structures | `postfx.txt` | Not implemented |
| Separate formats | `map.txt` | Not implemented |
| Separate formats | `game_variables.txt` | Not implemented |

## Verification

- Generic fixtures cover all nine entity formats together and fresh source builds.
- PK reconstruction checks sixteen outputs and preserves the original inputs.
- The three isolated example projects must continue to build.
- Game runtime behavior has not been tested.
