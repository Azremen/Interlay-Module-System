"""
Interlay Module System GUI - Main Application
A project-centric editor for Mount & Blade modding.
"""
import os
import sys
import shutil
import json
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import subprocess

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.gui.project import (
    create_project_structure,
    copy_interlay_runtime,
    validate_project,
    get_project_name,
    read_module_name_from_ini,
    find_module_txt_source,
)
from src.gui.runner import Runner
from src.gui.dialogs import DecompileWarningDialog


class InterlayApp:
    """Main application window."""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Interlay Module System")
        self.root.geometry("700x550")
        self.root.minsize(600, 450)
        
        # State
        self.project_path: str | None = None
        self.toolchain_root = Path(__file__).parent.parent.parent
        self.runner = Runner(self._log)
        
        self._build_ui()
        self._update_button_states()
    
    def _build_ui(self):
        """Build the main UI."""
        # Style
        style = ttk.Style()
        style.configure('Header.TLabel', font=('Segoe UI', 10, 'bold'))
        style.configure('Status.TLabel', font=('Segoe UI', 9))
        
        # Main container
        main = ttk.Frame(self.root, padding=10)
        main.pack(fill='both', expand=True)
        
        # === Top Bar ===
        top_bar = ttk.Frame(main)
        top_bar.pack(fill='x', pady=(0, 10))
        
        # Create Project dropdown
        self.create_btn = ttk.Menubutton(top_bar, text="Create Project")
        create_menu = tk.Menu(self.create_btn, tearoff=0)
        create_menu.add_command(label="From IR0 JSON", command=self._create_from_ir0)
        create_menu.add_command(label="From TXT (⚠️)", command=self._create_from_txt)
        self.create_btn['menu'] = create_menu
        self.create_btn.pack(side='left', padx=(0, 5))
        
        ttk.Button(top_bar, text="Open Project", command=self._open_project).pack(side='left')
        
        # Project label
        self.project_label = ttk.Label(top_bar, text="📁 No project open", style='Status.TLabel')
        self.project_label.pack(side='right')
        
        # === IR Space ===
        ir_frame = ttk.LabelFrame(main, text="IR Space (ir0/)", padding=10)
        ir_frame.pack(fill='x', pady=5)
        
        self.ir_status = ttk.Label(ir_frame, text="No scripts.json loaded", style='Status.TLabel')
        self.ir_status.pack(anchor='w')
        
        ir_buttons = ttk.Frame(ir_frame)
        ir_buttons.pack(fill='x', pady=(10, 0))
        
        self.transpile_btn = ttk.Button(ir_buttons, text="Transpile → Python", command=self._transpile)
        self.transpile_btn.pack(side='left', padx=(0, 10))
        
        self.build_btn = ttk.Button(ir_buttons, text="Build → TXT", command=self._build)
        self.build_btn.pack(side='left')
        
        # === Source Space ===
        src_frame = ttk.LabelFrame(main, text="Source Space (src/)", padding=10)
        src_frame.pack(fill='x', pady=5)
        
        self.src_status = ttk.Label(src_frame, text="No Python scripts", style='Status.TLabel')
        self.src_status.pack(anchor='w')
        
        src_buttons = ttk.Frame(src_frame)
        src_buttons.pack(fill='x', pady=(10, 0))
        
        self.compile_btn = ttk.Button(src_buttons, text="Compile → IR0", command=self._compile)
        self.compile_btn.pack(side='left', padx=(0, 10))
        
        self.compile_build_btn = ttk.Button(src_buttons, text="Compile + Build", command=self._compile_and_build)
        self.compile_build_btn.pack(side='left')
        
        self.open_src_btn = ttk.Button(src_buttons, text="📂 Open Folder", command=self._open_src_folder)
        self.open_src_btn.pack(side='right')
        
        # === Log ===
        log_frame = ttk.LabelFrame(main, text="📋 Log", padding=5)
        log_frame.pack(fill='both', expand=True, pady=(10, 0))
        
        # Log text with scrollbar
        log_scroll = ttk.Scrollbar(log_frame)
        log_scroll.pack(side='right', fill='y')
        
        self.log_text = tk.Text(
            log_frame,
            height=10,
            font=('Consolas', 9),
            wrap='word',
            state='disabled',
            yscrollcommand=log_scroll.set
        )
        self.log_text.pack(fill='both', expand=True)
        log_scroll.config(command=self.log_text.yview)
        
        # Log tags for colors
        self.log_text.tag_config('info', foreground='#333')
        self.log_text.tag_config('success', foreground='#2e7d32')
        self.log_text.tag_config('error', foreground='#c62828')
        
        # Clear button
        ttk.Button(log_frame, text="Clear", command=self._clear_log).pack(anchor='e', pady=(5, 0))
    
    def _log(self, message: str, level: str = 'info'):
        """Add message to log."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        prefix = {'info': '', 'success': '✅ ', 'error': '❌ '}
        
        self.log_text.config(state='normal')
        self.log_text.insert('end', f"[{timestamp}] {prefix.get(level, '')}{message}\n", level)
        self.log_text.see('end')
        self.log_text.config(state='disabled')
    
    def _clear_log(self):
        """Clear the log."""
        self.log_text.config(state='normal')
        self.log_text.delete('1.0', 'end')
        self.log_text.config(state='disabled')
    
    def _update_button_states(self):
        """Enable/disable buttons based on project state."""
        if not self.project_path:
            self.transpile_btn.config(state='disabled')
            self.build_btn.config(state='disabled')
            self.compile_btn.config(state='disabled')
            self.compile_build_btn.config(state='disabled')
            self.ir_status.config(text="No scripts.json loaded")
            self.src_status.config(text="No Python scripts")
            return
        
        state = validate_project(self.project_path)
        
        # IR Space
        if state['has_ir0']:
            self.transpile_btn.config(state='normal')
            self.build_btn.config(state='normal')
            self.ir_status.config(text=f"✅ scripts.json loaded")
        else:
            self.transpile_btn.config(state='disabled')
            self.build_btn.config(state='disabled')
            self.ir_status.config(text="No scripts.json loaded")
        
        # Source Space
        if state['has_src']:
            self.compile_btn.config(state='normal')
            self.compile_build_btn.config(state='normal')
            self.open_src_btn.config(state='normal')
            self.src_status.config(text=f"✅ {state['src_count']} Python scripts")
        else:
            self.compile_btn.config(state='disabled')
            self.compile_build_btn.config(state='disabled')
            self.open_src_btn.config(state='disabled')
            self.src_status.config(text="No Python scripts")
    
    def _set_project(self, path: str):
        """Set the current project and update UI."""
        self.project_path = path
        name = get_project_name(path)
        self.project_label.config(text=f"📁 {name}")
        self._log(f"Project opened: {path}", 'success')
        self._update_button_states()
    
    # === Project Actions ===
    
    def _create_from_ir0(self):
        """Create project from IR0 JSON."""
        ir0_path = filedialog.askopenfilename(
            title="Select IR0 JSON",
            filetypes=[("JSON files", "*.json")]
        )
        if not ir0_path:
            return
        
        project_path = filedialog.askdirectory(title="Choose Project Location")
        if not project_path:
            return
        
        try:
            create_project_structure(project_path)
            # Copy IR0 to project
            dest = Path(project_path) / 'ir0' / 'scripts.json'
            shutil.copy2(ir0_path, dest)
            self._log(f"Copied IR0 to {dest}")
            self._set_project(project_path)
        except Exception as e:
            self._log(f"Failed to create project: {e}", 'error')
    
    def _create_from_txt(self):
        """Create project from module root TXT files (with warning)."""
        # Show warning
        warning = DecompileWarningDialog(self.root)
        if not warning.show():
            self._log("Decompile cancelled by user", 'info')
            return
        
        # Select module root containing module.ini + txt files.
        module_root = filedialog.askdirectory(
            title="Select Module Root Folder (contains module.ini + scripts.txt)"
        )
        if not module_root:
            return

        module_ini = Path(module_root) / 'module.ini'
        if not module_ini.exists():
            messagebox.showerror("Error", f"module.ini not found in:\n{module_root}")
            return

        txt_source = find_module_txt_source(module_root)
        if not txt_source:
            messagebox.showerror(
                "Error",
                f"Could not find scripts.txt in:\n{module_root}"
            )
            return

        try:
            module_name = read_module_name_from_ini(module_root)
            project_root = self.toolchain_root / 'projects'
            project_root.mkdir(parents=True, exist_ok=True)
            project_path = project_root / module_name

            if project_path.exists():
                reuse = messagebox.askyesno(
                    "Project Exists",
                    f"Project already exists:\n{project_path}\n\nReuse this folder?"
                )
                if not reuse:
                    return

            create_project_structure(str(project_path))

            for filename in ('scripts.txt', 'strings.txt', 'quick_strings.txt'):
                src = Path(txt_source) / filename
                if src.exists():
                    dst = project_path / 'input' / filename
                    shutil.copy2(src, dst)
                    self._log(f"Copied TXT to {dst}")
                else:
                    self._log(f"{filename} not found in {txt_source}", 'info')

            self._set_project(str(project_path))
            self._decompile()

        except Exception as e:
            self._log(f"Failed to create project: {e}", 'error')
    
    def _open_project(self):
        """Open existing project."""
        path = filedialog.askdirectory(title="Select Project Folder")
        if not path:
            return
        
        state = validate_project(path)
        if not state['valid']:
            messagebox.showwarning(
                "Invalid Project",
                "This folder doesn't appear to be an Interlay project.\n"
                "It should contain ir0/ or src/scripts/ folders."
            )
            return
        
        self._set_project(path)
    
    def _open_src_folder(self):
        """Open src folder in file explorer."""
        if not self.project_path:
            return
        src_path = Path(self.project_path) / 'src'
        if src_path.exists():
            subprocess.run(['explorer', str(src_path)])
        else:
            self._log("src folder doesn't exist yet", 'error')
    
    # === Toolchain Actions ===
    
    def _decompile(self):
        """Decompile TXT to IR0."""
        if not self.project_path:
            return
        
        input_txt = Path(self.project_path) / 'input' / 'scripts.txt'
        output_ir0 = Path(self.project_path) / 'ir0' / 'scripts.json'
        
        if not input_txt.exists():
            self._log("No scripts.txt in input/ folder", 'error')
            return
        
        self._log("Decompiling TXT → IR0...", 'info')
        
        args = [
            sys.executable, '-m', 'src.decompiler.scripts',
            str(input_txt),
            str(output_ir0)
        ]
        
        def on_complete(success):
            if success:
                self._decompile_texts()
            self.root.after(0, self._update_button_states)
        
        self.runner.run(args, str(self.toolchain_root), on_complete)

    def _decompile_texts(self):
        """Decompile strings.txt + quick_strings.txt to text IR."""
        if not self.project_path:
            return

        input_dir = Path(self.project_path) / 'input'
        strings_txt = input_dir / 'strings.txt'
        quick_strings_txt = input_dir / 'quick_strings.txt'

        if not strings_txt.exists() or not quick_strings_txt.exists():
            self._log("Skipping text decompile (strings.txt or quick_strings.txt missing in input/)", 'info')
            return

        output_texts = Path(self.project_path) / 'ir0' / 'texts.json'

        self._log("Decompiling strings + quick_strings -> texts.json...", 'info')

        args = [
            sys.executable, '-m', 'src.decompiler.texts',
            str(input_dir),
            str(output_texts)
        ]

        def on_complete(success):
            if success:
                self._log(f"Text IR output: {output_texts}", 'success')
            self.root.after(0, self._update_button_states)

        self.runner.run(args, str(self.toolchain_root), on_complete)
    
    def _transpile(self):
        """Transpile IR0 to Python."""
        if not self.project_path:
            return
        
        ir0_path = Path(self.project_path) / 'ir0' / 'scripts.json'
        src_path = Path(self.project_path) / 'src'
        
        if not ir0_path.exists():
            self._log("No scripts.json found", 'error')
            return
        
        self._log("Transpiling IR0 → Python...", 'info')
        
        args = [
            sys.executable, '-m', 'src.transpiler.scripts',
            str(ir0_path),
            str(src_path) + '/'
        ]
        
        def on_complete(success):
            if success:
                # Copy interlay runtime
                interlay_src = self.toolchain_root / 'src' / 'interlay'
                copy_interlay_runtime(self.project_path, str(interlay_src))
                self._log("Copied interlay/ runtime to project", 'success')
            self.root.after(0, self._update_button_states)
        
        self.runner.run(args, str(self.toolchain_root), on_complete)
    
    def _compile(self):
        """Compile Python to IR0."""
        if not self.project_path:
            return
        
        src_path = Path(self.project_path) / 'src' / 'scripts'
        ir0_path = Path(self.project_path) / 'ir0' / 'scripts.json'
        
        if not src_path.exists():
            self._log("No src/scripts/ folder found", 'error')
            return
        
        self._log("Compiling Python → IR0...", 'info')
        
        args = [
            sys.executable, '-m', 'src.compiler.scripts_py',
            str(src_path),
            str(ir0_path)
        ]
        
        def on_complete(success):
            self.root.after(0, self._update_button_states)
        
        self.runner.run(args, str(self.toolchain_root), on_complete)
    
    def _build(self):
        """Build IR0 to TXT."""
        if not self.project_path:
            return
        
        ir0_path = Path(self.project_path) / 'ir0' / 'scripts.json'
        if not ir0_path.exists():
            self._log("No scripts.json found", 'error')
            return
        
        output_txt = Path(self.project_path) / 'output' / 'scripts.txt'
        
        self._log("Building IR0 → TXT...", 'info')
        
        args = [
            sys.executable, '-m', 'src.compiler.scripts',
            str(ir0_path),
            str(output_txt)
        ]
        
        def on_complete(success):
            if success:
                self._log(f"Output: {output_txt}", 'success')
            self.root.after(0, self._update_button_states)
        
        self.runner.run(args, str(self.toolchain_root), on_complete)
    
    def _compile_and_build(self):
        """Compile Python then Build TXT."""
        if not self.project_path:
            return
        
        self._log("Running Compile + Build...", 'info')
        
        src_path = Path(self.project_path) / 'src' / 'scripts'
        ir0_path = Path(self.project_path) / 'ir0' / 'scripts.json'
        output_txt = Path(self.project_path) / 'output' / 'scripts.txt'
        
        if not src_path.exists():
            self._log("No src/scripts/ folder found", 'error')
            return
        
        # Compile first
        compile_args = [
            sys.executable, '-m', 'src.compiler.scripts_py',
            str(src_path),
            str(ir0_path)
        ]
        
        def on_compile_complete(success):
            if not success:
                self.root.after(0, self._update_button_states)
                return
            
            # Then build
            build_args = [
                sys.executable, '-m', 'src.compiler.scripts',
                str(ir0_path),
                str(output_txt)
            ]
            
            def on_build_complete(success):
                if success:
                    self._log(f"Output: {output_txt}", 'success')
                self.root.after(0, self._update_button_states)
            
            self.runner.run(build_args, str(self.toolchain_root), on_build_complete)
        
        self.runner.run(compile_args, str(self.toolchain_root), on_compile_complete)
    
    def run(self):
        """Start the application."""
        self._log("Interlay Module System ready", 'info')
        self.root.mainloop()


def main():
    app = InterlayApp()
    app.run()


if __name__ == '__main__':
    main()


