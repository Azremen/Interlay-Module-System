# Interlay Module System Guide

Welcome to the **Interlay Module System**, a modern toolchain for Mount & Blade modding. This guide will help you set up your own project and understand the workflow for creating and managing mods using Python and JSON-based intermediate representation (IR0).

---

## 🚀 Getting Started

### 1. Repository Structure
The Interlay system is designed to act as a bridge between the game's `.txt` files and modern programming tools.
- `src/decompiler/`: Converts game `scripts.txt` into **IR0** (JSON).
- `src/transpiler/`: Converts **IR0** into readable **Python classes**.
- `src/compiler/`: Converts **IR0** back into game-ready `scripts.txt`.
- `src/interlay/`: The runtime library providing Python syntax support (`ops`, `vars`, `refs`).

### 2. Setting Up Your First Project
To create a new project, follow these steps:

1. **Clone the Toolchain**: Clone this repository to your local machine.
2. **Setup Project Folders**: Create a folder for your mod (e.g., `projects/MyMod`) with the following subfolders:
   - `input/`: Original `.txt` files from the game module.
   - `ir0/`: Where the JSON intermediate data will be stored.
   - `src/`: Where your Python scripts will live.
   - `output/`: Where compiled game files will be generated.
3. **Decompile the Module**:
   ```powershell
   python -m src.decompiler.scripts projects/MyMod/input/ projects/MyMod/ir0/ir0.json
   ```
4. **Generate Python Scripts**:
   ```powershell
   python -m src.transpiler.scripts projects/MyMod/ir0/ir0.json projects/MyMod/src/
   ```
5. **Compile Python to IR0**:
   ```powershell
   python -m src.compiler.scripts_py projects/MyMod/src/scripts projects/MyMod/ir0/compiled_ir0.json
   ```
6. **Build Game Files**:
   ```powershell
   python -m src.compiler.scripts projects/MyMod/ir0/compiled_ir0.json projects/MyMod/output/scripts.txt
   ```

---

## 📁 Managing Multiple Projects

The toolchain is portable and supports multiple projects by using distinct input/output directories.

### Recommended Folder Structure
For clean organization and multi-project support, we recommend the following layout:

```text
/Interlay-Module-System
  /projects
    /MyAwesomeMod
      /input/       # Raw TXT files (Original)
      /ir0/         # Intermediate JSON (ir0.json)
      /src/         # Transpiled Python scripts
      /output/      # Final Compiled TXT files
    /AnotherMod
      /input/
      /...
```

### Running for a Specific Project
Specify the project-specific paths to keep your work isolated:
```powershell
# Decompile for MyAwesomeMod
python -m src.decompiler.scripts projects/MyAwesomeMod/input/ projects/MyAwesomeMod/ir0/ir0.json
```

---

## 🐍 Writing Scripts in Python

When you use the transpiler, it generates Python classes using the **Interlay Runtime**. Here is a concrete example based on the `game_enable_cheat_menu` script:

```python
from interlay.ops import store_script_param, assign, eq
from interlay.logic import try_begin, else_try
from interlay.vars import l, g
from interlay.script import Script

class GameEnableCheatMenu(Script):
    """Script: game_enable_cheat_menu"""

    def run(self):
        # Store the first script parameter into a local variable
        store_script_param(l.input, 1)
        
        with try_begin():
            eq(l.input, 0)
            assign(g.cheat_mode, 0)
        with else_try():
            eq(l.input, 1)
            assign(g.cheat_mode, 1)
```

### Key Components:
- **`l` (Local)**: Access local variables (e.g., `l.input`, `l.agent_id`).
- **`g` (Global)**: Access global variables (e.g., `g.cheat_mode`, `g.player_gold`).
- **`reg` (Register)**: Access game registers (e.g., `reg.r0`, `reg.s1`).
- **`ops`**: All standard M&B operations (like `assign`, `eq`, `display_message`) are available as functions.
- **`logic`**: Support for control flow (`try_begin`, `else_try`, `this_or_next`).
- **`n` (Negation)**: Prefix for negated operations (e.g., `n.eq(l.val, 1)`).
- **`refs`**: Reference entities like `item.sword_id` or `troop.player`.

### Advanced Logic

#### 1. Negation
Use the `n` proxy to negate any operation:
```python
from interlay.logic import n, try_begin

with try_begin():
    n.eq(l.gold, 0)  # "neq" (not equal)
    n.agent_is_alive(l.agent_no)
```

#### 2. OR Blocks (`this_or_next`)
Group conditions with `this_or_next()`:
```python
from interlay.logic import this_or_next, try_begin

with try_begin():
    with this_or_next():
        eq(l.faction, "fac_kingdom_1")
        eq(l.faction, "fac_kingdom_2")
    # Block continues if EITHER condition matched
    display_message("Belongs to Kingdom 1 or 2")
```

---

### Compilation Workflow
Once you've made changes (or via the planned GUI), compile back to the game format:

```powershell
# 1. Compile Python -> IR0
python -m src.compiler.scripts_py projects/MyAwesomeMod/src/scripts projects/MyAwesomeMod/ir0/compiled_ir0.json

# 2. Build IR0 -> scripts.txt
python -m src.compiler.scripts projects/MyAwesomeMod/ir0/compiled_ir0.json projects/MyAwesomeMod/output/scripts.txt
```

> [!TIP]
> A GUI is currently in development to simplify these steps and provide a visual interface for script editing!
