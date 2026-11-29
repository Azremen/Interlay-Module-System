# Scripts and triggers share operation blocks

`Script`, `SimpleTrigger`, and `Trigger` share the `OperationBlock` source base in
`interlay.script`. Their methods use the same operation recorder, typed IR
operations, parameter/reference handling, macros, logic helpers, and text system.
Trigger classes are separate from the global Script namespace: recording a
trigger embeds its operations, rather than adding a script or a `call_script`.

## Source syntax

```python
from interlay.triggers import SimpleTrigger, Trigger, ti_on_scene_prop_use
from interlay.ops import display_message, multiplayer_is_server, store_trigger_param_1
from interlay.vars import l


class trigger_prop_used(SimpleTrigger):
    check = ti_on_scene_prop_use

    def run(self):
        store_trigger_param_1(l.local_0)
        display_message("A prop was used.")


class trigger_server_notice(Trigger):
    check = 5.0
    delay = 0.0
    rearm = 30.0

    def conditions(self):
        multiplayer_is_server()

    def run(self):
        display_message("Server notice")
```

These illustrate two owning contexts. Scene-prop events attach to `SceneProp`
owners as described in [Scene Props Guide](SCENE_PROPS_GUIDE.md). Do not attach the scene-prop
example to a standalone world-map trigger table.

| Class | Recorded blocks | Timing fields |
| --- | --- | --- |
| `SimpleTrigger` | `run()` | Required `check` |
| `Trigger` | `conditions()`, `run()` | Required `check`; `delay` and `rearm` default to zero |

`check` is a numeric interval or event constant. Units and event parameters
depend on the owning engine system. Constants from PK's trigger header are
available in `interlay.triggers`, including `ti_once` for rearm. Unknown numeric
event values are preserved. Timing fields must be finite numbers, not booleans.

Authored embedded attachments can also supply outside functions to trigger instances:

```python
def server_only():
    multiplayer_is_server()


def notice_body():
    display_message("Server notice")


notice = Trigger(check=5.0, rearm=30.0, conditions=server_only, run=notice_body)
simple_notice = SimpleTrigger(check=5.0, run=notice_body)
```

Callbacks take no arguments, or can be bound methods. A subclass may retain its
class timing defaults and accept `run=` / `conditions=` overrides on an instance.
Use `staticmethod` when assigning an external zero-argument function directly
to a class attribute. Decompilation keeps emitting class methods, without
attempting to reconstruct callback helpers or macros.

Conditions emit operations exactly as a script does. They may perform work and
have side effects; a full trigger can have conditions and an empty body.
Compilation always records both methods independently. A Python `return False`
does not make a runtime condition false or prevent body compilation. Runtime
success/failure comes from emitted Warband operations. An omitted/default
conditions method emits an empty block.

Python `if`/`for` remain compile-time macros. Instance fields likewise configure
macro expansion; they do not establish persistent engine-side object state.
Use `store_trigger_param_*` to read event parameters, rather than script-call
parameters. Local-variable allocation starts independently for each block.

## Attachments and organization

The compiler discovers concrete trigger classes defined under `src/triggers/`.
`SimpleTrigger` classes enter `simple_triggers.txt`; `Trigger` subclasses enter
`triggers.txt`. Imported aliases are not compiled twice, and abstract helper
classes are skipped. No declaration lists or initializer re-exports are needed.

```python
from interlay.triggers import SimpleTrigger, Trigger
from interlay.ops import display_message


class periodic_check(SimpleTrigger):
    id = 0
    check = 1.0

    def run(self):
        display_message("Periodic notice")


class delayed_notice(Trigger):
    id = 0
    check = 5.0
    delay = 1.0
    rearm = 30.0

    def run(self):
        display_message("Delayed notice")
```

Each table has its own numeric ID space. Decompiled IDs preserve table positions.
Authored IDs may be omitted to fill vacant slots in class-name order. An optional
`name` override preserves a logical source name independently of a sanitized or
renamed class. Names are organizational metadata, not exported engine identifiers.
Conflicting IDs and duplicate names within one table fail before IR publication.
Distinct classes with identical payloads remain distinct rows; event values do
not determine uniqueness. Imported aliases of one class do not add extra rows.

Source files may contain multiple definitions. Decompiled source groups each
table alphabetically by logical class name, using the shared soft target of 200
and initial-letter grouping. For example:

