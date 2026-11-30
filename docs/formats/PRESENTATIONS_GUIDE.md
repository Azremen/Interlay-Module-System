# Presentations

Presentations use the same owner/attachment model as mission templates. Each
`Presentation` declares metadata and an ordered list of `SimpleTrigger` handlers.
Handlers use the existing script operation recorder, parser, and renderer.

## Generated source

```text
src/presentations/
  __init__.py
  common_triggers.py
  game_credits.py
  animation_menu.py
  animation_menu_no_mouse_grab.py
```

The decompiler emits one file per presentation. Unique handler classes appear
above the owner class. Exact handlers used by multiple presentations appear in
`common_triggers.py` and are imported by the owners. Sharing stays within this
format; presentation handlers do not go into `src/triggers/`.

For example, the regenerated PK animation menu is:

```python
from interlay.presentations import Presentation
from interlay.refs import mesh
from .common_triggers import common_trigger_3, common_trigger_4, common_trigger_5


class animation_menu(Presentation):
    id = 36
    flags = 2
    background_mesh = mesh[0]
    triggers = [
        common_trigger_3,
        common_trigger_4,
        common_trigger_5,
    ]
```

An owner with a local handler has this form:

```python
from interlay.presentations import Presentation, prsntf_manual_end_only
from interlay.triggers import SimpleTrigger, ti_on_presentation_load
from interlay.refs import mesh
from interlay.ops import presentation_set_duration


class scoreboard_trigger_1(SimpleTrigger):
    check = ti_on_presentation_load

    def run(self):
        presentation_set_duration(1000000)


class scoreboard(Presentation):
    flags = prsntf_manual_end_only
    background_mesh = mesh[2]
    triggers = [scoreboard_trigger_1]
```

The mesh index must identify a mesh available in the target module.

## Fields and references

| Field | Behavior |
| --- | --- |
| `id` | Optional numeric presentation-table slot; decompilation preserves it |
| `name` | Optional logical-name override; defaults to the class name |
| `flags` | Integer bitfield, default `0`; preserve unknown bits |
| `background_mesh` | Required numeric mesh reference or raw integer index |
| `triggers` | Ordered list/tuple of `SimpleTrigger` classes or instances |

`prsntf_read_only = 1` and `prsntf_manual_end_only = 2` are available from
`interlay.presentations`. The source name has no `prsnt_` prefix; export adds it.
Numeric slots use the same vacant-slot allocator as scripts and mission templates,
with an independent table. Multiple presentation classes may share a source file.
Imported classes/aliases are not compiled twice. Non-Python imported names use
sanitized class names with an explicit `name` override.

Authored code can pass a discovered presentation class directly to an operation,
such as `start_presentation(scoreboard)`, or use
`presentation['scoreboard']` from `interlay.refs`. Operations encode the tagged
presentation ID. The `background_mesh` metadata field exports an untagged mesh
index, preserving raw imported values such as `-1`.

Presentations require simple-shape triggers. Full `Trigger` attachments are
rejected so conditions, delay, and rearm cannot be lost. Event constants include
`ti_on_presentation_load`, `ti_on_presentation_run`, and
`ti_on_presentation_event_state_change`; unknown numeric events remain valid.

## Sharing and authored composition

Sharing compares complete trigger payloads: shape, event, operations, flags,
typed parameters, and operation order. Class names are ignored. Common names
follow first owner/attachment occurrence. Every attachment stays in its original
position, including repeated events and repeated references. Identical repeats
within one owner may use one local class.

PK has 39 presentations and 92 attachments: 78 distinct payloads become five
common classes and 73 local classes. The common classes are referenced by 19 attachments;
all 92 attachment entries remain. These are exact matches, with no inferred
macros or semantic merging.

Editing a common handler changes every owner that references it. To customize
one owner, copy the handler locally and change that owner's reference. Authored
source may regroup owners/handlers, use external callbacks, and use Python
macros as described in [Triggers Guide](TRIGGERS_GUIDE.md). The decompiler always
emits class methods.

## IR and build

`ir0/presentations.json` is a `ModuleDocument` of kind `presentations`. Records
carry `id`, `name`, `flags`, a typed `background_mesh`, and ordered nested simple
`TriggerDefinition` records. Shared source handlers compile into independent
embedded records; IR has no global trigger registry.

```powershell
python -m src.decompiler.module <module_folder> <project>/ir0
python -m src.transpiler.scripts <project>/ir0/scripts.json <project>/src
python -m src.compiler.scripts_py <project>/src/scripts <project>/ir0/scripts.json
python -m src.compiler.module <project>/ir0 <project>/output
```

Source compilation updates canonical IR together with scripts, texts, and other
supported owners after validation. Failures preserve previous canonical files.
TXT export remains a separate step. GUI Compile/Build uses these same paths.

The PK example verifies all fourteen supported game-data TXT files plus optional
global/dialogue-state name files against its original
snapshot, including the full presentation file. This is a data round-trip check;
game runtime behavior has not been tested.

Presentation `background_mesh` accepts declared mesh classes or named/numeric
mesh references. Known imported indices become named mesh links; unknown numeric
indices and negative sentinels remain raw.
