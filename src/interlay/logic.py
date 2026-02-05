"""
Logic Control Flow Helpers

Provides runtime support for:
- Negation: n.eq(...)
- OR Blocks: with this_or_next(): ...
"""

class NegationProxy:
    """Proxy for negated operations.
    
    Usage:
        n.eq(a, b) -> equivalent to eq(a, b) with neg flag
    """
    def __getattr__(self, name):
        from .context import get_current_context
        from . import ops
        
        ctx = get_current_context()
        if ctx:
            ctx.set_next_flag('neg')
            
        # Return the actual operation from ops module
        return getattr(ops, name)

class ThisOrNextContext:
    """Context manager for this_or_next blocks.
    
    Usage:
        with this_or_next():
            op1()
            op2()
    """
    def __enter__(self):
        from .context import get_current_context
        ctx = get_current_context()
        if ctx:
            self.start_idx = len(ctx.operations)
            ctx.push_flag('this_or_next')
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        from .context import get_current_context
        ctx = get_current_context()
        if ctx:
            ctx.pop_flag('this_or_next')
            # Remove this_or_next from the last operation in the block
            if len(ctx.operations) > self.start_idx:
                last_op = ctx.operations[-1]
                if 'this_or_next' in last_op['flags']:
                    last_op['flags'].remove('this_or_next')

def this_or_next():
    return ThisOrNextContext()

class TryContext:
    """Context manager for blocks that open with an opcode and close with try_end."""
    def __init__(self, opcode_name: str, args: tuple = ()):
        self.opcode_name = opcode_name
        self.args = args

    def __enter__(self):
        from .context import record_op
        record_op(self.opcode_name, *self.args)
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        from .context import record_op
        record_op('try_end')

class ElseTryContext:
    """Context manager for else_try, which does NOT record try_end on exit."""
    def __enter__(self):
        from .context import record_op
        record_op('else_try')
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        from .context import record_op
        record_op('try_end')

def try_begin():
    return TryContext('try_begin')

def else_try():
    return ElseTryContext()

def try_for_range(*args): return TryContext('try_for_range', args)
def try_for_range_backwards(*args): return TryContext('try_for_range_backwards', args)
def try_for_parties(*args): return TryContext('try_for_parties', args)
def try_for_agents(*args): return TryContext('try_for_agents', args)
def try_for_prop_instances(*args): return TryContext('try_for_prop_instances', args)
def try_for_players(*args): return TryContext('try_for_players', args)
def try_for_dict_keys(*args): return TryContext('try_for_dict_keys', args)

# Singleton instance for negation
n = NegationProxy()
