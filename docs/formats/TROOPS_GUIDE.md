# Troops

Interlay supports the standard `troopsfile version 2` record format. Troops are
generic records: the decompiler does not classify their roles, recognize module
names, or impose special rules on particular records or ranges.

```python
from interlay.troops import Troop, Attributes, WeaponProficiencies, tf_hero
from interlay.refs import item, faction, skill


class example_unit(Troop):
    display_name = 'Example unit'
    plural_name = 'Example units'
    flags = tf_hero
    faction = faction[0]
    inventory = [item[3], item[7]]
    attributes = Attributes(strength=12, agility=10, intelligence=8, charisma=6, level=5)
    proficiencies = WeaponProficiencies(one_handed=100, archery=80)
    skills = {skill[24]: 3, skill[25]: 2}
```

The source identifier defaults to the class name. An optional `name` override
preserves imported identifiers that need a different Python class name.
`display_name` and `plural_name` are separate human-readable inline fields,
not declarations in `strings.txt` or `quick_strings.txt`. Export adds `trp_`.

## Numeric IDs, slots, and alphabetical files

Decompilation preserves every record's numeric `id`, including records with no
inventory, stats, or faces. No record is removed or given a special interpretation
because its name looks like a marker, array, or helper.

Source files are sorted alphabetically by original identifier, case-insensitively,
using the same grouping as scene props and texts. The soft target is 200 classes;
adjacent initial-letter groups stay together where practical, and oversized
letter groups split into balanced chunks. For example:

```text
src/troops/
  __init__.py
  troops_a_t.py
```

PK's 51 troops fit in one file. Source organization does not change numeric IDs
or export order. User-authored files may group classes differently. Omitted IDs
use the existing vacant-slot allocator; no module-specific fixed-ID rules are
added. Source authors should retain imported IDs when preserving existing
numeric relationships.

Runtime troop slots are not serialized in `troops.txt`. They remain operation
arguments in script and trigger IR, for example:

```python
# Inside an operation block, with example_unit discovered by the compiler:
troop_set_slot(example_unit, 12, 99)
troop_get_slot(l.value, example_unit, l.index)
```

Only tagged troop references are resolved to names. Plain integers, slot indices,
and stored values are preserved as supplied. The decompiler does not infer slot
schemas, initialize arrays, reconstruct module constants, or reorder ranges.

## Record fields

| Source field | Behavior |
| --- | --- |
| `id`, `name` | Optional numeric position and logical-name override |
| `display_name`, `plural_name` | Inline names; default to the logical name/display name |
| `image` | Inline portrait token; default `'0'` |
| `flags` | Integer bitfield; known `tf_*` names and unknown bits are preserved |
| `scene_entry` | Raw packed scene/entry integer; `entry(n)` packs the entry portion |
| `reserved` | Raw reserved integer, preserved |
| `faction` | Numeric faction reference or raw index |
| `upgrade_troops` | Up to two raw or typed troop targets, padded with zero |
| `inventory` | Up to 64 ordered item entries/slots, padded with empty slots |
| `attributes` | `Attributes`, an exact field dictionary, or a packed integer |
| `proficiencies` | `WeaponProficiencies`, an exact field dictionary, or a packed integer |
| `skills` | Numeric skill-level mapping, packed integer, or six raw skill words |
| `face_1`, `face_2` | Unsigned 256-bit face codes, default zero |

Attributes use five bytes: strength, agility, intelligence, charisma, and level.
Proficiencies use seven ten-bit values: one-handed, two-handed, polearm, archery,
crossbow, throwing, and firearm. Skills preserve all six 32-bit words, equivalent
to 48 four-bit skill levels. Skill names are not guessed from another module's
headers. Item inventory references can use discovered Item classes or named
`item[...]` references; unsupported faction/skill tables use numeric references.

An inventory preserves positional gaps, repeated items, and modifiers:

```python
from interlay.troops import InventorySlot

inventory = [
    item[3],
    -1,
    InventorySlot(item[7], modifier=9),
]
```

Generated source omits only trailing default empty slots; compilation restores
the fixed 64 positions. An empty slot with a nonzero modifier is preserved.
Faces are rendered as full hexadecimal values and exported as the original
four-word halves. The no-upgrade sentinel zero remains zero; nonzero known
upgrade IDs become named references. Out-of-table numeric references remain raw.

## IR and compilation

Troops have dedicated compiler, decompiler, and transpiler modules. The catalog
in `src/catalog.py` connects these to the project coordinators alongside the
other formats. `src/compiler/troops.py` owns field validation, source compilation,
packed-stat helpers, metadata references, and TXT encoding. Alphabetically
grouped source syntax is unchanged.

`ir0/troops.json` is a `ModuleDocument` of kind `troops`, version 2. It stores all
record fields, a complete 64-slot inventory, named attribute/proficiency fields,
six skill words, two face integers, and typed faction/upgrade references.

The project loader discovers concrete `Troop` classes before recording any
operation blocks. Imported aliases do not duplicate records; multiple classes
may share a source file. A discovered class or `troop['example_unit']` can be used
as a typed operation argument. The common linker encodes tag 5 with its numeric ID.

Compilation updates canonical troop IR with the other validated project
documents. Invalid metadata, conflicting IDs, or unknown symbolic upgrades leave
previous canonical files unchanged. TXT export remains a separate step. Versions
other than `troopsfile version 2` are rejected explicitly.

The generic regression fixtures use arbitrary troop names, slot operations,
inventory modifiers and gaps, nonzero scene/upgrade fields, and large face values.
PK is an additional full-file reconstruction fixture, not a decompiler profile.

Faction fields now accept faction classes or named manager references. Skill
mappings accept skill classes and named references, resolving IDs before packing.
When accompanying faction/skill tables exist, generated troop source uses their
names; missing tables or unknown indices stay numeric. Imported skill positions
must be kept to preserve engine effects. See the [world tables guide](WORLD_TABLES_GUIDE.md).
