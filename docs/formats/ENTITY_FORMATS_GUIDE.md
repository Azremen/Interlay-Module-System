# Shared record pipeline

Each entity format has its own file under `src/compiler/`, `src/decompiler/`,
and `src/transpiler/`. A small catalog in `src/catalog.py` records filenames,
versions, source classes, reference types, and explicit handlers. Parsing,
source conversion, field validation, and rendering belong to the format files.
Shared operation and source-layout helpers contain no format-name dispatcher.

These codecs are generic: no module profiles, project-constant imports,
semantic role inference, or recovered macros.

Native repeats some item TXT identifiers. Each numeric item keeps a unique
logical source name; repeated exported identifiers are retained in the optional
`Item.identifier` field (without `itm_`). The compiler resolves references using
logical names and numeric slots, and exports the original identifier. No item is
deduplicated. Generated suffixes also avoid colliding with real item names.

| TXT | Canonical IR | Source base/package | Supported version |
| --- | --- | --- | --- |
| `troops.txt` | `troops.json` | `Troop`, `src/troops/` | `troopsfile version 2` |
| `mission_templates.txt` | `mission_templates.json` | `MissionTemplate`, `src/mission_templates/` | `missionsfile version 1` |
| `presentations.txt` | `presentations.json` | `Presentation`, `src/presentations/` | `presentationsfile version 1` |
| `scene_props.txt` | `scene_props.json` | `SceneProp`, `src/scene_props/` | `scene_propsfile version 1` |
| `item_kinds1.txt` | `items.json` | `Item`, `src/items/` | `itemsfile version 3` |
| `map_icons.txt` | `map_icons.json` | `MapIcon`, `src/map_icons/` | `map_icons_file version 1` |
| `tableau_materials.txt` | `tableau_materials.json` | `Tableau`, `src/tableau_materials/` | Count-only TXT header |
| `menus.txt` | `menus.json` | `Menu`, `src/menus/` | `menusfile version 1` |
| `conversation.txt` | `dialogues.json` | `Dialogue`, `src/dialogues/` | `dialogsfile version 2` |
| `sounds.txt` | `sounds.json` | `Sound`, `src/sounds/` | `soundsfile version 3` |
| `actions.txt` | `animations.json` | `Action`, `src/animations/` | Count-only TXT header |

Every concrete record class has an optional numeric `id` and an optional `name`
override. The default logical name is the class name. Imported classes do not
create duplicate records, and multiple classes may share a file. Decompilation
preserves numeric positions. Omitted source IDs use the existing vacant-slot
allocator, independently for each table.

Each format compiler exposes `compile_source`, `validate_record`,
`metadata_references`, `operation_blocks`, and its TXT compiler class. Its
parser exposes `scan_ids` and a decompiler class; its writer exposes a
transpiler class. See [Adding a format](../ADDING_A_FORMAT.md) for the contract.
The project coordinators allocate and link all tables before recording bodies.

Shared operation recording and encoding remain unchanged. Troop inventories
and mission item overrides use the same item map as operation parameters.
All entity maps are allocated before recording any source operation blocks.
An absent source package preserves existing IR; an empty package rebuilds that
table as empty, subject to reference validation. Source compilation publishes
validated canonical IR documents together; TXT export is a separate command.

Scripts, text resources, standalone trigger tables, and variable metadata keep
their dedicated document APIs. They share operations, IDs, and linking where
applicable, while entity records use the common registry above.

Sounds have two explicit tables and their own [source guide](SOUNDS_GUIDE.md).

## Alphabetical organization and headers

Items, map icons, tableaus, menus, dialogues, and troops are grouped alphabetically by logical identifier,
case-insensitively, near 200 records per file. Adjacent initial letters stay
together where practical; oversized letter groups split into balanced chunks.
The shared implementation is `src/transpiler/files.py`. Numeric IDs, not file
or class order, determine export order. Generated initializers are empty and
references import defining modules directly.

Mission templates and presentations retain one file per owner with handlers
inside their own folders. Scene props retain one file per triggered prop and
alphabetical groups for props without handlers. Registry routing preserves
these established source layouts. See the corresponding format guides for
their fields and helper APIs.

