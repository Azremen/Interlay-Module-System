from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
import json
import math
from .operations import Operation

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
    id: Optional[int] = None

    def validate(self) -> None:
        if self.id is not None and (type(self.id) is not int or self.id < 0):
            raise ValueError('Trigger id must be a nonnegative integer or omitted')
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
        if self.id is not None:
            data['id'] = self.id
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
            id=data.get('id'),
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
