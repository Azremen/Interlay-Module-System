# Actions and animation definitions

`actions.txt` is represented by `Action` groups containing explicitly declared
`Animation` sequences. `Action` is what game operations address through the
existing animation tag. An `Animation` supplies a resource name, frame range,
timing, and per-sequence flags.

```python
from interlay.animations import Action, Animation
from interlay.header_animations import arf_cyclic, amf_client_prediction


class idle_sequence(Animation):
    duration = 3.0
    resource = "anim_human"
    start_frame = 50
    end_frame = 52
    flags = arf_cyclic


class stand(Action):
    id = 0
    flags = 0
    master_flags = amf_client_prediction
    animations = [idle_sequence]
```

Use `agent_set_animation(agent, stand)` or `animation['stand']` in operation
arguments. Passing the sequence class directly is rejected. Authored helpers and
Python macros may construct ordered lists of declared classes. Imported aliases
do not duplicate declarations, and multiple groups may share a source file.

## Fields and identity

| Class | Fields |
| --- | --- |
| `Action` | Optional numeric `id`, optional logical `name`, `flags`, `master_flags`, ordered `animations` |
| `Animation` | `duration`, `resource`, `start_frame`, `end_frame`, `flags`, `sound_timing`, three-component `displacement`, `ragdoll_delay` |

Only actions occupy numeric engine slots. Keep the IDs emitted by the decompiler
to preserve the engine's existing action ordering. Omitted authored IDs use the
common vacant-slot allocator; source file order never assigns IDs.

Sequences are nested rows in the TXT file, not a separate global ID table.
Every list occurrence becomes one sequence row. Reusing a class in an action,
or across actions, preserves every occurrence without merging rows by resource,
frame range, or payload. Sequence order is significant and is never sorted.
Helper class names may repeat in different modules because references identify
the actual Python classes. Unused helpers and incomplete base classes have no
TXT representation; only attached sequences are materialized and validated.

Durations, displacement components, and ragdoll delay accept numbers or explicit
numeric-token strings. Decompiled strings retain exact spellings, including
exponents and signed zero. Frame indices, flags, and packed sound timings remain
integers. Reverse frame ranges and zero-sequence actions are preserved.

The trailing numeric sequence field is named `ragdoll_delay`, matching the
[WSE animation structure](https://github.com/Swyter/wse/blob/master/WarbandLib/action.h).
Its raw numeric value is retained rather than interpreted or normalized.

## SDK flags and packed values

`interlay.header_animations` supplies the original SDK constants and the
`acf_anim_length`, `pack2f`, and `pack4f` helpers. It imports no project constants.

- `acf_*` values belong to action flags. Packed animation length is rendered
  with `acf_anim_length(...)`.
- `amf_*` values belong to master flags. Priority and rider-rotation fields are
  preserved as packed fields; unknown priority values remain numeric.
- `arf_*` values belong to sequence flags. Blend-in values are decoded as one
  packed field, not overlapping independent bits.
- `sound_timing` stores the packed integer. Decompilation does not unpack and
  repack it through floating-point approximations, and does not treat it as a
  sound-event ID.

Unknown bits in every flag field are retained. Module-specific aliases such as
priority names or blend presets are not inferred from the source example.

## IR and source layout

The dedicated compiler, decompiler, and transpiler modules are named
`animations.py`; the catalog maps them to `actions.txt`.

`ir0/animations.json` is a `ModuleDocument` of kind `animations`, internal version
1. Its records contain action IDs, names, flags, master flags, and ordered inline
sequence payloads. The game TXT has only a count header, without a version line
or an `anim_` prefix on action names. No new operation tag is introduced: tag 25
continues to reference the action groups.

Generated source lives in alphabetically grouped `src/animations/animations_*.py`
files, targeting about 200 actions per file. Each occurrence has its own local
sequence class above its action. Identical occurrences remain separate definitions;
reusable abstractions are a source-authoring choice. Package initializers are empty.

Source compilation updates canonical IR together with the other validated project
documents. TXT export is separate. An absent animations package preserves existing
IR; an empty package clears its action table subject to reference validation.

## Verification

Synthetic fixtures cover duplicate/repeated/shared sequences, empty groups,
reserved identifiers, class-name collisions, inherited helpers, named operation
references, packed enum fields and sound timing, exact numeric spellings,
alphabetical grouping, fresh source builds, malformed input, and rollback on
invalid source. PK supplies 670 actions and 700 sequence occurrences, generated into four
alphabetical source files for the real-module reconstruction fixture.
