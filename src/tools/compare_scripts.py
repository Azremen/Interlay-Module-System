import sys
import os

def compare_scripts(target_file, compiled_file):
    if not os.path.exists(target_file):
        print(f"Error: Target file {target_file} not found")
        return
    if not os.path.exists(compiled_file):
        print(f"Error: Compiled file {compiled_file} not found")
        return

def parse_scripts(filename):
    scripts = {}
    if not os.path.exists(filename):
        return scripts
    with open(filename, 'r') as f:
        lines = f.readlines()
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if not line:
                i += 1
                continue
            parts = line.split()
            if len(parts) == 2 and parts[1] == '-1':
                name = parts[0]
                if i + 1 < len(lines):
                    scripts[name] = lines[i+1].strip()
                i += 2
            else:
                i += 1
    return scripts

def compare_scripts(target_file, compiled_file):
    target_scripts = parse_scripts(target_file)
    compiled_scripts = parse_scripts(compiled_file)

    matches = 0
    mismatches = []
    missing_in_compiled = []

    for name, content in target_scripts.items():
        if name in compiled_scripts:
            if content == compiled_scripts[name]:
                matches += 1
            else:
                target_ops = content.split()[2:]
                compiled_ops = compiled_scripts[name].split()[2:]
                mismatches.append({
                    'name': name,
                    'target_len': len(target_ops),
                    'compiled_len': len(compiled_ops),
                    'target': content,
                    'compiled': compiled_scripts[name]
                })
        else:
            missing_in_compiled.append(name)

    print(f"Round-trip Summary:")
    print(f"Total scripts: {len(target_scripts)}")
    print(f"Exact matches: {matches}/{len(target_scripts)}")
    print(f"Mismatches:    {len(mismatches)}")
    print(f"Missing:       {len(missing_in_compiled)}")

    if mismatches:
        print("\nMismatched scripts (first 10):")
        for i, m in enumerate(mismatches[:10]):
            print(f"{i+1}. {m['name']}: Target ops {m['target_len']}, Compiled ops {m['compiled_len']}")
            if m['target_len'] == m['compiled_len']:
                target_ops = m['target'].split()[2:]
                compiled_ops = m['compiled'].split()[2:]
                for j, (t, c) in enumerate(zip(target_ops, compiled_ops)):
                    if t != c:
                        print(f"   Diff at op index {j}: Target '{t}' != Compiled '{c}'")
                        break
            
    if missing_in_compiled:
        print("\nMissing in compiled (first 10):")
        for i, name in enumerate(missing_in_compiled[:10]):
            print(f"{i+1}. {name}")

if __name__ == "__main__":
    compare_scripts('projects/Champions/input/scripts.txt', 'temp/compiled_scripts.txt')
