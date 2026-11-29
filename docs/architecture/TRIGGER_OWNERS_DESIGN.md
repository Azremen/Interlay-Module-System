# Mission templates and presentations: owner design

Status: both owner formats, shared-class extraction, and their source/IR/TXT
pipelines are implemented. See [Mission Templates Guide](../formats/MISSION_TEMPLATES_GUIDE.md)
and [Presentations Guide](../formats/PRESENTATIONS_GUIDE.md) for the current contracts.
Existing scripts, texts, and standalone triggers retain their paths.

## Source shape

An owner class declares metadata and an ordered list of trigger classes. It has
no operation-emitting `run()` of its own. Attached trigger methods use the same
operation machinery as Script methods.

```python
# src/mission_templates/multiplayer_bt.py
# Mission owner, trigger, and operation imports are implemented.
from interlay.mission_templates import (
    MissionTemplate, SpawnRecord, mtf_battle_mode,
    mtef_visitor_source, aif_start_alarmed,
)
from interlay.triggers import Trigger, ti_before_mission_start
from interlay.ops import display_message, multiplayer_is_server


class multiplayer_bt_trigger_1(Trigger):
    check = ti_before_mission_start

    def conditions(self):
        multiplayer_is_server()

    def run(self):
        display_message("Battle mission starting.")


class multiplayer_bt(MissionTemplate):
    # Numeric id may be omitted; decompilation supplies the original position.
    id = 0
    flags = mtf_battle_mode
    mission_type = -1
    description = "Multiplayer battle."
    spawn_records = [
        SpawnRecord(
            entry_point=0,
            spawn_flags=mtef_visitor_source,
            alter_flags=0,
            ai_flags=aif_start_alarmed,
            troop_count=1,
            items=[],
        ),
    ]
    triggers = [
        multiplayer_bt_trigger_1,
    ]
```

```python
# src/presentations/scoreboard.py
from interlay.presentations import Presentation, prsntf_manual_end_only
from interlay.triggers import SimpleTrigger, ti_on_presentation_load, ti_on_presentation_run
from interlay.ops import presentation_set_duration, store_trigger_param_1
from interlay.refs import mesh
from interlay.vars import l


class scoreboard_trigger_1(SimpleTrigger):
    check = ti_on_presentation_load

    def run(self):
        presentation_set_duration(1000000)


class scoreboard_trigger_2(SimpleTrigger):
    check = ti_on_presentation_run

    def run(self):
        store_trigger_param_1(l.local_0)


class scoreboard(Presentation):
    id = 0
    flags = prsntf_manual_end_only
    background_mesh = mesh[2]
    triggers = [
        scoreboard_trigger_1,
        scoreboard_trigger_2,
    ]
```

The presentation body is only a source-shape example, not a completed UI. Its
background mesh must identify a valid mesh in the eventual project.

## Owner fields and identity

| Field | MissionTemplate | Presentation |
| --- | --- | --- |
| `id` | Optional numeric slot in mission-template table | Optional numeric slot in presentation table |
| Logical name | Defaults to class name, such as `multiplayer_bt` | Defaults to class name, such as `scoreboard` |
| `flags` | Mission flags | Presentation flags |
| `mission_type` | Mission type; preserve imported values including `-1` | Not present |
| `description` | Inline description text | Not present |
| `spawn_records` | Ordered spawn records | Not present |
| `background_mesh` | Not present | Required mesh reference or preserved raw index |
| `triggers` | Ordered full `Trigger` attachments | Ordered `SimpleTrigger` attachments |

Numeric slots are independent between entity tables. Reuse the existing vacant
slot allocator and preserve decompiled positions. Export handles each format's
prefixes, including mission TXT `mst_` and presentation TXT `prsnt_`.

The class name establishes the default logical identity; filenames do not.
An optional `name` override is implemented for both owner formats, preserving imported identifiers
that cannot be Python class names, or retaining an export identity after a
source rename.

Mission description is an inline data field. It does not automatically become
a quick-string entry: inline quick strings are generated for operation arguments.
Use the common text-value encoding for the description's TXT representation.

Spawn records should use named fields rather than unexplained positional tuples.
Preserve order and all bitfields. The existing PK exporter permits at most eight
item overrides per spawn record. Numeric item and mesh references are sufficient
initially; symbolic entity references can use the common linker as those entity
tables gain support. Owner metadata may require an untagged numeric index even
when the same reference is tagged when passed to an operation.

## Common owner machinery

Use a small shared `TriggerOwner` implementation beneath `MissionTemplate` and
`Presentation`. This is record-discovery and attachment machinery; code emission
continues through the existing `OperationBlock` / `OperationRecorder` layer.
Format adapters define their metadata fields, reference type, expected trigger
shape, and TXT layout. Avoid a second opcode implementation or a large generic
schema framework for these two records.

Compilation should:

1. Load project source and discover concrete owner classes. Imported aliases do
   not create additional records; multiple owners may share a source file.
2. Register owner, script, and text symbols before recording code. Source
   classes work as typed references, for example
   `start_presentation(scoreboard)`, through the common reference path.
3. Allocate owner slots independently per table.
4. Validate owner metadata and each attachment's trigger shape.
5. Compile each attachment through `compile_trigger`, using an owner path such
   as `mission_templates/multiplayer_bt/triggers[0]` for context and diagnostics.
6. Validate references and publish the complete canonical IR update.
7. Export TXT only through the separate export step.

