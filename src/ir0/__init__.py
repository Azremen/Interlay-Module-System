"""IR0 - Intermediate Representation types and I/O"""

from dataclasses import dataclass, field
from typing import List, Optional, Union, Dict, Any
import json


# Operation flag constants
FLAG_THIS_OR_NEXT = 0x40000000
FLAG_NEG = 0x80000000
OPCODE_MASK = 0x3FFFFFFF

# Parameter type constants (from header_common.py)
OP_NUM_VALUE_BITS = 56  # 24 + 32
PARAM_INDEX_MASK = (1 << OP_NUM_VALUE_BITS) - 1

# Tag -> type name mapping
PARAM_TAGS = {
    1: "reg",          # Register
    2: "global",       # Global variable ($g_xxx)
    3: "string",       # String reference
    4: "item",         # Item index
    5: "troop",        # Troop index  
    6: "faction",      # Faction index
    7: "quest",        # Quest index
    8: "party_tpl",    # Party template
    9: "party",        # Party index
    10: "scene",       # Scene index
    11: "mission_tpl", # Mission template
    12: "menu",        # Menu index
    13: "script",      # Script index
    14: "particle",    # Particle system
    15: "scene_prop",  # Scene prop
    16: "sound",       # Sound index
    17: "local",       # Local variable (:xxx)
    18: "map_icon",    # Map icon
    19: "skill",       # Skill index
    20: "mesh",        # Mesh
    21: "presentation",# Presentation
    22: "qstr",        # Quick string (@xxx)
    23: "track",       # Music track
    24: "tableau",     # Tableau
    25: "animation",   # Animation
}

# Reverse mapping for encoding
TAG_FROM_NAME = {name: tag for tag, name in PARAM_TAGS.items()}




