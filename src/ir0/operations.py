from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, List, Union

# Opcode flag constants
FLAG_THIS_OR_NEXT = 0x40000000
FLAG_NEG = 0x80000000
OPCODE_MASK = 0x3FFFFFFF

# Parameter encoding constants (from header_common.py)
OP_NUM_VALUE_BITS = 56
PARAM_INDEX_MASK = (1 << OP_NUM_VALUE_BITS) - 1

# Tag -> parameter type
PARAM_TAGS = {
    1: "reg",
    2: "global",
    3: "string",
    4: "item",
    5: "troop",
    6: "faction",
    7: "quest",
    8: "party_tpl",
    9: "party",
    10: "scene",
    11: "mission_tpl",
    12: "menu",
    13: "script",
    14: "particle",
    15: "scene_prop",
    16: "sound",
    17: "local",
    18: "map_icon",
    19: "skill",
    20: "mesh",
    21: "presentation",
    22: "qstr",
    23: "track",
    24: "tableau",
    25: "animation",
}
TAG_FROM_NAME = {name: tag for tag, name in PARAM_TAGS.items()}


@dataclass
class Param:
    """Typed operation parameter."""

    type: str
    index: Any

    def to_dict(self) -> Dict[str, Any]:
        if isinstance(self.index, str):
            return {"type": self.type, "id": self.index}
        return {"type": self.type, "index": self.index}

    @classmethod
    def from_dict(cls, data: Union[Dict[str, Any], int]) -> "Param":
        if isinstance(data, int):
            return cls(type="lit", index=data)
        ptype = data["type"]
        if "id" in data:
            if ptype == "qstr":
                return cls(type="string", index="!" + data["id"].removeprefix("!"))
            return cls(type=ptype, index=data["id"])
        return cls(type=ptype, index=data["index"])

@dataclass
class Operation:
    """Single opcode invocation."""

    opcode: int
    flags: List[str] = field(default_factory=list)
    params: List[Param] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "opcode": self.opcode,
            "flags": list(self.flags),
            "params": [p.to_dict() if isinstance(p, Param) else p for p in self.params],
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Operation":
        parsed_params: List[Param] = []
        for raw in data.get("params", []):
            parsed_params.append(Param.from_dict(raw))
        return cls(
            opcode=data["opcode"],
            flags=list(data.get("flags", [])),
            params=parsed_params,
        )

def decode_opcode(raw_opcode: int) -> tuple[int, List[str]]:
    flags: List[str] = []
    if raw_opcode & FLAG_THIS_OR_NEXT:
        flags.append("this_or_next")
    if raw_opcode & FLAG_NEG:
        flags.append("neg")
    return raw_opcode & OPCODE_MASK, flags

def encode_opcode(base_opcode: int, flags: List[str]) -> int:
    raw = base_opcode
    if "this_or_next" in flags:
        raw |= FLAG_THIS_OR_NEXT
    if "neg" in flags:
        raw |= FLAG_NEG
    return raw

def decode_param(raw: int) -> Param:
    if raw < 0 and raw >= -(1 << 55):
        return Param(type="lit", index=raw)

    if raw < -(1 << 55):
        unsigned = raw & 0xFFFFFFFFFFFFFFFF
        tag = unsigned >> OP_NUM_VALUE_BITS
        index = unsigned & PARAM_INDEX_MASK
        if index >= (1 << 55):
            index -= (1 << 56)
        ptype = PARAM_TAGS.get(tag, f"unk{tag}")
        return Param(type=ptype, index=index)

    tag = raw >> OP_NUM_VALUE_BITS
    if tag == 0:
        if raw >= (1 << 55):
            return Param(type="lit", index=raw - (1 << 56))
        return Param(type="lit", index=raw)

    index = raw & PARAM_INDEX_MASK
    if index >= (1 << 55):
        index -= (1 << 56)
    ptype = PARAM_TAGS.get(tag, f"unk{tag}")
    return Param(type=ptype, index=index)

def encode_param(param: Param) -> int:
    if param.type == "lit":
        return param.index

    if param.type.startswith("unk"):
        tag = int(param.type[3:])
    else:
        tag = TAG_FROM_NAME.get(param.type, 0)
    return (tag << OP_NUM_VALUE_BITS) | param.index

def decode_params(params: List[int]) -> List[Param]:
    return [decode_param(p) for p in params]

def encode_params(params: List[Param]) -> List[int]:
    return [encode_param(p) for p in params]
