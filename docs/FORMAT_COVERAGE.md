# Format coverage

The PK input snapshot contains 32 TXT files: **31 supported**, **0 remaining**,
and one independent configuration file outside scope. Supported means
TXT → IR0 → Python → IR0 → TXT reconstruction. The inventory follows `src/catalog.py`.

Latest completed batch: factions, skills, parties, scenes, particle systems,
skins, and world-map geometry. See the [source guide](formats/WORLD_TABLES_GUIDE.md).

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
| `map_icons.txt` | `map_icons.json` | `src/map_icons/` | Implemented; nonempty generic fixtures cover the empty PK table |
| `tableau_materials.txt` | `tableau_materials.json` | `src/tableau_materials/` | Implemented |
| `menus.txt` | `menus.json` | `src/menus/` | Implemented; nonempty generic fixtures cover the empty PK table |
| `conversation.txt` | `dialogues.json` | `src/dialogues/` | Implemented; nonempty generic fixtures cover the empty PK table |
| `sounds.txt` | `sounds.json` | `src/sounds/` | Explicit files and events; no deduplication |
| `actions.txt` | `animations.json` | `src/animations/` | Declared sequences and action groups |
| `quests.txt` | `quests.json` | `src/quests/` | Implemented; nonempty generic fixtures cover the empty PK table |
| `info_pages.txt` | `info_pages.json` | `src/info_pages/` | Implemented; nonempty generic fixtures cover the empty PK table |
| `meshes.txt` | `meshes.json` | `src/meshes/` | Implemented |
| `postfx.txt` | `postfx.json` | `src/postfx/` | Implemented |
| `party_templates.txt` | `party_templates.json` | `src/party_templates/` | Implemented |
| `music.txt` | `music.json` | `src/music/` | Implemented |
| `factions.txt` | `factions.json` | `src/factions/` | Symmetric authoring and exact directed matrix rows |
| `skills.txt` | `skills.json` | `src/skills/` | Stable engine positions; named troop skill packing |
| `parties.txt` | `parties.json` | `src/parties/` | Typed links, member stacks, and serialized state copies |
| `scenes.txt` | `scenes.json` | `src/scenes/` | Metadata, passages, and chest references; external SceneObj assets |
| `particle_systems.txt` | `particle_systems.json` | `src/particle_systems/` | Paired keys, emission vectors, and numeric fidelity |
| `skins.txt` | `skins.json` | `src/skins/` | Nested resources, voices, face keys, and constraints |
| `map.txt` | `map.json` | `src/map/` | Separate geometry document; ordered vertices and polygon faces |
| `variables.txt` | `variables.json` | `src/variables.py` | Optional name sidecar |
| `dialog_states.txt` | `dialogues.json` | `src/dialogues/` | Optional name sidecar |

## Remaining

No TXT formats remain in the agreed module-system scope.

## Outside scope

`game_variables.txt` is an independent configuration file. It is not imported,
compiled, exported, or counted as unfinished work. SceneObj binaries and other
referenced game assets remain external to these TXT reconstruction pipelines.
Native also includes `tag_uses.txt` and `variable_uses.txt` build-use diagnostics;
the Native example preserves those as snapshot-only inputs.

## Verification

- Generic fixtures cover all 23 entity formats and the geometry document together.
- PK reconstruction preserves every token across all 31 supported TXT outputs, including fresh source builds.
- Native reconstruction preserves all 920,229 byte tokens across the same 31 outputs, including a fresh source build.
- Native regressions cover legacy bytes, repeated localization/item identifiers, and `jump_to_scene`.
- Module-independent regressions cover repeated scene identifiers with passage references, and
  uncataloged opcodes preserved numerically through `op_<code>` source names.
- All 92 tests pass; nonempty fixtures cover empty PK tables and invalid-build recovery.
- Grouped generated files consolidate module-level imports.
- All three isolated examples rebuild. Gameplay has not been tested.