Mission templates require full triggers, even when conditions are empty.
Presentations require simple triggers. Reject incompatible shapes rather than
discarding conditions, delay, or rearm information.

## Attachment semantics

- Preserve order, repeated events, and repeated uses of the same trigger class.
- A reference embeds a fresh compiled attachment in that owner. It does not
  allocate a global Script entry, global trigger ID, or standalone trigger row.
- Instantiate a class separately per attachment. Existing explicit trigger
  instances can also be supported, as in the current trigger backend.
- Only attached trigger definitions are emitted; helper/library classes alone
  do not create records.
- Compile conditions and body independently, preserving side effects and empty
  blocks. Python return values are not game predicates.
- Owner/event context accompanies analysis and diagnostics. Timing semantics,
  supplied parameters, and event availability depend on the owner type.
- Keep unknown numeric event values and flag bits representable. Future
  analyzers can distinguish unsupported/unknown contexts from definite errors.

Normal Python composition provides reuse:

```python
class multiplayer_bt(MissionTemplate):
    triggers = [
        *common_battle_triggers,
        multiplayer_bt_trigger_1,
    ]
```

No automatic merging, sorting, or deduplication of attachment lists is needed.

## IR shape

Use the existing `ModuleDocument` for `mission_templates.json` and
`presentations.json`. Each owner record carries its numeric `id`, logical `name`,
format fields, and a nested ordered `triggers` array. Store compiled trigger
records inline using the existing `TriggerDefinition` shapes and shared
`Operation` / `Param` models. Source-class references do not need a separate
trigger registry in compiled IR.

This retains each attachment's owner, position, event, timing, conditions, and
body, including repeated attachments. A future analyzer can inspect paths such
as `presentations/scoreboard/triggers[1]/run` without treating presentation code
as a global script. Instance fields remain compile-time configuration, not
persistent engine object state.

## Decompiler layout

Emit one owner per source file. Keep unique trigger classes above that owner's
declaration, following names such as `multiplayer_bt_trigger_1`. Exact triggers
used by multiple owners go into a shared file and are imported by those owners:

```text
src/mission_templates/
  common_triggers.py       # Classes shared by multiple mission templates
  multiplayer_bt.py       # Local classes, imports, and owner attachment list
  conquest.py

src/presentations/
  common_triggers.py       # Same policy within the presentation format
  scoreboard.py
```

```python
from .common_triggers import common_trigger_1


class multiplayer_bt_trigger_1(Trigger):
    check = 10.0

    def run(self):
        display_message("Unique to this mission.")


class multiplayer_bt(MissionTemplate):
    triggers = [
        common_trigger_1,
        multiplayer_bt_trigger_1,
        common_trigger_1,
    ]
```

Each attachment remains at its original position, including repeats. Within
one owner, repeated identical triggers may reference one local class. If every
trigger is shared, that owner's file can contain only imports and its metadata
and attachment declaration. Trigger class names are organizational, not engine
identities or numeric IDs.

Detect sharing conservatively, within the same owner format. Match the complete
trigger shape, check/event, delay/rearm where present, both operation blocks,
opcode flags, typed references, parameter values, and operation order. Ignore
source names and diagnostic metadata. The same event or called script alone is
not a match. Similar code with different constants or local indices remains
separate. Common names should be deterministic by first owner/attachment
occurrence; semantic event-based naming can be added without affecting identity.

The PK input has 361 mission-trigger attachments and 77 exact payloads: 57
payloads appear in multiple mission templates, and 20 appear only once. This
suggests 57 common classes plus 20 local classes, while retaining all 361 list
entries. The mission-template decompiler now implements this layout.

PK presentations contain 92 attachments across 39 owners, with 78 exact
payloads. Five payloads occur across multiple presentations, producing five
common classes and 73 local classes. The presentation decompiler implements
the same policy in its own `src/presentations/common_triggers.py`.

Decompiled trigger implementations always use class methods. Do not infer
outside callback functions, parameterized helpers, or macros from compiled code.
The source AI may later generalize those 77 payloads further using Python macros,
after reasoning about the intended behavior. Exact source sharing and semantic
macro refactoring are separate responsibilities.

Editing a generated common class changes all owners that reference it. To make
an owner-specific change, a source author can copy that class into the owner
file and update only that attachment. Users may also regroup classes and owners
into other source files, keeping imports and attachment order consistent.

## Authored callback forms

Authored source may additionally use external operation-block functions. This
trigger API is implemented; it is not the decompiler's output style:

```python
def server_only():
    multiplayer_is_server()


def notice_body():
    display_message("Authored callback example.")


notice = Trigger(check=5.0, rearm=30.0, conditions=server_only, run=notice_body)
simple_notice = SimpleTrigger(check=5.0, run=notice_body)
```

Subclasses can likewise accept callback overrides while retaining their class
timing defaults. External callbacks take no arguments, or may be bound methods.
For external functions assigned directly as class attributes, use Python's
`staticmethod` to avoid binding an unwanted `self`. Both forms use the same
recorder and produce the same embedded IR as ordinary trigger methods.

## Implementation sequence and checks

Mission templates and presentations use the same owner attachment path.
Their codecs reproduce the complete supported PK files, including owner metadata,
linked references, trigger order, and payloads.

Validate full TXT round trips, numeric slot preservation, repeated attachments,
cross-file imports, shared handlers, conditions-only triggers, and failure
recovery. For source generation, verify compilation after regrouping files.
Keep analyzer ambitions separate from runtime format support.
