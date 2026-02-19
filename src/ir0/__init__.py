"""Interlay IR layer.

IR1 adds module-aware documents and bundle support so decompilers can target
multiple Module System txt files, not only scripts.txt.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Union
import json
import re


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
        # Normalize legacy quick-string type to string in IR.
        if ptype == "qstr":
            ptype = "string"
        if "id" in data:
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


@dataclass
class ScriptDefinition:
    """scripts.txt record in IR form."""

    id: str
    operations: List[Operation] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "operations": [op.to_dict() for op in self.operations],
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ScriptDefinition":
        return cls(
            id=data["id"],
            operations=[Operation.from_dict(op) for op in data.get("operations", [])],
        )


@dataclass
class ModuleDocument:
    """Generic module file IR.

    Example kinds: scripts, items, troops, mission_templates, dialogs, ...
    """

    kind: str
    source_file: str
    version: int
    header: str
    records: List[Dict[str, Any]] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "kind": self.kind,
            "source_file": self.source_file,
            "version": self.version,
            "header": self.header,
            "records": self.records,
            "metadata": self.metadata,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ModuleDocument":
        return cls(
            kind=data["kind"],
            source_file=data["source_file"],
            version=data["version"],
            header=data.get("header", ""),
            records=list(data.get("records", [])),
            metadata=dict(data.get("metadata", {})),
        )


@dataclass
class ScriptsDocument:
    """Typed scripts module document."""

    version: int = 1
    scripts: List[ScriptDefinition] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "version": self.version,
            "scripts": [script.to_dict() for script in self.scripts],
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ScriptsDocument":
        return cls(
            version=data.get("version", 1),
            scripts=[ScriptDefinition.from_dict(s) for s in data.get("scripts", [])],
        )

    def to_module_document(self) -> ModuleDocument:
        return ModuleDocument(
            kind="scripts",
            source_file="scripts.txt",
            version=self.version,
            header=f"scriptsfile version {self.version}",
            records=[s.to_dict() for s in self.scripts],
        )

    @classmethod
    def from_module_document(cls, doc: ModuleDocument) -> "ScriptsDocument":
        if doc.kind != "scripts":
            raise ValueError(f"Expected scripts module, got '{doc.kind}'")
        return cls(
            version=doc.version,
            scripts=[ScriptDefinition.from_dict(r) for r in doc.records],
        )

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)

    @classmethod
    def from_json(cls, json_str: str) -> "ScriptsDocument":
        return cls.from_dict(json.loads(json_str))

    def save(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.to_json())

    @classmethod
    def load(cls, path: str) -> "ScriptsDocument":
        with open(path, "r", encoding="utf-8") as f:
            return cls.from_json(f.read())


@dataclass
class TextEntry:
    """Unified text resource entry."""

    id: str
    value: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "value": self.value,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TextEntry":
        return cls(
            id=data["id"],
            value=data["value"],
        )


@dataclass
class TextResourcesDocument:
    """Typed text document with optional quick-string merge behavior."""

    strings_version: int = 1
    quick_strings_version: int = 1
    merge_quick_strings: bool = True
    entries: List[TextEntry] = field(default_factory=list)
    text_variables: Dict[str, str] = field(default_factory=dict)  # name -> entry id
    warnings: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "strings_version": self.strings_version,
            "quick_strings_version": self.quick_strings_version,
            "merge_quick_strings": self.merge_quick_strings,
            "entries": [entry.to_dict() for entry in self.entries],
            "text_variables": dict(self.text_variables),
            "warnings": list(self.warnings),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TextResourcesDocument":
        return cls(
            strings_version=data.get("strings_version", 1),
            quick_strings_version=data.get("quick_strings_version", 1),
            merge_quick_strings=data.get("merge_quick_strings", True),
            entries=[TextEntry.from_dict(entry) for entry in data.get("entries", [])],
            text_variables=dict(data.get("text_variables", {})),
            warnings=list(data.get("warnings", [])),
        )

    def to_module_document(self) -> ModuleDocument:
        return ModuleDocument(
            kind="texts",
            source_file="strings.txt+quick_strings.txt",
            version=self.strings_version,
            header=f"stringsfile version {self.strings_version}",
            records=[entry.to_dict() for entry in self.entries],
            metadata={
                "quick_strings_version": self.quick_strings_version,
                "merge_quick_strings": self.merge_quick_strings,
                "text_variables": dict(self.text_variables),
                "warnings": list(self.warnings),
            },
        )

    @classmethod
    def from_module_document(cls, doc: ModuleDocument) -> "TextResourcesDocument":
        if doc.kind != "texts":
            raise ValueError(f"Expected texts module, got '{doc.kind}'")
        return cls(
            strings_version=doc.version,
            quick_strings_version=doc.metadata.get("quick_strings_version", 1),
            merge_quick_strings=doc.metadata.get("merge_quick_strings", True),
            entries=[TextEntry.from_dict(record) for record in doc.records],
            text_variables=dict(doc.metadata.get("text_variables", {})),
            warnings=list(doc.metadata.get("warnings", [])),
        )

    def resolve(self, token: str) -> Dict[str, str]:
        """Resolve a text token to either a literal or id reference.

        - `{=!}hello world` -> {"kind": "literal", "value": "hello world"}
        - `str_example`      -> {"kind": "id", "id": "example"}
        - `qstr_example`     -> {"kind": "id", "id": "!example"}
        """
        if token.startswith("{=!}"):
            return {"kind": "literal", "value": token[len("{=!}") :]}
        if token.startswith("str_"):
            return {"kind": "id", "id": token[4:]}
        if token.startswith("qstr_"):
            return {"kind": "id", "id": f"!{token[5:]}"}
        return {"kind": "id", "id": token}

    @staticmethod
    def _sanitize_string_stem(stem: str) -> str:
        value = stem.strip().lower()
        if value.startswith("str_"):
            value = value[4:]
        elif value.startswith("qstr_"):
            value = value[5:]
        if value.startswith("!"):
            value = value[1:]
        value = re.sub(r"[^a-z0-9_]+", "_", value)
        value = re.sub(r"_+", "_", value).strip("_")
        return value or "auto"

    @staticmethod
    def _split_localized_value(raw: str) -> tuple[Optional[str], str]:
        """Split localized text syntax.

        Supported forms:
        - "{=my_id}Some text"
        - "{=!temp_note}Some text"  -> treated as temporary literal
        - "Some text"               -> treated as temporary literal
        """
        match = re.match(r"^\{=([^}]*)\}(.*)$", raw, flags=re.DOTALL)
        if not match:
            return None, raw
        return match.group(1).strip(), match.group(2)

    def _find_entry(self, entry_id: str) -> Optional[TextEntry]:
        for entry in self.entries:
            if entry.id == entry_id:
                return entry
        return None

    def to_module_text_token(self, entry_id: str) -> str:
        """Convert a text entry to module-system level token.

        Rules:
        - canonical strings (`id`) -> `str_<id>`
        - quick-origin entries (`!id`) in split mode -> `qstr_<id>`
        - quick-origin entries (`!id`) in merged mode -> `{=!}<text>`
        """
        entry = self._find_entry(entry_id)
        if entry is None:
            raise KeyError(f"Unknown text entry id: '{entry_id}'")

        if entry.id.startswith("!"):
            if self.merge_quick_strings:
                return f"{{=!}}{entry.value}"
            return f"qstr_{entry.id[1:]}"

        return f"str_{entry.id}"

    def register_string_id(self, preferred_id: str, value: str) -> str:
        """Register localized string id with collision handling.

        If the same id already exists with a different value, suffix `_1`, `_2`, ...
        and add a warning.
        """
        base_id = self._sanitize_string_stem(preferred_id)

        existing = self._find_entry(base_id)
        if existing is None:
            self.entries.append(
                TextEntry(
                    id=base_id,
                    value=value,
                )
            )
            return base_id
        if existing.value == value:
            return base_id

        suffix = 1
        while True:
            candidate = f"{base_id}_{suffix}"
            existing_candidate = self._find_entry(candidate)
            if existing_candidate is None:
                self.entries.append(
                    TextEntry(
                        id=candidate,
                        value=value,
                    )
                )
                self.warnings.append(
                    f"Localization id collision for 'str_{base_id}'. "
                    f"Added '{candidate}' for different text."
                )
                return candidate
            if existing_candidate.value == value:
                return candidate
            suffix += 1

    def resolve_localized_text(self, raw: str) -> Dict[str, str]:
        """Resolve localized input text using Interlay text rules.

        Returns:
        - {"kind": "id", "id": "..."} for `{=my_id}...` entries
        - {"kind": "literal", "value": "..."} for temp/ignored entries
        """
        key, body = self._split_localized_value(raw)
        if key is None:
            return {"kind": "literal", "value": body}
        if key == "" or key.startswith("!"):
            return {"kind": "literal", "value": body}

        resolved_id = self.register_string_id(key, body)
        return {"kind": "id", "id": resolved_id}

    def define_text_variable(self, name: str, value: str) -> str:
        """Create/update a text variable represented as quick-style `!id`."""
        stem = self._sanitize_string_stem(name)
        entry_id = f"!qvar_{stem}"
        self.text_variables[name] = entry_id

        for entry in self.entries:
            if entry.id == entry_id:
                entry.value = value
                return entry_id

        self.entries.append(
            TextEntry(
                id=entry_id,
                value=value,
            )
        )
        return entry_id

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)

    @classmethod
    def from_json(cls, json_str: str) -> "TextResourcesDocument":
        return cls.from_dict(json.loads(json_str))

    def save(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.to_json())

    @classmethod
    def load(cls, path: str) -> "TextResourcesDocument":
        with open(path, "r", encoding="utf-8") as f:
            return cls.from_json(f.read())


@dataclass
class ModuleBundle:
    """Top-level IR container for multiple module files."""

    schema: str = "interlay.ir1"
    modules: Dict[str, ModuleDocument] = field(default_factory=dict)

    def upsert(self, module: ModuleDocument) -> None:
        self.modules[module.kind] = module

    def get(self, kind: str) -> Optional[ModuleDocument]:
        return self.modules.get(kind)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema": self.schema,
            "modules": {kind: mod.to_dict() for kind, mod in self.modules.items()},
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ModuleBundle":
        modules: Dict[str, ModuleDocument] = {}
        for kind, raw in data.get("modules", {}).items():
            modules[kind] = ModuleDocument.from_dict(raw)
        return cls(schema=data.get("schema", "interlay.ir1"), modules=modules)

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)

    @classmethod
    def from_json(cls, json_str: str) -> "ModuleBundle":
        return cls.from_dict(json.loads(json_str))

    def save(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.to_json())

    @classmethod
    def load(cls, path: str) -> "ModuleBundle":
        with open(path, "r", encoding="utf-8") as f:
            return cls.from_json(f.read())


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
        if ptype == "qstr":
            ptype = "string"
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
    if ptype == "qstr":
        ptype = "string"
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


# Legacy names kept as aliases while the rest of the codebase migrates.
Script = ScriptDefinition
ScriptsFile = ScriptsDocument
