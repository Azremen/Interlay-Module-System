# Factions, skills, parties, scenes, particles, skins, and maps

Each format implements TXT → IR0 → Python → IR0 → TXT through dedicated stage
modules. Compilation validates and updates canonical IR; TXT export is separate.

| TXT | IR | Source types / package |
| --- | --- | --- |
| `factions.txt` | `factions.json` | `Faction`, `src/factions/` |
| `skills.txt` | `skills.json` | `Skill`, `src/skills/` |
| `parties.txt` | `parties.json` | `Party`, `PartyStack`, `src/parties/` |
| `scenes.txt` | `scenes.json` | `Scene`, `src/scenes/` |
| `particle_systems.txt` | `particle_systems.json` | `ParticleSystem`, `src/particle_systems/` |
| `skins.txt` | `skins.json` | `Skin` and nested declarations, `src/skins/` |
| `map.txt` | `map.json` | `MapGeometry`, `MapFace`, `src/map/geometry.py` |

New IR documents have internal version 1. Entity classes have optional numeric
`id` and logical `name` overrides. Decompiled classes pin IDs and group
alphabetically near 200 per file, with consolidated imports. World-map geometry
is a separate document declaration without an entity ID or engine tag.

## Factions

```python
from interlay.factions import Faction
from interlay.refs import faction
from interlay.header_factions import max_player_rating


class merchants(Faction):
    display_name = 'Merchants'
    color = 0x5599cc
    flags = max_player_rating(75)
    coherence = 1
    relations = {faction['outlaws']: -0.5}
    ranks = ['Novice', 'Master']


class outlaws(Faction):
    pass
```

`relations` accepts a mapping or ordered target/value pairs. Targets can be
faction classes, named manager references, or numeric indices. Like the SDK,
these declarations set both directions; later numeric rows overwrite earlier
symmetric declarations. `coherence` supplies the diagonal. Other relations
default to zero; `color` defaults to `0xaaaaaa`.

TXT retains the final matrix. Decompilation therefore emits an exact named row:

```python
class merchants(Faction):
    id = 0
    relation_row = {faction['merchants']: '1.000000',
                    faction['outlaws']: '-0.500000'}
```

`relation_row` overrides only this direction after symmetric declarations.
Decompiled rows contain every column, including the diagonal, preserving
asymmetry, signed zero, and numeric spelling. IR stores complete ordered matrix
rows. Dimensions, targets, duplicates, numeric values, and rank text are checked.
Faction operation references use tag 6; TXT adds `fac_`.

## Skills and troop links

```python
from interlay.skills import Skill
from interlay.header_skills import sf_base_att_int, sf_effects_party
from interlay.troops import Troop
from interlay.refs import faction


class medicine(Skill):
    flags = sf_base_att_int | sf_effects_party
    max_level = 10
    description = 'Helps wounded companions recover.'


class healer(Troop):
    faction = faction['merchants']
    skills = {medicine: 4}
```

Skills have `display_name` (default class name), `flags`, `max_level` (default
10), and inline `description` (default `.`). The header contains generic flags,
without fixed module-specific `skl_*` or `knows_*` IDs. Export adds `skl_` to
identifiers and uses a count-only header. Skill operation references use tag 19.

Retain imported skill IDs when preserving engine behavior. Positions determine
troop packing and can have engine-defined effects; no PK-specific rules are
introduced. Troop mappings accept skill classes, named references, or numeric
indices. They pack 48 four-bit fields (levels 0–15) into six 32-bit words, leaving
the troop IR schema unchanged. Skill definition maximum levels are nonnegative
integers; they do not alter this storage layout.

Troop factions accept classes and named references too. Decompilation uses known
faction names, and troop generation uses known skill names from accompanying
skill IR. Missing tables and unknown numeric indices remain numeric.

## Parties

```python
from interlay.parties import Party, PartyStack
from interlay.refs import troop, faction, map_icon
from interlay.header_parties import pf_is_static, ai_bhvr_hold


class camp(Party):
    icon = map_icon[0]
    flags = pf_is_static
    faction = faction['merchants']
    ai_behavior = ai_bhvr_hold
    position = (17, 52.5)
    direction = 90
    stacks = [PartyStack(troop[0], count=4, wounded=1)]
```

The low eight icon bits are separate from `flags`. `menu`, `template`, `faction`,
`ai_target`, and stack troops accept typed classes or manager references.
Zero menu and AI targets remain raw default sentinels. Variable-length stacks
preserve order and duplicates, with `troop`, `count`, `wounded`, and `flags`.
Counts satisfy 0 ≤ wounded ≤ count.

Authored `direction` uses degrees. Decompiled `direction_radians` preserves the
raw TXT value. Distinct `personality` / `current_personality`, `ai_target` /
`current_ai_target`, and `position` / `current_position` / `target_position`
fields are retained; authored current fields default to initial values.
`enabled`, `record_number`, `runtime_id`, and the additional serialized
`position_z` scalar are explicit. Static module party header counts must agree.
Party operation references use tag 9; TXT adds `p_`.

