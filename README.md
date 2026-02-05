# Interlay Module System

A high-performance toolchain for Mount & Blade modding that bridges the gap between legacy `.txt` files and modern development workflows using **JSON (IR0)** and **Python**.

## 📖 Documentation

For a detailed guide on using the GUI, writing scripts, and managing projects, see the [Interlay Guide](INTERLAY_GUIDE.md).

## 🖥️ Quick Start (GUI)

The easiest way to use Interlay is through the **GUI application**:

```powershell
python -m src.gui.app
```

### GUI Features
- **Create Project** from IR0 JSON or TXT files
- **Transpile** IR0 → Python
- **Compile** Python → IR0
- **Build** IR0 → scripts.txt
- **One-click Compile + Build**

## 🛠️ Project Structure

```text
/MyModProject
  /input/     # (Optional) Original TXT files
  /ir0/       # Intermediate JSON
  /src/       # Python scripts + runtime
  /output/    # Final scripts.txt
```

## 🔧 CLI Commands (Advanced)

```powershell
# Decompile TXT → IR0
python -m src.decompiler.scripts <input.txt> <output.json>

# Transpile IR0 → Python
python -m src.transpiler.scripts <ir0.json> <output_dir/>

# Compile Python → IR0
python -m src.compiler.scripts_py <scripts_folder> <output_ir0.json>

# Build IR0 → TXT
python -m src.compiler.scripts <ir0.json> <output.txt>
```
