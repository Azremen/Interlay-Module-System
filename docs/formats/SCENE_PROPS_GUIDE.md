# Scene props

Scene props preserve the original module system's five-field model: identifier,
flags, mesh resource name, physics resource name, and ordered simple triggers.
Interlay expresses those fields through a `SceneProp` owner class.

```python
from interlay.scene_props import (
    SceneProp, sokf_static_movement, sokf_destructible, spr_use_time,
)
from .common_triggers import common_trigger_214, common_trigger_215, common_trigger_7, common_trigger_216


class pw_door_rotate_d(SceneProp):
    id = 2558
    flags = sokf_destructible | sokf_static_movement | spr_use_time(1)
    mesh = 'pw_door_d'
    physics = 'bo_pw_door_d'
    triggers = [
        common_trigger_214,
        common_trigger_215,
        common_trigger_7,
        common_trigger_216,
    ]
```

This is the regenerated PK door. The compiler adds the `spr_` prefix on TXT
export. An optional `name` override preserves imported identifiers that cannot
be used directly as Python class names. Numeric `id` may be omitted; allocation
uses the same vacant-slot rules as other owners, in its own scene-prop table.

## Fields and original helpers

| Field | Meaning |
| --- | --- |
| `id` | Optional numeric scene-prop table slot |
| `name` | Optional logical-name override; otherwise the class name |
| `flags` | Integer bitfield, default `0`; unknown bits are preserved |
| `mesh` | BRF mesh resource-name string; default `'0'` |
| `physics` | Physics resource-name string; default `'0'` |
| `triggers` | Ordered list/tuple of `SimpleTrigger` classes or instances |
| `header_hit_points` | Optional preservation override for an unusual imported TXT field |

Mesh and physics names are resource tokens, not numeric references into
`meshes.txt`. They do not register strings or quick strings. An absent resource
uses the original `'0'` token. Empty names, whitespace, and typed mesh references
are rejected in these fields.

`interlay.scene_props` provides the original PK `sokf_*` constants,
`spr_hit_points`, `get_spr_hit_points`, `spr_use_time`, `get_spr_use_time`, the
associated packing masks, and `spanim_*` constants. The helpers preserve the
original masking and shifting behavior.

The original exporter also writes a separate hit-point integer derived from
flags. All 2,714 PK records follow that derivation. Source compilation derives
it unless `header_hit_points` is explicitly supplied. IR preserves the actual
TXT integer; source generation emits the override only when it differs. This
header field is separate from health set at runtime by `scene_prop_set_hit_points`.
Some legacy flags overlap the packed hit-point bits, so source generation
prefers known flag names before describing any remaining packed bits.

## Generated file organization

```text
src/scene_props/
  __init__.py
  common_triggers.py
  pw_door_rotate_d.py
  light.py
  props_a.py
  props_b_01.py
  props_b_02.py
  props_c_01.py
  ...
```

Each prop with triggers gets its own file. Its unique handlers appear above the
owner; exact handlers shared across multiple props go into `common_triggers.py`.
Every attachment remains in its original order, including repeats and empty
event bodies. Similar but different payloads remain separate.

Props without triggers are sorted by original name, case-insensitively, and
grouped near a soft target of 200 classes per file. Adjacent initial-letter
groups stay together where practical; an initial group larger than 250 is
split into balanced chunks. IDs preserve the original table order independently
of this source organization. No semantic categories are inferred.

For PK this yields 1,008 individual triggered-prop files and ten alphabetically
grouped files for 1,706 props without triggers. Its 3,135 attachments use 239
common handler classes and 923 local classes.

Users may regroup classes and write multiple props per source file. Only
concrete owner classes defined in loaded modules compile; imported aliases do
not create duplicate records. Generated Python names avoid import collisions,
and generated filenames avoid Windows device names and case-only collisions.

The generator records its own files in `.generated_files.json`. Regrouping may
remove unchanged files from a previous generation. Authored helper files are
not removed; edited stale generated files cause a clear error before publication
so their edits are not silently deleted.

## Authored trigger macros

No Python class generation is necessary. A function may return configured
`SimpleTrigger` instances whose callbacks capture that call's settings:

```python
from interlay.scene_props import SceneProp
from interlay.triggers import SimpleTrigger, ti_on_scene_prop_init
from interlay.ops import store_trigger_param_1, scene_prop_set_hit_points
from interlay.vars import l


def health_triggers(hit_points):
    def initialize():
        store_trigger_param_1(l.instance_id)
        scene_prop_set_hit_points(l.instance_id, hit_points)

    return [SimpleTrigger(check=ti_on_scene_prop_init, run=initialize)]


class example_prop(SceneProp):
    triggers = health_triggers(hit_points=5000)
```

The macro executes during source loading and returns attachments. The operation
recorder later executes each callback and records ordinary Warband operations.
Separate calls capture separate settings. Each operation block has isolated
local allocation and shares the script backend, text system, and global table.
Only attached handlers become embedded records; no global Script entries are
allocated for callbacks. Full `Trigger` attachments are rejected.

The PK example includes a separately buildable
`examples/scene_prop_project/` with `spr_rotate_door_flags(...)`,
`spr_rotate_door_triggers(hit_points=5000)`, and two props using different values.
It demonstrates simple health initialization and rotation; it is not a port of
all PK door behavior. Decompiled source continues to use explicit handler classes.
Recovering the original macro structure is a later source-authoring task.

PK-specific preprocessing hooks such as its `link_scene_prop` and `init_scene_prop`
helper markers are not inferred from compiled TXT. Their compiled effects in
supported files are preserved as ordinary data and operations.

## References, IR, and build

Source operations can reference a discovered owner class directly, or use
`scene_prop['pw_door_rotate_d']` from `interlay.refs`. The shared encoder resolves
the symbol and writes tag 15 with the correct numeric slot. Discovery registers
all supported owner types before recording any operation body, including
cross-file and cross-format references.

`ir0/scene_props.json` is a `ModuleDocument` of kind `scene_props`. Records contain
`id`, `name`, `flags`, `hit_points`, `mesh`, `physics`, and nested ordered simple
`TriggerDefinition` records. Source sharing does not introduce a global trigger
registry into IR.

```powershell
python -m src.decompiler.module <module_folder> <project>/ir0
python -m src.transpiler.scripts <project>/ir0/scripts.json <project>/src
python -m src.compiler.scripts_py <project>/src/scripts <project>/ir0/scripts.json
python -m src.compiler.module <project>/ir0 <project>/output
```

Source compilation updates canonical scene-prop IR with the other project
documents after validation. Errors preserve previous canonical files. TXT export
is separate and validates all supported documents before writing outputs.

The PK example verifies thirty-one TXT outputs: twenty-nine game-data files and the
optional global/dialogue-state name files. Scene-prop records and all their operation tokens match the
original. This checks data reconstruction, not game runtime behavior.
