"""
Compiler Context for Recording Operations.

This module provides the global state used to capture the execution 
of Interlay scripts and convert them back to IR0.
"""

import threading
from typing import List, Dict, Any, Optional

class CompilerContext:
    """Stores the state of a script recording session."""
    
    def __init__(self, script_id: str, texts=None):
        self.script_id: str = script_id
        self.texts = texts
        self.operations: List[Dict[str, Any]] = []
        self.active_flags: List[str] = []
        self.next_op_flags: List[str] = []
        self.pending_try_ends: int = 0

    def record(self, opcode_name: str, params: List[Any]):
        """Record an operation call."""
        # Handle delayed try_end flushing
        if opcode_name == 'else_try':
            # else_try continues the parent block. 
            # If we had multiple pending ends (e.g. inner block ended, then outer block ended)
            # and we hit an else_try for the outer block... wait.
            
            # Actually, the logic is: else_try always closes the *immediate* previous sibling block 
            # (which is why it cancels ONE try_end).
            if self.pending_try_ends > 0:
                self.pending_try_ends -= 1
                
            # Any OTHER pending try_ends must be flushed now because they were for deeper blocks.
            while self.pending_try_ends > 0:
                self._record_internal('try_end', [], [])
                self.pending_try_ends -= 1
        elif opcode_name == 'try_end':
            # try_end is the trigger for delaying
            self.pending_try_ends += 1
            return
        else:
            # For any other operation, flush ALL pending try_ends
            while self.pending_try_ends > 0:
                self._record_internal('try_end', [], [])
                self.pending_try_ends -= 1

        self._record_internal(opcode_name, params, list(set(self.active_flags + self.next_op_flags)))
        self.next_op_flags = [] # Clear one-shot flags

    def _record_internal(self, opcode_name: str, params: List[Any], flags: List[str]):
        self.operations.append({
            "opcode_name": opcode_name,
            "params": params,
            "flags": flags
        })

    def flush(self):
        """Flush any remaining pending try_ends (usually at the end of a script)."""
        while self.pending_try_ends > 0:
            self._record_internal('try_end', [], [])
            self.pending_try_ends -= 1

    def push_flag(self, flag: str):
        """Add a flag to all subsequent operations (e.g., this_or_next)."""
        if flag not in self.active_flags:
            self.active_flags.append(flag)

    def pop_flag(self, flag: str):
        """Remove a flag."""
        if flag in self.active_flags:
            self.active_flags.remove(flag)

    def set_next_flag(self, flag: str):
        """Set a flag for only the next operation (e.g., negation)."""
        if flag not in self.next_op_flags:
            self.next_op_flags.append(flag)
        # print(f"DEBUG: Flag {flag} set for next op")

# Thread-local storage for the active compiler context
_thread_local = threading.local()

def get_current_context() -> Optional[CompilerContext]:
    """Get the active recording context for this thread."""
    return getattr(_thread_local, 'context', None)

def set_current_context(ctx: Optional[CompilerContext]):
    """Set the active recording context for this thread."""
    _thread_local.context = ctx

def record_op(opcode_name: str, *args):
    """Global hook called by interlay.ops stubs."""
    ctx = get_current_context()
    if ctx:
        # Convert VarRef and Entity objects (and classes) to IR0 parameter dicts
        processed_params = []
        for p in args:
            if isinstance(p, str):
                if ctx.texts is None:
                    raise ValueError('Inline text requires a project text document')
                resolved = ctx.texts.resolve_localized_text(p)
                if resolved['kind'] == 'id':
                    key = resolved['id']
                else:
                    key = ctx.texts.register_text('quick_string', resolved['value']).key
                processed_params.append({'type': 'string', 'id': key})
            elif hasattr(p, 'to_ir0'):
                processed_params.append(p.to_ir0())
            elif isinstance(p, type) and hasattr(p, 'ID'):
                # Handle script/entity classes passed as parameters
                # Script references carry tag 13 in the game format.
                from .script import Script
                if issubclass(p, Script):
                    script_id = p.__dict__.get('_interlay_script_id')
                    if script_id is None:
                        raise ValueError(f"Script class {p.__name__} was not discovered by the compiler")
                    processed_params.append({'type': 'script', 'id': script_id})
                else:
                    processed_params.append({'type': 'lit', 'index': p.ID})
            else:
                processed_params.append(p)
        
        ctx.record(opcode_name, processed_params)
        # print(f"DEBUG: Recorded {opcode_name}")
    else:
        print(f"DEBUG: record_op('{opcode_name}') called with NO CONTEXT")
