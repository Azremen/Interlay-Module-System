# Interlay Module System Guide

Welcome to the **Interlay Module System**, a modern toolchain for Mount & Blade modding. This guide will help you set up your own project and understand the workflow for creating and managing mods using Python and JSON-based intermediate representation (IR0).

---

## ðŸ–¥ï¸ GUI Application

The easiest way to use Interlay is through the **GUI application**. It handles all toolchain steps for you with simple button clicks.

### Launching the GUI

```powershell
# From the Interlay-Module-System root folder:
python -m src.gui.app
```

### Key Features

| Feature              | Description                                                                   |
|----------------------|-------------------------------------------------------------------------------|
| **Create Project**   | Start a new mod project from an existing IR0 JSON or from raw TXT files.     |
| **Open Project**     | Open an existing Interlay project folder.                                     |
| **Transpile â†’ Python**| Convert IR0 to editable Python scripts.                                      |
| **Compile â†’ IR0**    | Compile your Python scripts back into IR0 format.                            |
| **Build â†’ TXT**      | Export all supported TXT tables present in project IR.                             |
| **Compile + Build**  | One-click to compile Python and build TXT in sequence.                       |
| **Open Folder**      | Quickly open the `src/` folder in your file explorer.                |

### GUI Workflow

1. **Create Project**: Click "Create Project" and choose:
   - **From IR0 JSON**: Select a recognized IR document; accompanying project documents are copied too.
   - **From TXT (âš ï¸)**: Choose a module folder; all supported TXT tables and available optional sidecars are imported.

2. **Transpile**: Once your project has supported IR, click **"Transpile â†’ Python"** to generate editable Python scripts in `src/scripts/`.

3. **Edit**: Modify the Python scripts in your favorite code editor. The `interlay` runtime library is automatically copied to your project folder.

4. **Compile + Build**: When you're ready, click **"Compile + Build"** to:
   - Compile your Python scripts back into IR0.
   - Export all supported project tables into your `output/` folder.

5. **Deploy**: Copy the generated supported TXT files from `output/` to your module copy.

---

## ðŸ“ Project Structure

When you create a project via the GUI, the following folder structure is created:

```text
/MyModProject
  /input/       # (Optional) Raw TXT files if starting from game files
  /ir0/         # Canonical project IR documents
  /src/
    /scripts/   # Your Python script classes
    /texts/     # String and QuickString declarations
  /interlay/    # Runtime library (auto-copied)
  /output/      # Supported TXT outputs
```

---

## ðŸ Writing Scripts in Python

The transpiler generates Python classes using the **Interlay Runtime**. Here's an example based on the `game_enable_cheat_menu` script:

```python
from interlay.ops import store_script_param, assign, eq
from interlay.logic import try_begin, else_try
from interlay.vars import l, g
from interlay.script import Script

class script_game_enable_cheat_menu(Script):
    def run(self):
        store_script_param(l.input, 1)
        
        with try_begin():
            eq(l.input, 0)
            assign(g.cheat_mode, 0)
        with else_try():
            eq(l.input, 1)
            assign(g.cheat_mode, 1)
```

### Key Components
- **`l` (Local)**: Local variables (`l.input`, `l.agent_id`).
- **`g` (Global)**: Global variables (`g.cheat_mode`).
- **`reg` (Register)**: Integer registers (`reg.r0`, `reg.r1`).
- **`ops`**: M&B operations (`assign`, `eq`, `display_message`).
- **`logic`**: Control flow (`try_begin`, `else_try`, `this_or_next`).
- **`n` (Negation)**: Negate operations (`n.eq(l.val, 1)`).
- **`refs`**: Entity references (`item.sword_id`, `troop.player`).

String-register and WSE2 float-register operands use plain numeric slot indices,
for example `str_store_string(0, "Hello")` and `fadd(0, 1, 2)`. There are no
`s0` or `fp0` constants or dedicated string/float register managers. `reg.r0`
encodes an integer-register reference and is not a string/float slot alias.

---

## ðŸ› ï¸ Advanced: CLI Usage

If you prefer command-line tools, here are the core commands:

```powershell
# Decompile TXT â†’ IR0
python -m src.decompiler.module <module_root> <output_ir0_dir>

# Transpile IR0 â†’ Python
python -m src.transpiler.scripts <scripts.json> <output_dir/>

# Compile Python â†’ IR0
python -m src.compiler.scripts_py <scripts_folder> <output_scripts.json>

# Build IR0 â†’ TXT
python -m src.compiler.module <project_ir0_dir> <output_dir>
```

### Example for Multi-Project Setup

```powershell
# Decompile full module
python -m src.decompiler.module projects/MyMod/input projects/MyMod/ir0

# Transpile
python -m src.transpiler.scripts projects/MyMod/ir0/scripts.json projects/MyMod/src/

# Compile
python -m src.compiler.scripts_py projects/MyMod/src/scripts projects/MyMod/ir0/scripts.json

# Build
python -m src.compiler.module projects/MyMod/ir0 projects/MyMod/output
```


For declaration fields, automatic quick strings, localization, and grouped text files, see the [Texts Guide](../formats/TEXTS_GUIDE.md). Python compilation updates canonical scripts/texts IR; TXT export remains a separate step.
