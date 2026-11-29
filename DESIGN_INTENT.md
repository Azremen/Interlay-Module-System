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

## Intent versus implementation

This is a record of product intent, not proof that every related feature is
complete. Check code and tests for current support. Temporary restrictions,
scaffolding, and bugs do not become design decisions merely because they exist.
For example, the current restriction on sparse numeric reservations beyond a
table's entry count is an implementation limitation, not a confirmed preference.

Implementation details belong in [AI Module System Guide](AI_MODULE_SYSTEM_GUIDE.md),
[Decompiled Scripts Guide](DECOMPILED_SCRIPTS_GUIDE.md), and [Texts Guide](TEXTS_GUIDE.md).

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
