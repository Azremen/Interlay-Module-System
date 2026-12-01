# Interlay AI Module System Guide

This guide is the ground truth for AI agents working in this repository.
Use it to avoid inventing APIs, file formats, or behaviors that do not exist.
Read [Design Intent](DESIGN_INTENT.md) before proposing architectural changes;
it records owner-confirmed choices that can otherwise look like defects.

## Scope

Canonical project data remains IR0. Internal models are separated under `src/ir0/`;
this reorganization does not migrate JSON schemas or introduce a new IR version.
See [Pipeline architecture](docs/architecture/PIPELINE.md) and
[Adding a format](docs/ADDING_A_FORMAT.md) before extending the toolchain.

`game_variables.txt` is outside module-system scope.

Implemented scope (all 31 in-scope PK and Native TXT files):
1. Script opcodes and params
2. Text resources (`strings.txt` + `quick_strings.txt`)
3. Standalone simple/full triggers and reusable embedded-trigger block machinery
4. Mission templates: metadata, spawn records, exact-shared trigger classes, and full round trips
5. Presentations: metadata, exact-shared event handlers, symbolic references, and full round trips
6. Optional global-name metadata (`variables.txt`), stable reservations, and `g.name` source aliases
7. Scene props: original fields/flags, simple handlers, macros, alphabetical source grouping, and full round trips
8. Generic troopsfile version 2 records, preserved numeric IDs, typed references, and alphabetical source files
9. Items, map icons, tableaus, menus/options, and dialogue lines; SDK headers, alphabetical grouping, optional state names
10. Sounds: explicitly declared file and event tables, independent IDs/flags, shared references without deduplication
11. Actions/animations: explicit sequence classes, ordered action groups, pinned engine IDs, SDK helpers, and full round trips
12. Quests, info pages, meshes, postfx, party templates, and music; typed links, six-slot stack records, raw continuation masks, and full round trips
13. Factions and skills; exact directed relation matrices, SDK-style symmetric authoring, named troop faction/skill references
14. Parties, scenes, particles, and skins; ordered linked/nested data and preserved raw fields
15. World-map geometry; a separate document declaration with vertices and polygon faces, no entity ID or tag

Native compatibility: preserve legacy bytes through `project/text.py` lossless
TXT I/O. Repeated localization keys require distinct pinned numeric IDs and must
not become ambiguous named references. Item TXT identifiers may repeat; unique
logical names plus optional `Item.identifier` preserve every numeric row. The
opcode database/runtime include legacy `jump_to_scene` (1910).

## Source Of Truth Files

- Format inventory and explicit handlers: `src/catalog.py`
- Project coordinators: `src/decompiler/module.py`, `src/compiler/source.py`,
  `src/transpiler/module.py`, `src/compiler/module.py`
- Every entity format has its own corresponding file in `compiler/`,
  `decompiler/`, and `transpiler/`; no combined record codec or adapter layer.
- Shared operation machinery: each stage's `operations.py`; shared trigger
  machinery: each stage's `trigger_blocks.py`
- IR: `src/ir0/operations.py`, `documents.py`, `texts.py`, `allocation.py`,
  and `variables.py`. Package-level exports and JSON shapes are stable.
- Project services: `src/project/loading.py`, `symbols.py`, `io.py`, and `paths.py`
- Runtime/source APIs: `src/interlay/`; it must remain usable without `src/`.
- Shared source layout/publication: `src/transpiler/files.py`, `entities.py`,
  `text_declarations.py`, `trigger_tables.py`, and `owners.py`
- Text tables and optional sidecars have explicit `strings.py`, `quick_strings.py`,
  `variables.py`, and `dialog_states.py` stage modules. Shared IR is unchanged.
- Format tests: `tests/formats/`; complete-project and GUI/service tests:
  `tests/integration/`. Run `python -m unittest discover -s tests -q`.
- Factions through map geometry: [World tables](docs/formats/WORLD_TABLES_GUIDE.md).
- Support/backlog inventory: [Format coverage](docs/FORMAT_COVERAGE.md).

If docs and code disagree, trust code.

String-register and WSE2 float-register operands use plain numeric slot indices,
for example `str_store_string(0, "Hello")` and `fadd(0, 1, 2)`. There are no
`s0` or `fp0` constants or dedicated string/float register managers. `reg.r0`
encodes an integer-register reference and is not a string/float slot alias.

## IR Models (Current)

- `ModuleDocument`: generic module document (`kind`, `source_file`, `version`, `records`, `metadata`)
- `ScriptsDocument`: typed scripts document
- `TextResourcesDocument`: typed text document
- `Operation`, `Param`: shared opcode primitives
- `TriggerDefinition`: simple/full shape, timing/event fields, and separate blocks

Legacy aliases currently exist:
- `Script = ScriptDefinition`
- `ScriptsFile = ScriptsDocument`

