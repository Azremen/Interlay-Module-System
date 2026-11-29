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

These illustrate two owning contexts. Scene-prop events will attach to scene
props when that owner format is implemented. Do not attach the scene-prop
example to a standalone world-map trigger table.

| Class | Recorded blocks | Timing fields |
| --- | --- | --- |
| `SimpleTrigger` | `run()` | Required `check` |
| `Trigger` | `conditions()`, `run()` | Required `check`; `delay` and `rearm` default to zero |

`check` is a numeric interval or event constant. Units and event parameters
depend on the owning engine system. Constants from PK's trigger header are
available in `interlay.triggers`, including `ti_once` for rearm. Unknown numeric
event values are preserved. Timing fields must be finite numbers, not booleans.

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

Standalone source tables use explicit ordered lists in `src/triggers/__init__.py`:

```python
from .periodic import trigger_periodic_check, trigger_delayed_notice

simple_triggers = [trigger_periodic_check]  # SimpleTrigger classes or instances
triggers = [trigger_delayed_notice]        # Trigger classes or instances
```

Source files may contain multiple definitions. Helpers and reusable definitions
are allowed. Only attached definitions enter a trigger table. Lists/tuples retain
order and repeated handlers; attachments are not deduplicated or keyed by event.
Definitions can call ordinary Script classes through `call_script`.

Mission templates will reuse `Trigger` attachments. Presentations, scene props,
items, and map icons will reuse `SimpleTrigger` attachments. Their enclosing
formats are not implemented by this change. The backend function
`compile_trigger(definition, recorder, texts, owner=...)` is ready for those
adapters and records the owner's path in compilation diagnostics.

## IR and shared backend

Standalone IR lives in `ir0/simple_triggers.json` and `ir0/triggers.json`, using
`ModuleDocument` records. Simple records contain `shape="simple"`, `check`, and
`operations`. Full records contain `shape="full"`, `check`, `delay`, `rearm`,
`conditions`, and `consequences`. Optional `name` records the source definition's
name, not a global script ID. Record order is the attachment order.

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
records and 3,227 embedded presentation/scene-prop records, without claiming
support for their enclosing formats.