Items and icons use local `SimpleTrigger` classes above their records. Exact
handlers shared by multiple records of one format live in that format's
`common_triggers.py`. Repeated attachment entries remain in order. Empty common
files are not generated. Tableaus, menus, and dialogues have operation methods;
menu options remain an explicitly ordered attachment list.

Bundled SDK modules expose the original constant/helper names:

- `interlay.header_items`: item flags, capabilities, mesh flags, packed-stat helpers.
- `interlay.header_item_modifiers`: modifier indices and bit masks.
- `interlay.header_map_icons`: icon flags.
- `interlay.header_game_menus`: menu flags and `menu_text_color`.
- `interlay.header_dialogs`: speaker flags and packing constants.

These modules contain no project `module_*` or `header_common` dependency.
There is no empty tableau header wrapper: tableau operations use `interlay.ops`
directly. Unknown numeric flags and reserved bits remain representable.

## Items

```python
from interlay.items import Item, ItemMesh, ItemStats
from interlay.header_items import itp_type_one_handed_wpn, itc_longsword


class example_sword(Item):
    display_name = 'Example sword'
    plural_name = 'Example swords'
    meshes = [ItemMesh('sword_mesh')]
    flags = itp_type_one_handed_wpn
    capabilities = itc_longsword
    value = 100
    modifier_bits = 0
    stats = ItemStats(weight=1.25, abundance=100, weapon_length=90)
    factions = []
    triggers = []
```

Mesh entries preserve resource names and their raw modifier/mesh flags. Named
stats preserve the TXT columns: weight, abundance, head/body/leg armor,
difficulty, hit points, speed rating, missile speed, weapon length, maximum
ammo, and packed thrust/swing damage. No item-type-specific stat interpretation
is inferred. Display/plural names are inline text, separate from string tables.

Authored `stats` may instead be a packed integer built with SDK helpers such as
`weight(1.25) | abundance(100) | swing_damage(20, cut)`. Compilation uses the
original getters, including their masking/overlapping-field behavior. Decompiled
source uses `ItemStats` directly, preserving the actual exported columns without
trying to reconstruct an original packed expression.

Simple-trigger attachments accept classes or configured instances, including
macros returning instances. Faction restrictions are ordered numeric faction
references until that table has its own symbol support. Item classes and
`item['example_sword']` work in operation parameters, troop inventories, and
mission spawn equipment. Their IDs export with tag 4 in operations and without
tags in metadata fields.

## Map icons

```python
from interlay.map_icons import MapIcon
from interlay.header_map_icons import mcn_no_shadow


class example_icon(MapIcon):
    flags = mcn_no_shadow
    mesh = 'village_mesh'
    scale = 0.25
    sound = 0
    offset = (0.0, 0.0, 1.5)
    triggers = []
```

Icon TXT identifiers have no `icon_` prefix; export preserves this format rule.
Mesh is a resource name. Sound is a numeric sound reference or index. Scale and
all three offsets are preserved. Operation references use tag 18.

Weight, scale, and offset fields accept numeric values or numeric-token strings.
Decompiled source retains token strings such as `'0'`, `'0.000000'`, or `'1e-1'`
so exact token reconstruction is possible. Authored numeric values use six
decimal places. NaN, infinity, booleans, whitespace, and malformed tokens fail
validation. These fields do not register quick strings.

## Tableaus

```python
from interlay.tableau_materials import Tableau
from interlay.ops import cur_tableau_set_background_color


class example_tableau(Tableau):
    material = 'texture_material'
    flags = 0
    width = 256
    height = 256
    min_x = -128
    min_y = 0
    max_x = 128
    max_y = 256

    def run(self):
        cur_tableau_set_background_color(0xffeeeeee)
```

Material is a resource name. Bounds, dimensions, flags, and the complete drawing
block are preserved. The source recorder is the script recorder. A tableau
class or `tableau['example_tableau']` is a tag-24 operation reference. TXT export
uses `tab_` identifiers and a count-only header.

## Menus and options

