# Global variables

Use named global attributes in operation blocks:

```python
from interlay.vars import g, l
from interlay.ops import assign, store_add

assign(g.game_type, 0)
store_add(l.multiplier, g.initial_stockpile_multiplier, 1)
```

The source alias `game_type` can identify original name `g_game_type` at slot 21.
The alias, original name, and numeric slot are separate fields. Aliases improve
source readability; the slot determines which game global an operation accesses.
Changing an alias does not change its slot or original exported name.

## Optional decompilation metadata

`variables.txt` contains one global name per nonblank line, with no header or
count. The first name maps to slot zero. It contains no initial values, runtime
values, local names, or variable types.

Decompilation reads the file when present. A matching list recovers names across
scripts and all supported trigger owners. Without the file, decompilation still
works and emits numeric references such as `g.global_21`. References beyond a
partial name list remain numeric. Duplicate names or invalid name tokens are
rejected instead of silently shifting or merging slots.

The imported names must correspond to the compiled module. The list has no
embedded build identifier, so its correctness cannot be proven from its contents.
IR metadata records the supplied file path as provenance. Names are recovered
from that input, not inferred from operation behavior.

## Source table

The decompiler/transpiler generates `src/variables.py`:

```python
from interlay.vars import GlobalVariable


global_variables = [
    GlobalVariable(id=21, name='g_game_type', alias='game_type'),
    GlobalVariable(id=22, name='g_initial_stockpile_multiplier',
                   alias='initial_stockpile_multiplier'),
]
```

The project compiler discovers these declarations automatically. Operation
files import `g`, without importing each declaration or the table. Declarations
can also be grouped into other loaded source modules, lists, tuples, or dicts.
Unused declarations remain reserved. Generated declarations let a fresh build
recover the same names and slots without a preexisting IR directory.

Imported aliases remove one leading `g_`, preserve case, and replace punctuation
with underscores. Keywords, leading digits/underscores, manager method names,
and the reserved numeric fallback pattern `global_<number>` receive a `var_`
prefix. Collisions receive deterministic numeric suffixes. Explicit aliases
must already be valid, unique attributes; the compiler rejects conflicting ones.

For a name that cannot be recovered, a reservation may omit its name:

```python
global_variables = [GlobalVariable(id=21)]
```

Code continues to access this slot as `g.global_21` or `g[21]`.

## New globals and stable allocation

Authored code can simply use `g.new_variable`. A previously unknown alias
registers a new global whose original name is `new_variable`. A `g_` prefix is
not added automatically. Use an explicit `GlobalVariable` declaration when the
original name should differ from the source alias, or when reserving a slot.

Existing reservations are retained. New globals without IDs are allocated in
name order after the highest reserved or referenced numeric slot, across the
whole project. For example, an unknown `g.global_21` reserves slot 21, so a new
global starts at 22 or later. Recording one script earlier cannot take that slot.
Global reservations may be sparse; they do not use the bounded entity-table
vacant-slot allocator. Conflicting names or slots are rejected.

Source compilation preserves prior canonical reservations even if their globals
become unused. Automatically introduced globals are persisted in IR; regenerate
source declarations or declare their reservations explicitly when distributing
source alone and preserving slots of globals removed from code.

Global names resolve in a project compilation scope, including references cached
at module import time. They do not accumulate process-wide numeric allocations.
Failed compilation restores that scope and leaves all canonical IR files unchanged.

## IR and export

`ir0/variables.json` is a `ModuleDocument` of kind `variables`. Its records carry
`id` (numeric slot), `name` (original token or `null`), and `alias` (source
attribute or `null`). Operation parameters use symbolic original names when
known:

```json
{"type": "global", "id": "g_game_type"}
```

Unknown references retain the numeric form:

```json
{"type": "global", "index": 21}
```

The common operation encoder resolves known names and emits tag 2 with the
preserved numeric slot. This applies equally to scripts and trigger blocks.
Compilation updates canonical variable IR with the other project documents;
TXT export remains separate.

Export emits an optional `variables.txt` when variable IR exists. Unknown or gap
slots receive placeholder tokens `__interlay_global_<number>` (with collision
suffixes if needed), so later names keep their original positions. These are
generated labels, not recovered original names. An absent input file therefore
does not prevent decompilation, compilation, or export.

PK has 336 original global names. All are used across the implemented script,
mission, and presentation formats. The example verifies fourteen game-data TXT
files plus the optional global/dialogue-state name sidecars against the original snapshot.
