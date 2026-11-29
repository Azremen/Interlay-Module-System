# Mission templates

Mission templates support TXT decompilation, editable Python source, source
compilation to canonical IR, and separate TXT export.

## Source and folders

```text
src/
  mission_templates/
    common_triggers.py
    conquest.py
    multiplayer_dm.py
    ...
  triggers/                 # Only module_triggers / module_simple_triggers
```

Shared mission-trigger classes live in `mission_templates/common_triggers.py`.
Unique classes live in their mission's file. Presentations will follow their
own owner-folder convention; see [Presentations Guide](PRESENTATIONS_GUIDE.md).

An abbreviated example of the generated owner shape:

```python
from interlay.mission_templates import MissionTemplate, SpawnRecord
from .common_triggers import common_trigger_1, common_trigger_2


class conquest(MissionTemplate):
    id = 0
    flags = 2
    mission_type = -1
    description = 'Conquest.'
    spawn_records = [
        SpawnRecord(entry_point=0, spawn_flags=16, alter_flags=0,
                    ai_flags=16, troop_count=1, items=[]),
    ]
    triggers = [
        common_trigger_1,
        common_trigger_2,
    ]
```

The actual PK conquest file retains all 100 spawn records, its unique trigger
class, and all 58 attachments. The decompiler does not replace repeated spawn
data or similar trigger implementations with Python macros.

## Fields

| Field | Meaning |
| --- | --- |
| `id` | Optional numeric mission position; decompilation preserves the original |
| `name` | Optional export-name override; defaults to the Python class name |
| `flags` | Raw mission flag bits |
| `mission_type` | Raw mission type, including `-1` |
| `description` | Inline display text; spaces/newlines are encoded during export |
| `spawn_records` | Ordered list/tuple of `SpawnRecord` declarations |
| `triggers` | Ordered list/tuple of full `Trigger` classes or instances |
| `header_name` | Optional preservation field when the TXT header's second token differs from its ID |

`SpawnRecord` contains `entry_point`, `spawn_flags`, `alter_flags`, `ai_flags`,
`troop_count`, and `items`. At most eight item overrides are permitted. Items
can be numeric indices, typed references, or discovered Item classes. Known
imported item IDs resolve to names. Unknown mission type values and flag bits are
preserved rather than discarded.

The runtime exposes `mtf_battle_mode`, `mtef_visitor_source`, and
`aif_start_alarmed`; other bitfields can currently be supplied numerically.
Generated source uses raw values to preserve all combinations.

Users may group multiple mission classes in one file or move helpers within
the mission package, updating imports. Imported aliases do not create extra
missions. Class names establish default export identity; filenames do not.
Nonidentifier/keyword names are preserved with a sanitized class name and an
explicit `name` override. Numeric IDs use the same vacant-slot allocator as
scripts/texts; sparse reservations beyond the record count remain unsupported.

Mission classes can be passed as typed operation references. The compiler
discovers all mission classes before recording script or trigger bodies.
Decompiled operands also use symbolic `mission_template['conquest']` references
where the target exists, linking back to the allocated numeric slot at export.

## Shared triggers

Sharing is detected only for exact trigger payloads: shape, timing/event,
conditions, consequences, opcode flags, typed parameters, and operation order.
Source names and flag-list ordering do not affect equality. Different constants,
different local indices, or different timing remain separate.

A payload used by multiple mission owners becomes a common class. A payload
used only by one owner remains local. Repeated identical attachments within
one owner can reference one class, but all attachment positions are preserved.
Each attachment is compiled in its owner's context through the shared recorder.

PK has seven missions, 361 attachments, 57 shared classes, and 20 local classes.
Generalizing those classes further into functions, parameters, or macros is a
source-AI task, not a decompiler transformation.

## IR and commands

`ir0/mission_templates.json` is a `ModuleDocument` with ordered owner records.
Records contain the fields above and nested full `TriggerDefinition` records.
Spawn items are typed item references. Trigger operations use the same
`Operation` / `Param` models as scripts. Shared source definitions compile into
independent embedded records; compiled IR needs no global trigger registry.

```powershell
python -m src.decompiler.module <module_folder> <project>/ir0
python -m src.transpiler.scripts <project>/ir0/scripts.json <project>/src
python -m src.compiler.scripts_py <project>/src/scripts <project>/ir0/scripts.json
python -m src.compiler.module <project>/ir0 <project>/output
```

The same GUI Compile/Build commands support mission templates. Compilation
updates mission IR together with scripts, texts, and available standalone
triggers after validation; failures preserve previous canonical documents.
TXT export remains separate. The PK example rebuild compares all fourteen supported
game-data TXT files plus the optional global/dialogue-state name files, including all 21,818 tokens
of `mission_templates.txt`.

Presentations use the same owner machinery with simple-shape handlers; see
[Presentations Guide](PRESENTATIONS_GUIDE.md).
