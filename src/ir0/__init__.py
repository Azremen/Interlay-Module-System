"""Interlay IR layer.

IR1 adds module-aware documents and bundle support so decompilers can target
multiple Module System txt files, not only scripts.txt.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Union
import json
import math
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


@dataclass
class TriggerDefinition:
    """An embedded operation block or a timed conditions/consequences pair."""

    check: float
    shape: str = "simple"
    delay: float = 0.0
    rearm: float = 0.0
    operations: List[Operation] = field(default_factory=list)
    conditions: List[Operation] = field(default_factory=list)
    consequences: List[Operation] = field(default_factory=list)
    name: Optional[str] = None

    def validate(self) -> None:
        if self.shape not in ("simple", "full"):
            raise ValueError(f"Unknown trigger shape: {self.shape!r}")
        for name in ("check", "delay", "rearm"):
            value = getattr(self, name)
            if type(value) not in (int, float) or not math.isfinite(value):
                raise ValueError(f"Trigger {name} must be a finite number")
        if self.shape == "simple" and (self.conditions or self.consequences or self.delay != 0 or self.rearm != 0):
            raise ValueError("Simple triggers have one operation block and no delay/rearm fields")
        if self.shape == "full" and self.operations:
            raise ValueError("Full triggers use separate conditions and consequences blocks")

    def blocks(self):
        if self.shape == "simple":
            return [("run", self.operations)]
        return [("conditions", self.conditions), ("run", self.consequences)]

    def to_dict(self) -> Dict[str, Any]:
        self.validate()
        data = {"shape": self.shape, "check": self.check}
        if self.name is not None:
            data["name"] = self.name
        if self.shape == "simple":
            data["operations"] = [op.to_dict() for op in self.operations]
        else:
            data.update(delay=self.delay, rearm=self.rearm,
                        conditions=[op.to_dict() for op in self.conditions],
                        consequences=[op.to_dict() for op in self.consequences])
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TriggerDefinition":
        result = cls(
            check=data["check"], shape=data["shape"], delay=data.get("delay", 0.0),
            rearm=data.get("rearm", 0.0), name=data.get("name"),
            operations=[Operation.from_dict(op) for op in data.get("operations", [])],
            conditions=[Operation.from_dict(op) for op in data.get("conditions", [])],
            consequences=[Operation.from_dict(op) for op in data.get("consequences", [])],
        )
        result.validate()
        return result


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

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)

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
    """A text's numeric slot, unprefixed localization key, and display value."""

    id: Optional[int] = None
    localization: Optional[str] = None
    value: str = ""
    kind: str = "string"

    @property
    def key(self) -> str:
        if self.localization is None:
            raise ValueError("Text localization has not been allocated")
        return ("!" if self.kind == "quick_string" else "") + self.localization

    def to_dict(self) -> Dict[str, Any]:
        return {
            "kind": self.kind,
            "id": self.id,
            "localization": self.localization,
            "value": self.value,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TextEntry":
        old_id = data.get("id")
        if isinstance(old_id, str):
            return cls(
                localization=old_id.removeprefix("!"),
                value=decode_text_value(data["value"]),
                kind="quick_string" if old_id.startswith("!") else "string",
            )
        return cls(id=old_id, localization=data.get("localization"),
                   value=data["value"], kind=data.get("kind", "string"))


def encode_text_value(value: str) -> str:
    return value.replace("\r\n", "\n").replace("\r", "\n").translate(
        str.maketrans(" \t\n", "__^")
    )


def decode_text_value(value: str) -> str:
    return value.replace("_", " ").replace("^", "\n")


def allocate_slots(requested: Dict[str, Optional[int]]) -> List[str]:
    """Preserve requested slots; assign remaining symbols to vacancies by name."""
    slots: List[Optional[str]] = [None] * len(requested)
    unassigned = []
    for key, index in sorted(requested.items()):
        if index is None or (type(index) is int and index == -1):
            unassigned.append(key)
        elif type(index) is not int or not 0 <= index < len(slots):
            raise ValueError(f"Invalid numeric ID {index!r} for {key}")
        elif slots[index] is not None:
            raise ValueError(f"Duplicate numeric ID {index}: {slots[index]} and {key}")
        else:
            slots[index] = key
    vacancies = (i for i, key in enumerate(slots) if key is None)
    for key, index in zip(unassigned, vacancies):
        slots[index] = key
    return slots


@dataclass
class TextResourcesDocument:
    """Typed text document with optional quick-string merge behavior."""

    strings_version: int = 1
    quick_strings_version: int = 1
    quick_strings_header: Optional[str] = None
    merge_quick_strings: bool = True
    entries: List[TextEntry] = field(default_factory=list)
    text_variables: Dict[str, str] = field(default_factory=dict)  # name -> symbolic reference key
    warnings: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "strings_version": self.strings_version,
            "quick_strings_version": self.quick_strings_version,
            "quick_strings_header": self.quick_strings_header,
            "merge_quick_strings": self.merge_quick_strings,
            "entries": [entry.to_dict() for entry in self.entries],
            "text_variables": dict(self.text_variables),
            "warnings": list(self.warnings),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TextResourcesDocument":
        document = cls(
            strings_version=data.get("strings_version", 1),
            quick_strings_version=data.get("quick_strings_version", 1),
            quick_strings_header=data.get("quick_strings_header"),
            merge_quick_strings=data.get("merge_quick_strings", True),
            entries=[TextEntry.from_dict(entry) for entry in data.get("entries", [])],
            text_variables=dict(data.get("text_variables", {})),
            warnings=list(data.get("warnings", [])),
        )
        # Migrate old textual `id` fields without reordering their numeric slots.
        counts = {"string": 0, "quick_string": 0}
        for raw, entry in zip(data.get("entries", []), document.entries):
            if entry.kind not in counts:
                raise ValueError(f"Unknown text kind: {entry.kind!r}")
            if isinstance(raw.get("id"), str):
                entry.id = counts[entry.kind]
            counts[entry.kind] += 1
        return document

    def to_module_document(self) -> ModuleDocument:
        return ModuleDocument(
            kind="texts",
            source_file="strings.txt+quick_strings.txt",
            version=self.strings_version,
            header=f"stringsfile version {self.strings_version}",
            records=[entry.to_dict() for entry in self.entries],
            metadata={
                "quick_strings_version": self.quick_strings_version,
                "quick_strings_header": self.quick_strings_header,
                "merge_quick_strings": self.merge_quick_strings,
                "text_variables": dict(self.text_variables),
                "warnings": list(self.warnings),
            },
        )

    @classmethod
    def from_module_document(cls, doc: ModuleDocument) -> "TextResourcesDocument":
        if doc.kind != "texts":
            raise ValueError(f"Expected texts module, got '{doc.kind}'")
        return cls.from_dict({**doc.metadata, "strings_version": doc.version, "entries": doc.records})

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
            if entry.key == entry_id:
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

        if entry.kind == "quick_string":
            if self.merge_quick_strings:
                return f"{{=!}}{entry.value}"
            return f"qstr_{entry.localization}"

        return f"str_{entry.localization}"

    def register_text(self, kind: str, value: str, localization: Optional[str] = None,
                      id: Optional[int] = None) -> TextEntry:
        """Register an explicit entry or generate a key using PK's 20-char rule."""
        if kind not in ("string", "quick_string") or not isinstance(value, str):
            raise ValueError("Texts require a valid kind and a string value")
        if id == -1 and type(id) is int:
            id = None
        if id is not None and (type(id) is not int or id < 0):
            raise ValueError(f"Invalid numeric text ID: {id!r}")
        prefix = "!" if kind == "quick_string" else ""
        automatic = localization is None
        if automatic:
            table = str.maketrans({**{c: "_" for c in " '`()-\t"}, ",": None, "|": None})
            full = value.replace("\r\n", "\n").replace("\r", "\n").replace("\n", "^").translate(table)
            if kind == "string":
                full = re.sub(r"[^a-z0-9_]", "_", full.lower())
            full = full or "text"
            length = min(len(full), 20)
            localization = full[:length]
        elif not isinstance(localization, str) or not localization or re.search(r"\s", localization):
            raise ValueError("Localization must be a nonempty key without whitespace")
        suffix = 1
        while True:
            existing = self._find_entry(prefix + localization)
            if existing is None:
                entry = TextEntry(id=id, localization=localization, value=value, kind=kind)
                self.entries.append(entry)
                return entry
            same_value = encode_text_value(existing.value) == encode_text_value(value)
            compatible_id = id is None or existing.id is None or id == existing.id
            if same_value and compatible_id:
                if id is not None:
                    existing.id = id
                return existing
            if not automatic:
                raise ValueError(f"Conflicting definition for text {prefix + localization!r}")
            if length < len(full):
                length += 1
                localization = full[:length]
            else:
                localization = f"{full}{suffix}"
                suffix += 1

    def allocate_ids(self) -> None:
        """Resolve numeric positions independently for strings and quick strings."""
        keys = set()
        for entry in self.entries:
            if entry.kind not in ("string", "quick_string"):
                raise ValueError(f"Unknown text kind: {entry.kind!r}")
            if entry.localization is None:
                raise ValueError("Register text before allocating numeric IDs")
            if not isinstance(entry.value, str):
                raise ValueError("Text values must be strings")
            if not isinstance(entry.localization, str) or not entry.localization or re.search(r"\s", entry.localization):
                raise ValueError(f"Invalid localization key: {entry.localization!r}")
            if entry.key in keys:
                raise ValueError(f"Duplicate text localization: {entry.key}")
            keys.add(entry.key)
        for kind in ("string", "quick_string"):
            entries = {entry.key: entry for entry in self.entries if entry.kind == kind}
            for index, key in enumerate(allocate_slots({key: entry.id for key, entry in entries.items()})):
                entries[key].id = index
        self.entries.sort(key=lambda entry: (entry.kind == "quick_string", entry.id))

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
                    localization=base_id,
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
                        localization=candidate,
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
            if entry.key == entry_id:
                entry.value = value
                return entry_id

        self.entries.append(
            TextEntry(
                localization=entry_id[1:],
                value=value,
                kind="quick_string",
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


# Legacy names kept as aliases while the rest of the codebase migrates.
Script = ScriptDefinition
ScriptsFile = ScriptsDocument
