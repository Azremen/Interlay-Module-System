from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
import json
import re
from .allocation import allocate_slots
from .documents import ModuleDocument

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
        matches = [entry for entry in self.entries if entry.key == entry_id]
        if len(matches) > 1:
            raise ValueError(f'Ambiguous text localization {entry_id!r}; reference a declaration or numeric ID')
        return matches[0] if matches else None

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
        full = None
        if automatic:
            table = str.maketrans({**{c: "_" for c in " '`()-\t"}, ",": None, "|": None})
            full = value.replace("\r\n", "\n").replace("\r", "\n").replace("\n", "^").translate(table)
            if kind == "string":
                full = re.sub(r"[^a-z0-9_]", "_", full.lower())
            full = full or "text"
            length = min(len(full), 20)
            localization = full[:length]
        elif (not isinstance(localization, str)
              or (not localization and (kind != "quick_string" or id is None))
              or re.search(r"\s", localization)):
            raise ValueError("Localization must be a key without whitespace; only pinned quick strings may use an empty key")
        suffix = 1
        while True:
            matches = [entry for entry in self.entries if entry.key == prefix + localization]
            if id is not None and not automatic:
                pinned = [entry for entry in self.entries if entry.kind == kind and entry.id == id]
                if pinned:
                    existing = pinned[0]
                    if existing.localization == localization and encode_text_value(existing.value) == encode_text_value(value):
                        return existing
                    raise ValueError(f'Conflicting definition for numeric {kind} ID {id}')
                # Explicit slots distinguish repeated imported localization keys.
                if matches and all(entry.id is not None for entry in matches):
                    entry = TextEntry(id=id, localization=localization, value=value, kind=kind)
                    self.entries.append(entry)
                    return entry
            if len(matches) > 1 and not automatic:
                raise ValueError(f'Ambiguous text localization {prefix + localization!r}; supply a numeric ID')
            existing = matches[0] if matches else None
            if existing is None:
                entry = TextEntry(id=id, localization=localization, value=value, kind=kind)
                self.entries.append(entry)
                return entry
            same_value = encode_text_value(existing.value) == encode_text_value(value)
            compatible_id = id is None or existing.id is None or id == existing.id
            if same_value and compatible_id and len(matches) == 1:
                if id is not None:
                    existing.id = id
                return existing
            if full is None:
                raise ValueError(f"Conflicting definition for text {prefix + localization!r}")
            if len(localization) < len(full):
                localization = full[:len(localization) + 1]
            else:
                localization = f"{full}{suffix}"
                suffix += 1

    def allocate_ids(self) -> None:
        """Resolve numeric positions independently for strings and quick strings."""
        keys = {}
        for entry in self.entries:
            if entry.kind not in ("string", "quick_string"):
                raise ValueError(f"Unknown text kind: {entry.kind!r}")
            if entry.localization is None:
                raise ValueError("Register text before allocating numeric IDs")
            if not isinstance(entry.value, str):
                raise ValueError("Text values must be strings")
            if (not isinstance(entry.localization, str)
                or (not entry.localization and (entry.kind != "quick_string" or entry.id is None or entry.id == -1))
                or re.search(r"\s", entry.localization)):
                raise ValueError(f"Invalid localization key: {entry.localization!r}")
            keys.setdefault(entry.key, []).append(entry)
        for key, entries in keys.items():
            if len(entries) > 1 and any(entry.id is None or entry.id == -1 for entry in entries):
                raise ValueError(f'Repeated text localization {key!r} requires explicit numeric IDs')
        for kind in ("string", "quick_string"):
            ordered = sorted((entry for entry in self.entries if entry.kind == kind), key=lambda entry: entry.key)
            width = len(str(len(ordered)))
            entries = {f'{position:0{width}d}': entry for position, entry in enumerate(ordered)}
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
