# Interlay Module System

A high-performance toolchain for Mount & Blade modding that bridge the gap between legacy `.txt` files and modern development workflows using **JSON (IR0)** and **Python**.

## 📖 Documentation
For a detailed guide on setting up your project, writing scripts, and managing multiple projects, see the [Interlay Guide](INTERLAY_GUIDE.md).

## 🚀 Quick Start

1. **Decompile** your module folder to JSON:
   ```powershell
   python -m src.decompiler.scripts projects/MyMod/input/ projects/MyMod/ir0/ir0.json
   ```

2. **Transpile** to Python:
   ```powershell
   python -m src.transpiler.scripts projects/MyMod/ir0/ir0.json projects/MyMod/src/
   ```

3. **Compile** Python Scripts to IR0:
   ```powershell
   python -m src.compiler.scripts_py projects/MyMod/src/scripts projects/MyMod/ir0/compiled_ir0.json
   ```

4. **Build** game `scripts.txt`:
   ```powershell
   python -m src.compiler.scripts projects/MyMod/ir0/compiled_ir0.json projects/MyMod/output/scripts.txt
   ```

## 🛠 Project Structure
- `src/ir0/`: Core IR0 types and I/O.
- `src/decompiler/`: `.txt` → `IR0`.
- `src/compiler/`: `IR0` → `.txt`.
- `src/transpiler/`: `IR0` → `Python`.
- `src/interlay/`: Runtime library for Python modding logic.

---
> [!NOTE]
> A GUI interface is currently in development to streamline the development process!