@dataclass
class Operation:
    """A single script operation with opcode, flags, and parameters."""
    opcode: int
    flags: List[str] = field(default_factory=list)
    params: List[Any] = field(default_factory=list)  # Param objects or raw ints
    
    def to_dict(self) -> dict:
        # Serialize params - handle both Param objects and raw ints
        serialized_params = []
        for p in self.params:
            if hasattr(p, 'to_dict'):
                serialized_params.append(p.to_dict())
            else:
                serialized_params.append(p)
        
        return {
            "opcode": self.opcode,
            "flags": self.flags,
            "params": serialized_params
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Operation":
        # Deserialize params - convert dicts back to Param objects
        raw_params = data.get("params", [])
        params = []
        for p in raw_params:
            if isinstance(p, dict) and "type" in p:
                # Import Param here to avoid circular import at module level
                params.append(Param(type=p["type"], index=p["index"]))
            else:
                # Raw integer or literal
                params.append(Param(type="lit", index=p) if isinstance(p, int) else p)
        
        return cls(
            opcode=data["opcode"],
            flags=data.get("flags", []),
            params=params
        )


@dataclass
class Script:
    """A script with identifier and operations."""
    id: str
    operations: List[Operation] = field(default_factory=list)
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "operations": [op.to_dict() for op in self.operations]
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Script":
        return cls(
            id=data["id"],
            operations=[Operation.from_dict(op) for op in data.get("operations", [])]
        )


@dataclass
class ScriptsFile:
    """Container for all scripts from scripts.txt"""
    version: int = 1
    scripts: List[Script] = field(default_factory=list)
    
    def to_dict(self) -> dict:
        return {
            "version": self.version,
            "scripts": [s.to_dict() for s in self.scripts]
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "ScriptsFile":
        return cls(
            version=data.get("version", 1),
            scripts=[Script.from_dict(s) for s in data.get("scripts", [])]
        )
    
    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)
    
    @classmethod
    def from_json(cls, json_str: str) -> "ScriptsFile":
        return cls.from_dict(json.loads(json_str))
    
    def save(self, path: str) -> None:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(self.to_json())
    
    @classmethod
    def load(cls, path: str) -> "ScriptsFile":
        with open(path, 'r', encoding='utf-8') as f:
            return cls.from_json(f.read())


def decode_opcode(raw_opcode: int) -> tuple[int, List[str]]:
    """Extract base opcode and flags from raw opcode integer.
    
    Returns:
        (base_opcode, [flags])
    """
    flags = []
    if raw_opcode & FLAG_THIS_OR_NEXT:
        flags.append("this_or_next")
    if raw_opcode & FLAG_NEG:
        flags.append("neg")
    base_opcode = raw_opcode & OPCODE_MASK
    return base_opcode, flags


def encode_opcode(base_opcode: int, flags: List[str]) -> int:
    """Encode base opcode and flags into raw opcode integer."""
    raw = base_opcode
    if "this_or_next" in flags:
        raw |= FLAG_THIS_OR_NEXT
    if "neg" in flags:
        raw |= FLAG_NEG
    return raw


# --- Parameter Type Resolution ---

@dataclass
class Param:
    """A typed parameter (e.g., local[0], reg[5], item[12])."""
    type: str   # "local", "reg", "item", etc., or "lit" for literal
    index: int  # The index value
    
    def to_dict(self) -> dict:
        return {"type": self.type, "index": self.index}
    
    @classmethod
    def from_dict(cls, data: Union[dict, int]) -> "Param":
        if isinstance(data, int):
            return cls(type="lit", index=data)
        return cls(type=data["type"], index=data["index"])
    
    def __repr__(self):
        if self.type == "lit":
            return str(self.index)
        return f"{self.type}[{self.index}]"


def decode_param(raw: int) -> Param:
    """Decode a raw parameter integer into a typed Param.
    
    The game uses 56-bit values for the index portion, with upper 8 bits as tag.
    For literals (tag=0), large values with bit 55 set are negative numbers.
    Plain small negative values in the file are also literals.
    
    Examples:
        1224979098644774912 -> Param("local", 0)   # tag=17, index=0
        72057594037927936   -> Param("reg", 0)     # tag=1, index=0
        42                  -> Param("lit", 42)    # plain positive literal
        -1                  -> Param("lit", -1)    # plain negative literal
        -500                -> Param("lit", -500)  # plain negative literal
        72057594037927935   -> Param("lit", -1)    # 0xffffffffffffff = -1 signed
    """
    # Small negative values are plain negative literals
    # These are values like -1, -500, -10000 written directly in scripts.txt
    if raw < 0 and raw >= -(1 << 55):
        return Param(type="lit", index=raw)
    
    # Handle large negative values (typed references with negative indices)
    if raw < -(1 << 55):
        unsigned = raw & 0xFFFFFFFFFFFFFFFF
        tag = unsigned >> OP_NUM_VALUE_BITS
        index = unsigned & PARAM_INDEX_MASK
        # Convert index to signed
        if index >= (1 << 55):
            index = index - (1 << 56)
        type_name = PARAM_TAGS.get(tag, f"unk{tag}")
        return Param(type=type_name, index=index)
    
    # Positive values
    tag = raw >> OP_NUM_VALUE_BITS
    
    # Tag 0 means literal
    if tag == 0:
        # Check if this is a negative literal encoded as large positive
        if raw >= (1 << 55):
            signed_val = raw - (1 << 56)
            return Param(type="lit", index=signed_val)
        return Param(type="lit", index=raw)
    
    # Typed reference
    index = raw & PARAM_INDEX_MASK
    # Convert index to signed if high bit set
    if index >= (1 << 55):
        index = index - (1 << 56)
    
    type_name = PARAM_TAGS.get(tag, f"unk{tag}")
    return Param(type=type_name, index=index)


def encode_param(param: Param) -> int:
    """Encode a typed Param back into a raw integer."""
    if param.type == "lit":
        return param.index
    
    # Handle unknown types (unkNN)
    if param.type.startswith("unk"):
        tag = int(param.type[3:])
    else:
        tag = TAG_FROM_NAME.get(param.type, 0)
    
    return (tag << OP_NUM_VALUE_BITS) | param.index


def decode_params(params: List[int]) -> List[Param]:
    """Decode a list of raw parameter integers."""
    return [decode_param(p) for p in params]


def encode_params(params: List[Param]) -> List[int]:
    """Encode a list of typed Params back to raw integers."""
    return [encode_param(p) for p in params]
