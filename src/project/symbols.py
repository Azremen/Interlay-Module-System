"""Project symbol maps used by operation and metadata encoders."""
import json
from collections import Counter
from pathlib import Path
from src.ir0 import Param, ScriptsFile, encode_param, TextResourcesDocument
from src.catalog import ENTITY_FORMATS

class SymbolResolver:

    def __init__(self):
        self._string_to_index = {}
        self._qstring_to_index = {}
        self._script_to_index = {}
        self._global_to_index = {}
        self._record_maps = {spec.reference_type: {} for spec in ENTITY_FORMATS.values() if spec.reference_type is not None}

    def load_text_maps(self, texts_json_path: str | None):
        self._string_to_index = {}
        self._qstring_to_index = {}
        if not texts_json_path:
            return
        p = Path(texts_json_path)
        if not p.exists():
            return
        document = TextResourcesDocument.load(str(p))
        document.allocate_ids()
        counts = Counter(entry.key for entry in document.entries)
        for entry in document.entries:
            table = self._qstring_to_index if entry.kind == 'quick_string' else self._string_to_index
            if counts[entry.key] == 1:
                table[entry.localization] = entry.id

    def load_script_map(self, scripts_file: ScriptsFile):
        self._script_to_index = {}
        for idx, script in enumerate(scripts_file.scripts):
            self._script_to_index[script.id] = idx

    def _encode_param_with_text_ids(self, param):
        if isinstance(param, dict):
            param = Param.from_dict(param)
        elif not isinstance(param, Param) and hasattr(param, 'type'):
            param = Param(param.type, param.index)
        if not isinstance(param, Param):
            return param
        if isinstance(param.index, str):
            if param.type in self._record_maps:
                table = self._record_maps[param.type]
                if param.index not in table:
                    raise ValueError(f'Unknown {param.type} id: {param.index}')
                return encode_param(Param(param.type, table[param.index]))
            if param.type in ('script', 'global'):
                table = {'script': self._script_to_index, 'global': self._global_to_index}[param.type]
                if param.index not in table:
                    raise ValueError(f'Unknown {param.type} id: {param.index}')
                return encode_param(Param(param.type, table[param.index]))
            if param.type == 'string':
                quick = param.index.startswith('!')
                key = param.index[1:] if quick else param.index
                table = self._qstring_to_index if quick else self._string_to_index
                if key not in table:
                    raise ValueError(f'Unknown text id: {param.index}')
                return (22 if quick else 3) << 56 | table[key]
        return encode_param(param)

    def load_global_map(self, path):
        self._global_to_index = {}
        if path is None or not Path(path).exists():
            return None
        from src.ir0 import ModuleDocument
        from src.ir0.variables import GlobalVariablesTable
        table = GlobalVariablesTable(ModuleDocument.from_dict(json.loads(Path(path).read_text(encoding='utf-8'))))
        table.allocate()
        self._global_to_index = {r['name']: r['id'] for r in table.records if r['name'] is not None}
        return table

    def _load_record_map(self, path, kind):
        from src.compiler.owners import ordered_owners
        spec = ENTITY_FORMATS[kind]
        reference_type = spec.reference_type
        if reference_type is None:
            raise ValueError(f'Format {kind!r} has no reference type')
        self._record_maps[reference_type] = {}
        if path is not None and Path(path).exists():
            data = json.loads(Path(path).read_text(encoding='utf-8'))
            if data.get('kind') != kind or data.get('version') != spec.version:
                raise ValueError(f'Expected {kind} version {spec.version} document')
            self._record_maps[reference_type] = {r['name']: r['id'] for r in ordered_owners(data['records'], kind)}

    def load_record_maps(self, directory):
        self._record_maps = {}
        for kind, spec in ENTITY_FORMATS.items():
            if spec.reference_type is not None:
                self._load_record_map(Path(directory) / f'{kind}.json', kind)

    def reference_maps(self):
        return {**self._record_maps, 'script': self._script_to_index}
