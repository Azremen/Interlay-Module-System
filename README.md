# Interlay Module System

Interlay is a Python-based toolchain for **Mount & Blade: Warband** module
development. It turns compiled module TXT files into structured data and editable
Python source, then compiles that source back into game data.

The source is designed for modders and AI coding assistants to work with:
named classes, explicit references, reusable operation blocks, and ordinary
Python functions that generate module content. The same workflow supports
reconstructing existing modules and writing new content.

## What source looks like

```python
from interlay.script import Script
from interlay.ops import display_message, eq, store_script_param
from interlay.logic import try_begin
from interlay.vars import l


class script_show_welcome(Script):
    def run(self):
        store_script_param(l.enabled, 1)

        with try_begin():
            eq(l.enabled, 1)
            for message in ("Welcome!", "Choose your equipment."):
                display_message(message)
```

Here, `try_begin` and `eq` produce a condition evaluated by Warband. The Python
`for` runs during compilation and emits two `display_message` operations.
Inline text registers quick strings automatically.

Scripts and triggers share this operation syntax. Mission templates,
presentations, and scene props can attach reusable trigger classes. Other
records, such as troops, items, sounds, and factions, use explicit declarations
with typed references. Source files can contain multiple definitions, and
authors can use Python functions and loops to build reusable macros.

## The workflow

```text
Module TXT → decompile → IR0 → generate Python → edit source
                         ↑                         |
                         └──────── compile ────────┘
                         |
                       export
                         ↓
                    Module TXT
```

**IR0 is the canonical project data:** JSON documents holding records, typed
references, and operation blocks. Successful Python compilation updates those
documents. Export is a separate step that writes game TXT files.

Decompilation retains numeric IDs and available names so the compiled data can
be reconstructed. Generated files are organized for reading and editing while
IDs preserve table order. Original comments, local variable names, and Python
macros generally cannot be recovered from compiled TXT files.

A typical project looks like this:

```text
MyMod/
  input/       Imported TXT snapshot for comparison
  ir0/         Canonical project documents
  src/         Editable Python definitions and macros
  interlay/    Portable runtime helpers copied by the GUI
  output/      Exported module TXT files
```

## Getting started

Use **Python 3.10 or newer**. The toolchain uses the Python standard library;
the GUI also requires Tkinter. Run commands from the repository root.

### GUI

```powershell
python -m src.gui.app
```

1. Choose **Create Project → From TXT** and select an existing module folder
   containing `module.ini` and its TXT files.
2. Generate editable source with **Transpile → Python**.
3. Edit the definitions under the project's `src/` folder.
4. Use **Compile → IR0** and **Build → TXT**, or **Compile + Build** for both.

The GUI copies supported inputs and available name sidecars into the project.
**Open Project** loads an existing Interlay project.

### Command line

Replace `path/to/module` with a module folder. These commands operate on complete
project directories:

```powershell
python -m src.decompiler.module "path/to/module" "projects/MyMod/ir0"
python -m src.transpiler.module "projects/MyMod/ir0" "projects/MyMod/src"
python -m src.compiler.source "projects/MyMod/src" "projects/MyMod/ir0"
python -m src.compiler.module "projects/MyMod/ir0" "projects/MyMod/output"
```

The CLI reads the supplied module folder directly. Keep the original inputs as
your comparison baseline; the GUI creates the `input/` snapshot for you. CLI
compilation uses the runtime in this checkout.

## Current coverage and verification

All **31 in-scope TXT files** in the tested Native and Persistent Kingdoms modules
have reconstruction pipelines. Coverage includes scripts, texts, standalone
triggers, mission templates, presentations, menus, dialogues, troops, items,
factions, skills, parties, scenes, audio, animations, visual records, and world-map
geometry. See the [format coverage table](docs/FORMAT_COVERAGE.md) for filenames
and their source/IR locations.

Both modules reproduce all 31 supported files through generated source,
including builds starting from empty IR directories. Native preserves all
**920,229 byte tokens**, including legacy text bytes and repeated identifiers.
The repository also has **92 passing tests** covering individual formats,
cross-format references, source generation, and project services.

These checks establish data reconstruction fidelity. In-game behavior has not
been tested. SceneObj binaries and other referenced assets remain external;
`game_variables.txt` is independent configuration outside module-system scope.

The opcode catalog includes the supplied WSE2 SDK's operations and extended
signatures. SDK constants are available in the corresponding `interlay.header_*`
modules and `interlay.triggers`; see [WSE2 source support](docs/source/WSE2.md).
These definitions preserve operation data; they do not provide WSE2 or validate
runtime compatibility.

## Working with AI assistants

Start with [Design intent](DESIGN_INTENT.md), then the
[AI implementation guide](AI_MODULE_SYSTEM_GUIDE.md) and
[pipeline architecture](docs/architecture/PIPELINE.md). Design intent records
deliberate choices that should guide proposed changes.

The main contracts are:

- Python `if` and `for` generate content at build time. Game-time logic uses
  operation and block helpers.
- Source compilation updates canonical IR0; TXT export remains separate.
- Keep imported IDs when preserving existing numeric relationships. Authored
  definitions can omit IDs to fill available positions.
- Use explicit imports and references. Decompiled output preserves data;
  authors and AI assistants can refactor repetition into macros afterward.
- Keep decompilation module-independent. Native and PK are verification inputs;
  record names do not define special semantic roles.
- Reuse the shared operation, linking, allocation, and source-layout machinery.
  Each format owns its parsing, validation, and representation.

The [documentation index](docs/README.md) links to each source API. Consult the
implementation and tests before introducing a new convention.

## Development

| Location | Responsibility |
| --- | --- |
| [`src/interlay/`](src/interlay/) | Portable source types, operations, variables, and SDK helpers |
| [`src/ir0/`](src/ir0/) | Canonical document and operation models |
| [`src/decompiler/`](src/decompiler/) | Module TXT parsing |
| [`src/transpiler/`](src/transpiler/) | Python source generation |
| [`src/compiler/`](src/compiler/) | Source recording, validation, and TXT encoding |
| [`src/catalog.py`](src/catalog.py) | Supported formats and explicit handler references |
| [`src/project/`](src/project/) | Loading, linking, file I/O, and project inventory |
| [`tests/`](tests/) | Format and project integration tests |

Run the test suite from the repository root:

```powershell
python -m unittest discover -s tests -q
```

For extensions, follow [Adding a format](docs/ADDING_A_FORMAT.md). For source
editing and project workflows, start with the [documentation index](docs/README.md).