```python
from interlay.menus import Menu, MenuOption
from interlay.header_game_menus import mnf_enable_hot_keys
from interlay.ops import eq, display_message


class choose_option(MenuOption):
    name = 'choose'
    text = 'Choose this option'
    door = '.'

    def conditions(self):
        eq(1, 1)

    def run(self):
        display_message('Selected')


class example_menu(Menu):
    flags = mnf_enable_hot_keys
    text = 'Make a choice'
    mesh = 'none'
    options = [choose_option]

    def run(self):
        pass
```

Menu `run()` is the entry operation block. Each option has its own conditions,
consequences (`run`), text, identifier, and door token. Options may be classes
or instances; instances accept `conditions=` and `run=` callback functions.
Order and repeated options/identifiers are preserved. Menu and option text are
inline fields, not automatically string-table declarations. Inline operation
arguments still use the shared quick-string mechanism.

Menu references use tag 12. Export adds `menu_` and `mno_` prefixes. SDK color
packing is available through `menu_text_color`; generated code uses it when
appropriate. Option classes are local attachments, not globally discovered
menus or standalone triggers.

## Dialogue lines and optional state names

```python
from interlay.dialogues import Dialogue, DialogueState, Speaker
from interlay.header_dialogs import anyone, plyr

entry_state = DialogueState(name='entry', id=0)
exit_state = DialogueState(name='exit', id=1)


class example_line(Dialogue):
    localization = 'entry:exit'
    speaker = anyone | plyr
    input_state = 'entry'
    output_state = 'exit'
    text = 'Continue.'
    voice = ''

    def conditions(self):
        pass

    def run(self):
        pass
```

Each row keeps a numeric ID because scan order affects dialogue behavior.
`localization` is the exact unprefixed `dlga_` key; it may repeat across rows.
Logical class names are unique source organization, independent of localization.
The decompiler preserves conditions, consequences, raw packed speaker values,
state numbers, text, and voice-over tokens. Empty text/voice use the format's
`NO_TEXT` / `NO_VOICEOVER` sentinels on export. Dialogue rows have no tagged
operation-reference type.

Speaker may be an already packed integer, a troop reference, or
`Speaker(troop_reference, flags=..., other_troop=...)`. The latter follows the
SDK's troop/party-template and other-speaker packing. Decompiled code retains
the packed value rather than guessing its original expression.

`dialog_states.txt` is optional name metadata. When present, names and positions
are preserved in dialogue IR metadata and generated `DialogueState` declarations
in alphabetical `states_*.py` files. Declarations are collected automatically;
no initializer or registration list is needed. Names may be used in line fields.
Without that metadata, raw numeric state fields still decompile and compile.
No built-in state list or module-specific state rules are injected.
Names are single-line labels and may contain spaces. Blank positions and
duplicate labels are rejected rather than shifting or merging state IDs.

New state declarations without IDs append after known or referenced numeric
positions. Optional state-file export fills unknown gaps with explicit generated
placeholder names rather than shifting later states. Conflicting metadata fails
validation. As with global names, a supplied sidecar must belong to the same build.

## Compilation, evidence, and examples

The normal project commands and GUI paths discover all supported classes before
recording operation blocks. New types link alongside scripts, troops, missions,
presentations, scene props, globals, and texts. Unknown supported symbolic
references and invalid metadata fail before canonical IR publication. All
supported documents are staged together; TXT export is a separate step.

```powershell
python -m src.decompiler.module <module_folder> <project>/ir0
python -m src.transpiler.scripts <project>/ir0/scripts.json <project>/src
python -m src.compiler.scripts_py <project>/src/scripts <project>/ir0/scripts.json
python -m src.compiler.module <project>/ir0 <project>/output
```

PK supplies 1,010 items and 49 tableaus. Its icon, menu, and dialogue tables are
empty. Nonempty generic fixtures therefore verify all five formats, metadata,
cross-format references, callbacks, duplicate options/localization keys, optional
state names, oversized alphabetical groups, original ID order, fresh builds
without imported IR, and failure recovery.

The PK project includes `examples/operation_records_project/`, a separately
buildable nonempty source example covering all five APIs and the SDK headers.
The main reconstruction verifies thirty-one TXT outputs: twenty-nine game-data files
and the two optional name sidecars. These are data-reconstruction checks; game
runtime behavior has not been tested.