## Scenes

```python
from interlay.scenes import Scene
from interlay.header_scenes import sf_generate
from interlay.refs import scene, troop


class courtyard(Scene):
    flags = sf_generate
    min_pos = (0, 0)
    max_pos = (300, 300)
    water_level = -100
    terrain_code = '0x123456'
    passages = ['', 'exit', scene['hall']]
    chest_troops = [troop[0]]
    outer_terrain = 'outer_terrain_mesh'
```

Other fields are `display_name`, `mesh`, and `body`. Passage `''` writes zero;
`'exit'` writes 100000. Known non-sentinel passages and chest troops become named
references. Unknown raw indices remain usable. Scene references use tag 10;
TXT adds `scn_`. Some modules repeat scene TXT identifiers; each numeric scene
keeps a unique logical source name (`_record` suffixes), and the repeated
exported identifier is retained in the optional `Scene.identifier` field
(without `scn_`), matching the item identifier mechanism. This pipeline handles
metadata; SceneObj binaries and referenced assets remain external files, with
no scene geometry synthesized.

## Particle systems

```python
from interlay.particle_systems import ParticleSystem
from interlay.header_particle_systems import psf_billboard_3d


class dust(ParticleSystem):
    flags = psf_billboard_3d
    mesh = 'dust_mesh'
    number = 30
    life = 2
    gravity = -0.2
    alpha = ((0, 0.7), (1, 0))
    scale = ((0, 0.1), (1, 0.5))
    emit_box = (1, 1, 0.2)
    emit_velocity = (0, 0, 1)
```

`alpha`, `red`, `green`, `blue`, and `scale` each contain exactly two
time/magnitude pairs. Emission box/velocity are three-component vectors.
Remaining scalar fields are `damping`, `turbulence_size`, `turbulence_strength`,
`emit_direction_randomness`, `rotation_speed`, and `rotation_damping`.
`number` is a nonnegative integer. Numeric spelling and unknown flags survive.
Particle operation references use tag 14; TXT adds `psys_`.

## Skins

```python
from interlay.skins import Skin, FaceKey, FaceTexture, SkinVoice, FaceConstraint
from interlay.header_skins import voice_die
from interlay.refs import sound, particle


class human(Skin):
    body = 'man_body'
    calf = 'man_calf_l'
    hand = 'm_handL'
    head = 'male_head'
    face_keys = [FaceKey(20, min_value=0.7, max_value=-0.6, text='Chin Size')]
    hair_meshes = ['man_hair_s']
    hair_textures = ['hair_blonde']
    face_textures = [FaceTexture('manface_young', color=0xffaa88,
                                hair_textures=('hair_blonde',), hair_colors=(0xffcc88,))]
    voices = [SkinVoice(voice_die, sound['man_die'])]
    skeleton = 'skel_human'
    scale = 1
    blood_1 = particle['blood']
    constraints = [FaceConstraint(1, -1, terms=((1, 0), (-1, 1)))]
```

Resource lists and nested declarations remain ordered without deduplication.
`beard_meshes` and `beard_textures` complement the hair lists. Face keys contain
index, flags, min/max values, text, and optional localization. Localization
defaults from text using SDK identifier conversion; decompiled keys pin it
without the compiler-added `skinkey_` prefix. Reversed min/max values are valid.

Voice TXT fields are textual `snd_*` tokens. Named sound references compile to
those names; unknown literal tokens stay literal. Numeric references require the
sound table. Both `blood_1` and `blood_2` accept particle references. Constraints
contain value, comparison, and ordered weight/key-index pairs. No module-specific
face-key constants are inferred. More than sixteen skin records require a
compatible engine such as WSE2; there is no invented operation tag.

## World-map geometry

```python
from interlay.map import MapGeometry, MapFace


class world_map(MapGeometry):
    vertices = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
    faces = [MapFace(terrain=15, flags=0, vertices=(0, 1, 2, 3))]
```

There is at most one geometry declaration, with no numeric entity ID. The
document pipeline discovers it separately from game entities. Vertices have
three finite numeric components. Faces preserve both integer fields and ordered
indices; polygons require at least three valid indices. TXT stores vertex count
and coordinates, then face count and rows. Large exponent spellings survive.

Generation writes explicit data to `src/map/geometry.py`. Authors can use ordinary
Python functions and loops to build it. An empty map package exports zero vertices
and faces; an absent package preserves imported IR. No geography is inferred.

## Verification

Generic fixtures cover all registered formats together, fresh source builds,
named links, macros, asymmetric relations, packed skills, nested skins, unknown
voices, passage sentinels, party state copies, polygon faces, malformed input,
and atomic failures. PK supplies 11 factions, 42 skills, one party, 31 scenes,
72 particle systems, two skins, and a map with 93 vertices and 156 faces.
All 31 in-scope TXT files are checked token for token. Gameplay is untested.