```text
src/triggers/
  __init__.py              # Empty package marker
  simple_triggers_a_p.py
  triggers_d_n.py
```

Unlabelled compiled input receives stable names such as `trigger_0000`; no
semantic names are inferred from operations. Numeric IDs keep export order
independent of filenames and class order. Empty tables need no declaration file.
The generator tracks its files and removes unchanged obsolete outputs on later
regeneration. Old standalone attachment lists are no longer a source API.

Outside callback functions can still be used by a discovered standalone class:

```python
class callback_notice(Trigger):
    check = 10.0
    conditions = staticmethod(server_only)
    run = staticmethod(notice_body)
```

Standalone instances are not automatically collected. Embedded attachments may
still use classes or configured instances and macros returning them. Trigger
classes defined in mission, presentation, and scene-prop files do not become
standalone table rows. Their owners retain explicit ordered attachment lists,
including repeated class references. An embedded attachment's `id` attribute
does not allocate a standalone slot. All forms can call Script classes via
`call_script`.

Mission templates use `Trigger` attachments; see
[Mission Templates Guide](MISSION_TEMPLATES_GUIDE.md). Presentations use
`SimpleTrigger` attachments; see [Presentations Guide](PRESENTATIONS_GUIDE.md).
Scene props also use `SimpleTrigger`; see [Scene Props Guide](SCENE_PROPS_GUIDE.md).
Items and map icons also use `SimpleTrigger` attachments; see
[Operation-bearing Records Guide](ENTITY_FORMATS_GUIDE.md). The backend function
`compile_trigger(definition, recorder, texts, owner=...)` is ready for those
adapters and records the owner's path in compilation diagnostics.
The proposed enclosing class API is in [Trigger Owners Design](../architecture/TRIGGER_OWNERS_DESIGN.md).

## IR and shared backend

Standalone IR lives in `ir0/simple_triggers.json` and `ir0/triggers.json`, using
`ModuleDocument` records. Simple records contain `shape="simple"`, `check`, and
`operations`. Full records contain `shape="full"`, `check`, `delay`, `rearm`,
`conditions`, and `consequences`. Standalone records include numeric `id` table
positions; `name` records the source definition's name, not a global script ID.
Export uses numeric IDs. Legacy IR records without IDs retain their list order;
regeneration supplies explicit IDs. Repeated legacy diagnostic names receive
distinct source names while preserving their payloads and positions. Embedded
records omit standalone IDs and retain their owners' attachment order.

All operation lists use the existing `Operation` and `Param` models. Separate
blocks and timing/event context are preserved for future static analysis; no
agent-validity or variable-initialization analyzer is implemented yet.

| Component | Shared path |
| --- | --- |
| Source base | `src/interlay/script.py`: `OperationBlock` |
| Python recording | `src/compiler/operations.py`: `OperationRecorder` |
| TXT operation parsing | `src/decompiler/operations.py`: `OperationDecompiler` |
| TXT operation encoding | `ScriptsCompiler.compile_operations` |
| Python operation rendering | `ScriptTranspiler.transpile_class` / `transpile_block` |

The trigger layer adds timing and block boundaries around these shared paths.
This keeps future analysis and operation-level fixes applicable to both scripts
and embedded code.

## Workflow and validation

The existing project commands also process standalone trigger files when present:

```powershell
python -m src.decompiler.module <module_folder> <project>/ir0
python -m src.transpiler.scripts <project>/ir0/scripts.json <project>/src
python -m src.compiler.scripts_py <project>/src/scripts <project>/ir0/scripts.json
python -m src.compiler.module <project>/ir0 <project>/output
```

Compilation writes IR, not TXT. Source errors leave all previous canonical
documents unchanged. Export writes the two standalone trigger TXT files when
their IR documents exist. The GUI uses the same project compilation/export.

The PK standalone trigger tables are empty. Nonempty round-trip tests therefore
cover synthetic source, repeated events, conditions-only records, empty blocks,
unknown numeric events, script/text references, macros, and failed-compilation
recovery. The shared codecs were also checked against PK's 361 embedded mission
records and 3,227 embedded presentation/scene-prop records. Mission templates
and presentations, together with scene props, now have complete owning-format pipelines. See the
[Presentations Guide](PRESENTATIONS_GUIDE.md) for presentation ownership and sharing.
