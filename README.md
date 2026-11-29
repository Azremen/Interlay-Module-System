# Interlay Module System

A high-performance toolchain for Mount & Blade modding that bridges the gap between legacy `.txt` files and modern development workflows using **JSON (IR0)** and **Python**.

## ðŸ“– Documentation

For a detailed guide on using the GUI, writing scripts, and managing projects, see the [Interlay Guide](INTERLAY_GUIDE.md).
For AI-oriented implementation rules and IR/text semantics, see the [AI Module System Guide](AI_MODULE_SYSTEM_GUIDE.md).
For editing generated src/scripts safely, see the [Decompiled Scripts Guide](DECOMPILED_SCRIPTS_GUIDE.md).
For text declarations, IDs, localization, and quick strings, see the [Texts Guide](TEXTS_GUIDE.md).
For deliberate choices and their rationale, see [Design Intent](DESIGN_INTENT.md).
For shared script/trigger operation blocks, see the [Triggers Guide](TRIGGERS_GUIDE.md).

## ðŸ–¥ï¸ Quick Start (GUI)

The easiest way to use Interlay is through the **GUI application**:

```powershell
python -m src.gui.app
```

### GUI Features
- **Create Project** from IR0 JSON or TXT files
- **Transpile** IR0 â†’ Python
- **Compile** Python â†’ IR0
- **Build** IR0 to scripts.txt, strings.txt, and quick_strings.txt
- **One-click Compile + Build**

## ðŸ› ï¸ Project Structure

```text
/MyModProject
  /input/     # (Optional) Original TXT files
  /ir0/       # Intermediate JSON
  /src/       # Python scripts + runtime
  /output/    # Final scripts.txt
```

## ðŸ”§ CLI Commands (Advanced)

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



