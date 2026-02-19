# Interlay AI Module System Guide

This guide is the ground truth for AI agents working in this repository.
Use it to avoid inventing APIs, file formats, or behaviors that do not exist.

## Scope

Interlay is moving from script-only IR to module-aware IR:
- Old naming: `IR0` / `ScriptsFile`
- Current foundation: `IR1` style in `src/ir0/__init__.py`

Current implemented focus:
1. Script opcodes and params
2. Text resources (`strings.txt` + `quick_strings.txt`)

## Source Of Truth Files

- IR models and text behavior: `src/ir0/__init__.py`
- Scripts decompiler: `src/decompiler/scripts.py`
- Texts decompiler: `src/decompiler/texts.py`
- Script transpiler: `src/transpiler/__init__.py`
- Python->IR compiler: `src/compiler/scripts_py.py`
- IR->TXT compiler: `src/compiler/scripts.py`

If docs and code disagree, trust code.

## IR Models (Current)

- `ModuleBundle`: top-level container (`schema = "interlay.ir1"`)
- `ModuleDocument`: generic module document (`kind`, `source_file`, `version`, `records`, `metadata`)
- `ScriptsDocument`: typed scripts document
- `TextResourcesDocument`: typed text document
- `Operation`, `Param`: shared opcode primitives

Legacy aliases currently exist:
- `Script = ScriptDefinition`
- `ScriptsFile = ScriptsDocument`

Do not create new parallel IR classes unless explicitly requested.

## Text System Rules (Critical)

Text behavior is defined by `TextResourcesDocument`.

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

- `str_foo` from txt is stored as `foo` in IR.
- `qstr_bar` from txt is stored as `!bar` in IR.
- IR should not store `str_` / `qstr_` prefixes directly.

Do not handcraft this mapping in new code. Reuse the method.

## AI Coding Rules

- Reuse existing dataclasses/methods before adding new ones.
- Keep transformations deterministic and reversible where possible.
- Preserve header/version/count checks in decompilers.
- For parser extensions, implement one module file at a time.
- Add explicit validation errors instead of silent fallback.
- For decompiled scripts, use strict naming only:
  - file: `<script_id>.py`
  - class: `ScriptImpl`
  - no legacy `script_<id>.py` / PascalCase fallback behavior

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

