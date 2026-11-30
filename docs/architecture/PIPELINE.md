# Pipeline architecture

The project has four distinct actions:

```text
Module TXT -- decompile --> canonical IR0 -- transpile --> Python source
                                 ^                           |
                                 +--------- compile ---------+
                                 |
                                export
                                 v
                            Game TXT output
```

## Ownership

| Area | Responsibility |
| --- | --- |
| `compiler/<format>.py` | Source fields, validation, metadata references, operation blocks, TXT encoding |
| `decompiler/<format>.py` | TXT parsing and lightweight numeric-ID/name scanning |
| `transpiler/<format>.py` | Format-specific Python classes, imports, and layout choices |
| `interlay/` | Standalone source types, operations, variables, references, SDK constants |
| `ir0/` | Canonical documents, text behavior, typed operations, ID allocation |
| `catalog.py` | Filenames, handlers, IR ownership, source packages, backlog inventory |
| `project/` | Source import isolation, symbol maps, transactional IR publication, paths, inventory |

Shared mechanics live in each stage's `operations.py` and `trigger_blocks.py`.
Source writers also share alphabetical grouping, exact-trigger sharing,
declaration naming, and tracked file publication. Shared helpers receive data or
configuration; they do not dispatch on entity-format names.

## Project actions

- `ModuleDecompiler.decompile(ir0_dir)` reads the module folder, builds symbol
  indexes without recursively parsing operation bodies, and invokes its parsers.
- `transpile_module(ir0_dir, source_dir)` establishes script, text, and global
  source references, then calls each applicable writer.
- `ProjectCompiler.compile_directory(source_dir, ir0_dir)` loads project modules
  once, discovers local definitions, allocates all IDs, records operation blocks,
  validates links, and publishes canonical IR together. `compile_project(root)`
  supplies the standard project paths.
- `export_module(ir0_dir, output_dir)` loads common symbol maps and encodes every
  supported present document before publishing TXT files.

The GUI invokes these same actions through their module CLIs. Established
script-anchored commands remain thin project-action entry points; script codecs
do not orchestrate other formats.

## Shared documents and source packages

Strings and quick strings have separate numeric spaces and codecs, but remain
in one `texts.json` and one `src/texts/` package. Their files are published together.
Simple/full trigger tables retain separate IR documents and one `src/triggers/`
package, also published together. Dialogue state names are optional metadata in
dialogue IR; global names live in `variables.json`.

`ENTITY_FORMATS` describes game entities. `DOCUMENT_FORMATS` contains world-map
geometry, whose plain `MapGeometry` declaration has no entity ID or operation tag.
`ALL_FORMATS` supplies shared routing. Format-owned document validation checks
faction matrix dimensions, skin slot limits, and the single-map constraint.

Absent source packages preserve imported documents. Present empty packages clear
their tables, subject to link validation. Invalid compilation leaves canonical IR
unchanged; publication rolls back replaced files on write failure. Numeric
references remain meaningful without optional names or unsupported tables.

## Compatibility and validation

Project source imports, JSON fields, generated layouts, ID rules, localization,
and Python macro semantics remain unchanged. The runtime can be copied and
imported without the toolchain. Internal toolchain modules are not a compatibility API.

Format tests live under `tests/formats/`; complete-project, runtime, publication,
and GUI-routing tests live under `tests/integration/`. PK supplies an additional
real-module reconstruction fixture. A matching TXT export is a data check,
not a game-runtime test.
