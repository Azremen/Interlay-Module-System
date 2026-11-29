# Design intent

A short record of choices the project owner has confirmed. Some features may
look unusual because they serve these choices. Read this before proposing
architectural cleanup; distinguish an implementation bug from a deliberate
contract. This document can grow as more intent is explained.

## Confirmed decisions

| Area | Intended behavior and reason |
| --- | --- |
| AI-centric source | Source is primarily written and maintained with AI. Predictable, explicit structures matter; verbosity alone is not a reason to redesign them. |
| Canonical project IR | Successful source compilation updates the project's existing IR. Replacing that IR is intentional. Original imported TXT files provide a separate comparison point. |
| Compilation and export | Python compiles to IR. Exporting IR to game TXT files is a separate step, even when a build command runs both. |
| Python as a macro language | Python `if` and `for` run during compilation to generate Warband operations. Game-time conditions and loops use explicit Interlay operations/block helpers. Ordinary Python control flow is not intended to become game control flow automatically. |
| Script definitions | Generated classes are named `script_<name>`, without `_ref` aliases or generic `ScriptImpl` names. Compile concrete `Script` subclasses defined in source modules. |
| File organization | One file per script is a decompiler default. Users may put multiple scripts in one file and group text declarations into files or packages. Imported definitions should not compile twice. |
| Imports | Explicit imports are acceptable, including extensive imports. Simplify repetitive naming where useful; do not assume AI requires imports to be hidden or removed. |
| Numeric IDs | Decompilation records original numeric positions for reconstruction and possible external/server use. Users may omit IDs and let allocation fill vacant slots. Numeric IDs are not the source definition's identity. |
| Text fields | Strings and quick strings both have `id` (numeric position), `localization` (textual key), and `value` (display text). IDs and localization keys may be omitted. Each text table has its own numeric ID space. |
| Localization meaning | Here, localization identifies the token written beside a value in the TXT table. Preserve original decompiled keys. This field does not itself implement language translation. |
| TXT prefixes | Users provide localization keys without `str_` or `qstr_`; export adds the appropriate prefix. |
| Quick strings | A declared `QuickString` registers an entry that code can reference, just like a `String`. Decompilation emits declarations to preserve identity. Newly authored inline text can generate quick strings automatically. |
| Generated localization | Use PK's twenty-character initial cutoff, then extend or append numbers to resolve collisions. It is not a word count or hard maximum. Explicit/decompiled keys bypass generation. |
| Generated comments | Omit redundant `Script: ...` module/class docstrings; the named class already identifies the script. |
| Trigger coherence | `SimpleTrigger.run()` and `Trigger.conditions()` / `run()` use the same underlying operation machinery as scripts, including Python macros. Preserve separate blocks and their timing/event context so future code analyzers can inspect them consistently. |
| Trigger-owning records | Owners such as `class multiplayer_bt(MissionTemplate)` explicitly reference reusable trigger classes through an ordered `triggers = [...]` list. Presentations should use the same source pattern. |
| Decompiled trigger sharing | For both mission templates and presentations, identify exact shared trigger payloads and emit common classes in that format's own `common_triggers.py`, imported by owner files. Keep unique classes local and preserve every ordered attachment. Similar-but-different payloads remain separate. |
| Decompiled versus authored code | Decompiled triggers use class methods. Authored source may use outside callbacks and macros. Generalizing similar payloads into macros is work for the source AI, not the decompiler. |
| Trigger folders | `src/triggers/` represents the standalone simple/full trigger tables. Mission triggers stay under `src/mission_templates/`; presentation triggers belong under `src/presentations/`. |
| Global source syntax | Prefer named attributes such as `g.game_type`. A source alias may omit an imported `g_` prefix while the original name and numeric slot remain preserved centrally. Unknown slots retain `g.global_N`; brackets are not required for generated globals. |
| Optional global names | `variables.txt` supplies optional decompilation names. Its absence must not prevent decompilation. Original numeric slots remain meaningful independently of supplied names. |
| Scene-prop source | Keep the original identifier, flags/helpers, mesh name, physics name, and simple-trigger list through `SceneProp` fields. Authored macros may return configured trigger instances without generating Python classes. |
| Scene-prop files | Props with triggers get individual files. Group props without triggers alphabetically, keeping initial-letter groups together near a soft target of 200 classes; split oversized letter groups. Numeric IDs preserve the game table's order. |
| Module-independent decompilation | Do not introduce module-specific rules or infer special record roles from names. Existing modules are reconstruction fixtures, not semantic decompiler profiles. Preserve format data and numeric identities generically. |
| Alphabetical troop/text source | Apply the same approximate-200, initial-letter grouping to troops and separately to each text table. Sort troop identifiers and text localization keys for source readability; retain numeric IDs for export order. |
| Direct source imports | Generate imports from defining modules. Do not add compatibility re-export files or package aggregators. |
| Standalone trigger discovery | Collect concrete classes in `src/triggers/`, using inheritance to select the simple or full table. Use independent optional numeric IDs for ordering and alphabetical source groups near 200 classes. No standalone declaration lists are needed; embedded owner attachment lists remain explicit. |
| Other operation-bearing records | Items, map icons, tableaus, menus, and dialogues use the same alphabetical grouping and shared operation machinery. Provide the corresponding SDK constants/helpers without depending on any module's project constants. |
| Uniform record pipeline | Troops and similar entity formats belong in the shared record system. Keep a dedicated file per format in each pipeline stage. Share operations, IDs, linking, and project routing through small services and a declarative catalog; preserve established source layouts. |

| Sounds | Declare audio files explicitly as `SoundFile` classes and game-addressable events as `Sound` classes. Preserve separate file/event IDs and flags; never merge declarations by filename or contents. Events reference declared files. |
| Module-system scope | `game_variables.txt` is an independent configuration file, outside this toolchain's module-system coverage and backlog. |

| Actions and animation groups | Use explicit `Animation` sequence classes and `Action` groups with ordered references. Only action groups have numeric engine IDs; retain every sequence occurrence without deduplication. Preserve SDK flags and packed values without module-specific aliases. |

## Intent versus implementation

This is a record of product intent, not proof that every related feature is
complete. Check code and tests for current support. Temporary restrictions,
scaffolding, and bugs do not become design decisions merely because they exist.
For example, the current restriction on sparse numeric reservations beyond a
table's entry count is an implementation limitation, not a confirmed preference.

Implementation details belong in [AI Module System Guide](AI_MODULE_SYSTEM_GUIDE.md),
[Decompiled Scripts Guide](docs/source/DECOMPILED_SCRIPTS_GUIDE.md), and [Texts Guide](docs/formats/TEXTS_GUIDE.md).
The implemented owner APIs are documented in [Mission Templates Guide](docs/formats/MISSION_TEMPLATES_GUIDE.md)
and [Presentations Guide](docs/formats/PRESENTATIONS_GUIDE.md). The architecture and rationale
are described in [Trigger Owners Design](docs/architecture/TRIGGER_OWNERS_DESIGN.md).

## Future additions

Add owner-confirmed explanations here, then fold settled entries into the table.
Keep proposed ideas clearly marked until confirmed.

Future idea, not implemented: shared static analysis for variable initialization,
agent identity/validity, and event-supplied values across scripts and triggers.

```text
Observation: What looks unusual?
Intent: What behavior is deliberate?
Reason: Why is it useful? Leave unspecified if not explained.
Status: Confirmed / proposed; note any implementation gap separately.
```
