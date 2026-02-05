"""
Dialog utilities for Interlay GUI.
Warning dialogs and confirmations.
"""
import tkinter as tk
from tkinter import ttk, messagebox


class DecompileWarningDialog:
    """Warning dialog for TXT decompilation."""
    
    def __init__(self, parent):
        self.result = False
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("⚠️ Decompile Warning")
        self.dialog.geometry("450x280")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Center on parent
        self.dialog.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() - 450) // 2
        y = parent.winfo_y() + (parent.winfo_height() - 280) // 2
        self.dialog.geometry(f"+{x}+{y}")
        
        self._build_ui()
        
    def _build_ui(self):
        frame = ttk.Frame(self.dialog, padding=20)
        frame.pack(fill='both', expand=True)
        
        # Warning text
        warning = ttk.Label(
            frame,
            text="You are about to decompile a game module.",
            font=('Segoe UI', 11, 'bold')
        )
        warning.pack(pady=(0, 15))
        
        info = ttk.Label(
            frame,
            text="Only proceed if you own the original module system\n"
                 "or have explicit permission to modify it.",
            justify='center'
        )
        info.pack(pady=(0, 20))
        
        # Confirmation entry
        prompt = ttk.Label(frame, text='Type "I UNDERSTAND" to continue:')
        prompt.pack()
        
        self.entry = ttk.Entry(frame, width=30)
        self.entry.pack(pady=10)
        self.entry.focus_set()
        
        # Buttons
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=15)
        
        ttk.Button(btn_frame, text="Cancel", command=self._cancel).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Proceed", command=self._proceed).pack(side='left', padx=5)
        
        self.entry.bind('<Return>', lambda e: self._proceed())
        self.dialog.protocol("WM_DELETE_WINDOW", self._cancel)
    
    def _proceed(self):
        if self.entry.get().strip().upper() == "I UNDERSTAND":
            self.result = True
            self.dialog.destroy()
        else:
            messagebox.showerror("Error", 'You must type "I UNDERSTAND" exactly.')
    
    def _cancel(self):
        self.result = False
        self.dialog.destroy()
    
    def show(self) -> bool:
        """Show dialog and return True if user confirmed."""
        self.dialog.wait_window()
        return self.result
