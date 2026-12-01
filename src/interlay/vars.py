"""
Variable Managers

Provides l (locals), g (globals), and reg (registers) for script variables.
Supports both index access (l[0]) and attribute access (l.local_0, l.agent_id).
"""

import re
from dataclasses import dataclass
from contextlib import contextmanager
from typing import Dict


class VarRef:
    """Reference to a variable slot.
    
    Stores the variable type, index, and optional name.
    Can be serialized back to IR0.
    """
    
    def __init__(self, vtype: str, index: int | str, name: str | None = None):
        self.type = vtype
        self.index = index
        self.name = name  # Optional semantic name
    
    def __repr__(self) -> str:
        if self.name:
            prefix = 'l' if self.type == 'local' else ('g' if self.type == 'global' else 'reg')
            return f'{prefix}.{self.name}'
        else:
            if self.type == 'local':
                return f'l.local_{self.index}'
            elif self.type == 'global':
                return f'g.global_{self.index}'
            elif self.type == 'reg':
                return f'reg.r{self.index}'
            else:
                return f'{self.type}[{self.index}]'
    
    def to_ir0(self) -> dict:
        """Convert to IR0 parameter format."""
        return {'type': self.type, 'index': self.index}
    
    def __eq__(self, other) -> bool:
        if isinstance(other, VarRef):
            return self.type == other.type and self.index == other.index
        return False
    
    def __hash__(self) -> int:
        return hash((self.type, self.index))


class VarManager:
    """Manager for variables with both index and attribute access.
    
    Usage:
        l[0]        # Index access
        l.local_0   # Auto-generated name
        l.agent_id  # Semantic name (requires register_name)
    """
    
    def __init__(self, var_type: str, prefix: str):
        self._type = var_type
        self._prefix = prefix
        self._by_index: Dict[int, VarRef] = {}
        self._by_name: Dict[str, VarRef] = {}
        self._name_to_index: Dict[str, int] = {}
        self._next_index = 0
    
    def __getitem__(self, index: int) -> VarRef:
        """Get variable by index: l[0]"""
        if index not in self._by_index:
            self._by_index[index] = VarRef(self._type, index)
        return self._by_index[index]
    
    def __getattr__(self, name: str) -> VarRef:
        """Get variable by name: l.agent_id or l.local_0"""
        # Skip private attributes
        if name.startswith('_'):
            raise AttributeError(name)
        
        # Check if already registered
        if name in self._by_name:
            return self._by_name[name]
        
        # Check if it's an auto-generated name like "local_0"
        auto_pattern = f'{self._prefix}_' if self._prefix else ''
        if auto_pattern and name.startswith(auto_pattern):
            try:
                index = int(name[len(auto_pattern):])
                ref = self[index]
                self._by_name[name] = ref
                return ref
            except ValueError:
                pass
        
        # For reg, check pattern like "r0", "r1"
        if self._type == 'reg' and name.startswith('r'):
            try:
                index = int(name[1:])
                ref = self[index]
                self._by_name[name] = ref
                return ref
            except ValueError:
                pass
        
        # Create new named variable with next available index
        index = self._next_index
        self._next_index += 1
        ref = VarRef(self._type, index, name)
        self._by_index[index] = ref
        self._by_name[name] = ref
        self._name_to_index[name] = index
        return ref
    
    def register_name(self, index: int, name: str) -> VarRef:
        """Register a semantic name for an index."""
        ref = VarRef(self._type, index, name)
        self._by_index[index] = ref
        self._by_name[name] = ref
        self._name_to_index[name] = index
        return ref
    
    def reset(self):
        """Reset state (for starting a new script)."""
        self._by_index.clear()
        self._by_name.clear()
        self._name_to_index.clear()
        self._next_index = 0


class LocalVars(VarManager):
    """Manager for local variables (script-scoped).
    
    Usage:
        l.local_0    # Auto-generated
        l.agent_id   # Semantic name
        l[0]         # Index access
    """
    def __init__(self):
        super().__init__('local', 'local')

    @contextmanager
    def scope(self):
        """Allocate locals for one recorded block without leaking into another."""
        previous = self._by_index, self._by_name, self._name_to_index, self._next_index
        self._by_index, self._by_name, self._name_to_index, self._next_index = {}, {}, {}, 0
        try:
            yield self
        finally:
            self._by_index, self._by_name, self._name_to_index, self._next_index = previous


class GlobalVars(VarManager):
    """Manager for global variables (game-scoped).
    
    Usage:
        g.global_0   # Auto-generated
        g.player_hp  # Semantic name
        g[0]         # Index access
    """
    def __init__(self):
        super().__init__('global', 'global')
        self._table = None

    def __getitem__(self, index):
        if type(index) is not int or index < 0:
            raise ValueError('Global index must be a nonnegative integer')
        return GlobalVarRef(self, index)

    def __getattr__(self, name):
        if name.startswith('_'):
            raise AttributeError(name)
        if re.fullmatch(r'global_\d+', name):
            return self[int(name[7:])]
        return GlobalVarRef(self, name, name)

    def register_name(self, index, name):
        if self._table is None:
            raise ValueError('Register global names in a project compilation scope')
        self._table.declare(id=index, name=name, alias=name)
        return getattr(self, name)

    @contextmanager
    def scope(self, table):
        previous = self._table
        self._table = table
        try:
            yield self
        finally:
            self._table = previous


class GlobalVarRef(VarRef):
    def __init__(self, manager, index, name=None):
        super().__init__('global', index, name)
        self._manager = manager

    def to_ir0(self):
        table = self._manager._table
        if isinstance(self.index, str):
            name = table.use_alias(self.index) if table is not None else self.index
            return {'type': 'global', 'id': name}
        if table is not None:
            table.reserve(self.index)
        return {'type': 'global', 'index': self.index}


@dataclass(frozen=True)
class GlobalVariable:
    """Optional source metadata: original name, numeric reservation, and alias."""
    id: int | None = None
    name: str | None = None
    alias: str | None = None


class Registers(VarManager):
    """Manager for registers (temp storage).
    
    Usage:
        reg.r0      # Auto-generated
        reg[0]      # Index access
    """
    def __init__(self):
        super().__init__('reg', 'r')


# Singleton instances (lowercase for nicer attribute access)
l = LocalVars()
g = GlobalVars()
reg = Registers()

# Also export uppercase for compatibility
L = l
G = g
