# WSE2 SDK source support

The opcode catalog and `interlay.ops` expose the operations from the supplied
WSE2 SDK's `header_operations_addon.py`. Existing opcode signatures describe
the SDK overrides, including additional optional parameters. Calls are recorded
as data: Interlay does not enforce operation arity or execute engine behavior.
Use a WSE2 version that implements the operations used by your module.

The supplied SDK's trigger values, anti-cheat constants, and game-key constants
are available from `interlay.triggers`. Other constants are available in the
matching `interlay.header_animations`, `header_items`, `header_particle_systems`,
`header_parties`, `header_presentations`, `header_sounds`, `header_common`,
and `interlay.scene_props` modules. `interlay.header_flora_kinds.fkf_variant`
provides the SDK's flora variant bit helper.

String-register and WSE2 float-register operands use plain numeric slot indices,
for example `str_store_string(0, "Hello")` and `fadd(0, 1, 2)`. There are no
`s0` or `fp0` constants or dedicated string/float register managers. `reg.r0`
encodes an integer-register reference and is not a string/float slot alias.

The scene-prop knockback flag overlaps the legacy use-time field. Imported
flags retain the numeric bits and render as `spr_use_time(...)`; authors may
use `sokf_weapon_knock_back_collision` explicitly where appropriate.

SDK example callbacks and presentations are module content, not automatically
added to projects. Define them explicitly when needed; preserve existing
callbacks and numeric IDs when importing a module. Flora tables, independent
configuration, assets, shaders, and engine installation remain outside the
Interlay TXT pipeline. The SDK's `process_operations_patch.py` and
`process_skins_patch.py` target the original module-system compiler, not
Interlay. Interlay preserves more than sixteen skin records; using those records
requires an engine that supports them, such as WSE2.
