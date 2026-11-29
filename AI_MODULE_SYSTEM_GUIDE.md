# Interlay AI Module System Guide

This guide is the ground truth for AI agents working in this repository.
Use it to avoid inventing APIs, file formats, or behaviors that do not exist.
Read [Design Intent](DESIGN_INTENT.md) before proposing architectural changes;
it records owner-confirmed choices that can otherwise look like defects.

## Scope

Interlay is moving from script-only IR to module-aware IR:
- Old naming: `IR0` / `ScriptsFile`
- Current foundation: `IR1` style in `src/ir0/__init__.py`

Current implemented focus:
1. Script opcodes and params
2. Text resources (`strings.txt` + `quick_strings.txt`)
3. Standalone simple/full triggers and reusable embedded-trigger block machinery

## Source Of Truth Files

- IR models and text behavior: `src/ir0/__init__.py`
- Scripts decompiler: `src/decompiler/scripts.py`
- Texts decompiler: `src/decompiler/texts.py`
- Script transpiler: `src/transpiler/__init__.py`
- Python->IR compiler: `src/compiler/scripts_py.py`
- IR->TXT compiler: `src/compiler/scripts.py`
- Text source API: `src/interlay/text.py`
- Text source generation: `src/transpiler/texts.py`
- Text/module export: `src/compiler/texts.py`, `src/compiler/module.py`
- Shared source base/recorder: `src/interlay/script.py`, `src/compiler/operations.py`
- Shared operation parser: `src/decompiler/operations.py`
- Trigger source/IR/codecs: `src/interlay/triggers.py`, `TriggerDefinition`,
  `src/decompiler/triggers.py`, `src/compiler/triggers.py`, `src/transpiler/triggers.py`

If docs and code disagree, trust code.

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
The complete source and IR contract is in [Texts Guide](TEXTS_GUIDE.md).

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
- Generated declarations are in `src/texts/strings.py` and `quick_strings.py`.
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

See [Triggers Guide](TRIGGERS_GUIDE.md) before extending embedded code. Scripts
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

