# Interlay Module System

A Warband module toolchain: **TXT → IR0 → editable Python → IR0 → TXT**.
All 31 in-scope TXT files in the PK and Native snapshots have reconstruction pipelines;
`game_variables.txt` remains an independent configuration file outside scope.
Python runs as macros that emit game operations. Successful compilation updates
canonical project IR; exporting game TXT files is a separate action.

## Start here

- [Documentation index](docs/README.md): architecture, source APIs, and format guides.
- [Design intent](DESIGN_INTENT.md): deliberate source and data-model decisions.
- [AI implementation guide](AI_MODULE_SYSTEM_GUIDE.md): ownership and extension rules.
- [Format coverage](docs/FORMAT_COVERAGE.md): supported TXT files and remaining work.
- [Adding a format](docs/ADDING_A_FORMAT.md): implementation and verification contract.

Each format has matching modules under `compiler/`, `decompiler/`, and
`transpiler/`. Shared operations and project coordinators connect them.
Format rules stay in the format modules, with a small declarative catalog.

## Commands

Run from this repository. The GUI requires Tkinter.

```powershell
python -m src.gui.app
python -m src.decompiler.module <module_folder> <project>/ir0
python -m src.transpiler.module <project>/ir0 <project>/src
python -m src.compiler.source <project>/src <project>/ir0
python -m src.compiler.module <project>/ir0 <project>/output
python -m unittest discover -s tests -q
```

The established script-anchored commands still perform the complete project action:

```powershell
python -m src.transpiler.scripts <project>/ir0/scripts.json <project>/src
python -m src.compiler.scripts_py <project>/src/scripts <project>/ir0/scripts.json
```

## Project layout

```text
MyMod/
  input/       Original supported TXT files, used for comparison
  ir0/         Canonical JSON documents
  src/         Scripts, texts, triggers, entities, and world-map geometry
  interlay/    Standalone runtime copied by the GUI
  output/      Exported supported TXT tables
```

The existing GUI buttons use the same project coordinators. Import copies all
supported tables and available optional sidecars. Coverage does not imply
in-game validation or a complete playable-module export.
