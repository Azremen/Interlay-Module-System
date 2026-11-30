# Quests, info pages, meshes, postfx, party templates, and music

Each format has a dedicated compiler, decompiler, transpiler, and runtime module.
Classes are discovered automatically, with optional numeric `id` and logical
`name` overrides. Generated classes retain imported IDs and are grouped
alphabetically near 200 entries per file. Export order follows IDs, not filenames.

| TXT | IR | Source class/package |
| --- | --- | --- |
| `quests.txt` | `quests.json` | `Quest`, `src/quests/` |
| `info_pages.txt` | `info_pages.json` | `InfoPage`, `src/info_pages/` |
| `meshes.txt` | `meshes.json` | `Mesh`, `src/meshes/` |
| `postfx.txt` | `postfx.json` | `PostFX`, `src/postfx/` |
| `party_templates.txt` | `party_templates.json` | `PartyTemplate`, `src/party_templates/` |
| `music.txt` | `music.json` | `Track`, `src/music/` |

All IR documents have internal version 1. Meshes and music have count-only TXT
headers; the other formats retain their original version-1 headers. Compilation
updates canonical IR; exporting TXT remains separate. Absent packages preserve
imported documents, empty packages clear their tables subject to link validation,
and invalid source leaves all canonical documents unchanged.

## Quests and info pages

```python
from interlay.quests import Quest
from interlay.info_pages import InfoPage
from interlay.header_quests import qf_show_progression


class deliver_supplies(Quest):
    display_name = "Deliver supplies"
    description = "Bring supplies to the settlement."
    flags = qf_show_progression


class introduction(InfoPage):
    title = "Introduction"
    text = "First line\nSecond line"
```

Names/titles default to the logical class name, descriptions/page text to `.`.
These inline fields must be nonempty text; they do not automatically register
strings or quick strings. TXT encodes spaces with underscores and line breaks
with carets. Export adds `qst_` and `ip_` to logical IDs.

Quests use the existing `quest` operation tag. Info pages have no tagged operation
reference type; no new engine tag is invented.

## Meshes

```python
from interlay.meshes import Mesh
from interlay.header_meshes import render_order_plus_1


class panel(Mesh):
    resource = "panel_mesh"
    flags = render_order_plus_1
    translation = (0, 0, 0)
    rotation = (0, 0, 0)
    scale = (1, 1, 1)
```

Transforms contain exactly three numeric components. Decompiled values preserve
their original numeric tokens, including exponent notation and signed zero.
Resource tokens retain underscores; authored resource spaces use the SDK's TXT
encoding. Mesh references use the existing `mesh` tag. Presentation backgrounds
accept mesh classes or named/numeric mesh references and preserve unknown raw IDs.

## Post-processing

```python
from interlay.postfx import PostFX
from interlay.header_postfx import fxf_highhdr


class daylight(PostFX):
    flags = fxf_highhdr
    tonemap_operator = 0
    params1 = (128, 1.05, 1.45, 9.17)
    params2 = (0.96, 1.13, 1.13, 0.19)
    params3 = (1, 1, 2, 1)
```

The three parameter vectors each have four components. Flags and operator values
remain integers; unknown operator values and flag bits are preserved. No named
shader interpretation is imposed, and postfx does not introduce an operation tag.
Export adds the `pfx_` prefix.

## Party templates

```python
from interlay.party_templates import PartyTemplate, TroopStack
from interlay.header_parties import pf_disabled, pmf_is_prisoner, merchant_personality
from interlay.refs import troop, map_icon, faction


class patrol(PartyTemplate):
    display_name = "Patrol"
    icon = map_icon[0]
    flags = pf_disabled
    menu = 0
    faction = faction[0]
    personality = merchant_personality
    stacks = [TroopStack(troop[0], min_count=2, max_count=5),
              None, TroopStack(troop[1], flags=pmf_is_prisoner)]
```

Typed troop, icon, menu, and faction classes can replace manager references.
Unresolved symbolic names fail
before publication. Menu zero retains its default/no-menu sentinel.

The icon occupies the low eight packed flag bits. Source keeps `icon` and
`flags` separate: flags must leave those bits clear and the icon index must fit
0Ã¢â‚¬â€œ255. Unknown high bits remain intact. SDK constants and `carries_goods` /
`carries_gold` helpers live in the standalone `header_parties` module; gold
packing uses integer division under Python 3.

There are exactly six serialized stack slots. Source may omit trailing empty
slots, while `None` preserves interior gaps. `TroopStack` fields are `troop`,
`min_count`, `max_count`, and `flags`; counts satisfy 0 <= minimum <= maximum.
Repeated stacks remain ordered and are not merged. The `party_template` manager
and class references use the existing `party_tpl` tag. Export adds `pt_`.

## Music

```python
from interlay.music import Track
from interlay.header_music import mtf_module_track, mtf_sit_town, mtf_sit_travel


class settlement_theme(Track):
    filename = "settlement.ogg"
    flags = mtf_module_track | mtf_sit_town
    continue_flags = mtf_sit_travel
```

Authored `continue_flags` are additional flags, following the original module
system: export writes `flags | continue_flags` as the third TXT column.

TXT stores only filenames, start flags, and the combined continuation mask. It
does not retain original source identifiers or distinguish overlapping original
flag contributions. Decompilation therefore emits `continuation_mask` explicitly,
preserving the raw third column even when it does not contain all start bits.
Use either `continuation_mask` or nonzero `continue_flags`, not both.

Generated logical track names derive from filenames with collision suffixes;
they are not claimed to be recovered source identifiers. Numeric IDs preserve
track identity. Duplicate filenames remain distinct tracks. Tracks use the
existing `track` tag and no TXT identifier prefix is added.

## Verification

PK supplies 384 meshes, nine postfx presets, one party template, and 71 tracks.
Its quest and info-page tables are empty, so nonempty generic fixtures test them.
Regression cases cover all six round trips and fresh source builds, linked
presentation backgrounds, named references, duplicate tracks, raw continuation
masks, six-slot gaps, SDK packing, numeric-token preservation, oversized source
groups, malformed input, and atomic failure recovery.
