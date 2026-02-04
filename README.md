# Interlay Module System

txt ↔ IR0 toolchain for Mount & Blade module system.

## Usage

```bash
# Decompile scripts.txt to JSON IR0
python -m src.decompiler.scripts input/scripts.txt output/scripts.ir0.json

# Compile IR0 back to txt
python -m src.compiler.scripts output/scripts.ir0.json output/scripts.txt
```

## Project Structure

```
src/
├── ir0/           # IR0 types + I/O
├── decompiler/    # txt → IR0
└── compiler/      # IR0 → txt
```
