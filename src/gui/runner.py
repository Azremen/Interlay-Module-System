"""
Subprocess runner for Interlay GUI.
Executes toolchain commands and captures output.
"""
import subprocess
import threading
from typing import Callable, Optional


class Runner:
    """Runs subprocess commands and streams output."""
    
    def __init__(self, log_callback: Callable[[str, str], None]):
        """
        Initialize runner.
        log_callback(message, level) where level is 'info', 'success', 'error'
        """
        self.log = log_callback
        self.process: Optional[subprocess.Popen] = None
        self.running = False
    
    def _run_command(self, args: list[str], cwd: str, on_complete: Callable[[bool], None]):
        """Internal: run command in thread."""
        try:
            self.process = subprocess.Popen(
                args,
                cwd=cwd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
            )
            
            stdout = self.process.stdout
            if stdout is None:
                raise RuntimeError("Subprocess output pipe is unavailable")

            for line in stdout:
                line = line.strip()
                if line:
                    # Detect errors in output
                    if 'error' in line.lower() or 'exception' in line.lower():
                        self.log(line, 'error')
                    else:
                        self.log(line, 'info')
            
            self.process.wait()
            success = self.process.returncode == 0
            
            if success:
                self.log("Command completed successfully", 'success')
            else:
                self.log(f"Command failed with code {self.process.returncode}", 'error')
            
            # Reset running BEFORE callback so chained commands can start
            self.running = False
            self.process = None
            on_complete(success)
            
        except Exception as e:
            self.log(f"Error: {e}", 'error')
            self.running = False
            self.process = None
            on_complete(False)
    
    def run(self, args: list[str], cwd: str, on_complete: Callable[[bool], None]):
        """Run command in background thread."""
        if self.running:
            self.log("A command is already running", 'error')
            return
        
        self.running = True
        self.log(f"> {' '.join(args)}", 'info')
        
        thread = threading.Thread(
            target=self._run_command,
            args=(args, cwd, on_complete),
            daemon=True
        )
        thread.start()
    
    def cancel(self):
        """Cancel running command."""
        if self.process:
            self.process.terminate()
            self.log("Command cancelled", 'error')