Do not create new parallel IR classes unless explicitly requested.

## Text System Rules (Critical)

Text behavior is defined by `TextResourcesDocument`.
The complete source and IR contract is in [Texts Guide](docs/formats/TEXTS_GUIDE.md).

### Entry Fields And Source Compilation

- `TextEntry.id` is a numeric table position, resolved during compilation.
- `localization` is an unprefixed textual key; `value` is display text.
- `kind` is `string` or `quick_string`; their numeric spaces are independent.
- `String(value=..., id=..., localization=...)` and `QuickString(...)` share this
  API. Numeric IDs and localization may both be omitted.
- Generated localization starts at twenty characters and extends on collision,
  matching PK's quick-string algorithm. Explicit/imported keys are unchanged.
- Both text tables and scripts use `allocate_slots` for vacant positions.
- Python compilation updates `scripts.json` and sibling `texts.json`, without
  exporting TXT. `src.compiler.module` performs the separate export step.
- Generated declarations use alphabetical `src/texts/strings_*.py` and
  `quick_strings_*.py` groups. Import defining modules directly; compatibility
  re-export modules are not generated. The scripts initializer is an empty package marker.
  User subgroups are allowed. All declarations, including unused ones, compile.
- Plain Python string operation arguments automatically register quick text.

### Merge Mode

`merge_quick_strings=True`:
- quick strings are merged into the same text entry set
- quick-origin localized key is bare `!`
- module token emission for merged quick text is `{=!}...`

`merge_quick_strings=False`:
- quick-origin entries emit as id tokens (`qstr_*`) on module output

### Localized Input Parsing

Handled by `resolve_localized_text(raw)`:
- `{=my_id}Text` -> create/reuse string ID
- `{=!anything}Text` -> temporary literal (not canonical string ID)
- `Text` (no `{=}`) -> temporary literal

### Collision Behavior

For `{=id}` with different values:
- first: `str_id`
- next conflicting value: `str_id_1`, `str_id_2`, ...
- warning appended to `TextResourcesDocument.warnings`

### Module Token Emission

Use `to_module_text_token(entry_id)`:
- normal IR id (`example`) -> `str_example`
- quick IR id (`!example`) in split mode -> `qstr_example`
- quick IR id (`!example`) in merged mode -> `{=!}...`

### IR Text ID Normalization

- `str_foo` becomes `localization="foo"`, `kind="string"`.
- `qstr_bar` becomes `localization="bar"`, `kind="quick_string"`.
- Symbolic operation parameters retain reference keys `foo` / `!bar`; these are
  distinct from the entry's numeric `id`. Localization fields have no `!` marker.
- Old textual entry IDs migrate while preserving numeric positions.
- IR values use spaces/newlines; TXT encodes them as underscores and `^`.

Do not handcraft this mapping in new code. Reuse the method.

## AI Coding Rules

See [Operation-bearing Records Guide](docs/formats/ENTITY_FORMATS_GUIDE.md) for items,
icons, tableaus, menus, and dialogues. All use class discovery and alphabetical
groups with explicit numeric IDs. Items/icons have simple-trigger attachments;
tableaus have `run`; menus have entry `run` plus ordered `MenuOption` blocks;
dialogues have conditions and consequences. Reuse the common recorder/parser/
encoder/renderer. Preserve resource-name fields, item stats and mesh modifiers,
menu-option order, packed speakers, dialogue localization keys, and state IDs.
SDK headers must not import project modules or a modified project common header.
Dialogue-state names are optional metadata, not a required module profile.

Standalone trigger source is class-discovered under `src/triggers/`; no package
attachment lists or re-export initializer are generated. `SimpleTrigger` and
`Trigger` classes enter independent tables. Optional numeric `id` values preserve
positions; source files are grouped alphabetically around 200 classes. Imported
aliases do not duplicate records. Embedded owner handlers are not standalone
rows and retain explicit ordered attachments. See [Triggers Guide](docs/formats/TRIGGERS_GUIDE.md).

Keep decompilation module-independent. Preserve generic format fields and IDs;
do not classify records from their names or introduce module-specific rules.
See [Troops Guide](docs/formats/TROOPS_GUIDE.md). Troop files are grouped alphabetically while
numeric IDs preserve table order. Runtime troop slots are ordinary operation
arguments, not initial values in `troops.txt`. Keep inventory positions/modifiers,
packed skill words, faces, and upgrade references intact.

See [Scene Props Guide](docs/formats/SCENE_PROPS_GUIDE.md) for `SceneProp` owners. Keep mesh
and physics fields as resource-name strings; they are not `meshes.txt` references
or quick strings. Triggered props get individual files; props without triggers
are grouped alphabetically around 200 classes, keeping initial-letter groups
together where practical. IDs preserve original table order. Exact shared
handlers stay in `scene_props/common_triggers.py`. Authored macros may return
`SimpleTrigger` instances with callbacks; generated source uses explicit classes.

See [Variables Guide](docs/formats/VARIABLES_GUIDE.md) for project-wide globals. Use `g.game_type`
for a recovered source alias, preserving original name `g_game_type` and its
numeric slot in the central table. `variables.txt` is optional on import;
unknown slots remain `g.global_N`. Do not allocate named globals per script or
process. New names append after existing numeric reservations. Generated
`src/variables.py` declarations are discovered automatically, including unused
reservations. Canonical `variables.json` participates in validated compilation.

Mission-template details are in [Mission Templates Guide](docs/formats/MISSION_TEMPLATES_GUIDE.md).
Mission triggers stay in `src/mission_templates/`, including the shared
`common_triggers.py`; `src/triggers/` represents only the standalone trigger
tables. Source owners use `MissionTemplate` classes and named `SpawnRecord`
values. Numeric IDs and names are separate. The decompiler shares only exact
payloads and preserves ordered attachments; macro inference belongs to source AI.

Presentation details are in [Presentations Guide](docs/formats/PRESENTATIONS_GUIDE.md).
Presentation handlers stay in `src/presentations/`, including their own
`common_triggers.py`. Owners use `Presentation` with `flags`, `background_mesh`,
and ordered `SimpleTrigger` attachments. Background mesh metadata exports an
untagged index; operation references to presentations use their tagged IDs.
Both owner formats discover symbols before recording any script or trigger body.

See [Triggers Guide](docs/formats/TRIGGERS_GUIDE.md) before extending embedded code. Scripts
and triggers share `OperationBlock`, `OperationRecorder`, operation parsing,
encoding, and source rendering. Do not introduce a second opcode implementation.
Trigger classes do not enter the global scripts table. Preserve ordered
attachments, repeated events, conditions-only records, and both block boundaries.
Python return values from conditions are not game predicates. Static agent/code
analysis is a future feature, not current validation.

- Reuse existing dataclasses/methods before adding new ones.
- Keep transformations deterministic and reversible where possible.
- Preserve header/version/count checks in decompilers.
- For parser extensions, implement one module file at a time.
- Add explicit validation errors instead of silent fallback.
- Generated scripts use file `<script_id>.py` and class `script_<script_id>`.
  Generated imports refer directly to that class without a `script_ref_` alias.
- Compilation discovers all concrete `interlay.script.Script` subclasses defined
  in source modules, including multiple classes in one file and nested packages.
  Imported classes and aliases are not compiled again. Helper files are allowed.
- Script IDs come from class names with the initial `script_` removed. Classes
  without that prefix use their class name. Existing `ScriptImpl` projects remain
  readable using the defining module's filename as their script ID.
- Decompilation emits numeric `ID` values to preserve original positions. Missing
  IDs or `ID = -1` are allocated into vacant positions in alphabetical script-ID
  order. Requested IDs must be unique and within the current script count; sparse
  reservations beyond that count are not implemented yet.
- Script class references record typed script parameters (tag 13); bare integer
  call targets remain literals. Symbolic script IDs also emit tag 13.
- `else_try` branches can belong to loops as well as `try_begin` blocks.
- Python `if` and `for` execute at compile time as macros that generate operations.
  Use Interlay block helpers for conditions and loops that execute in Warband.
- Python compilation fails without changing existing IR if imports or recording
  fail, IDs conflict, script symbols are duplicated, no scripts are found, or an
  unknown opcode is recorded. Successful compilation atomically replaces the
  requested project IR and preserves its existing file-format version.

## AI Anti-Hallucination Rules

- Do not assume a module parser exists unless file is present in `src/decompiler/`.
- Do not claim round-trip support for module types not yet implemented.
- Do not invent CLI flags. If adding one, implement and document it.
- Do not reinterpret `!` semantics:
  - `!` means temp/ignore-localization-key behavior in merged text flow.

## Current Decompile CLI

```powershell
python -m src.decompiler.module <module_root> <output_ir0_dir>
python -m src.decompiler.module <module_root> <output_ir0_dir> --keep-quick-strings
```

```powershell
# Compile Python scripts and texts into canonical IR
python -m src.compiler.scripts_py <project>/src/scripts <project>/ir0/scripts.json

# Export scripts, texts, and any standalone trigger tables from IR
python -m src.compiler.module <project>/ir0 <project>/output
```

## Recommended Workflow For New Module Parsers

1. Add typed IR structures only if needed.
2. Add parser in `src/decompiler/<module>.py`.
3. Validate header + count + record parsing.
4. Store raw/typed records in `ModuleDocument`.
5. Add focused docs update in this guide.

## Definition Of Done For AI Changes

- Code compiles (`python -m compileall ...`)
- Behavior is tested on real module data where possible
- New behavior is reflected in this guide
- No claims beyond implemented scope

