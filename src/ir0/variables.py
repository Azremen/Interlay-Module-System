"""Stable global slots with optional original names and Python source aliases."""

import keyword
import re

from src.ir0 import ModuleDocument, PARAM_INDEX_MASK


RESERVED_ALIASES = {'register_name', 'reset', 'scope'}


def valid_alias(alias):
    return (isinstance(alias, str) and alias.isascii() and alias.isidentifier()
            and not alias.startswith('_') and not keyword.iskeyword(alias)
            and alias not in RESERVED_ALIASES and not re.fullmatch(r'global_\d+', alias))


def alias_candidate(name):
    alias = re.sub(r'[^a-zA-Z0-9_]', '_', name.removeprefix('g_'))
    return alias if valid_alias(alias) else 'var_' + alias.lstrip('_')


class GlobalVariablesTable:
    def __init__(self, document=None):
        self.records = []
        self.metadata = dict(document.metadata) if document else {}
        if document is not None:
            if document.kind != 'variables':
                raise ValueError('Expected variables IR')
            ids, names, aliases = set(), set(), set()
            for record in document.records:
                for field, seen in [('id', ids), ('name', names), ('alias', aliases)]:
                    value = record.get(field)
                    if value is not None and value in seen:
                        raise ValueError(f'Duplicate global {field}: {value!r}')
                    seen.add(value)
                self.declare(**record)

    def declare(self, *, id=None, name=None, alias=None):
        if id is not None and (type(id) is not int or not 0 <= id <= PARAM_INDEX_MASK):
            raise ValueError('Global id must be a nonnegative integer slot')
        if name is not None and (not isinstance(name, str) or not name or any(c.isspace() for c in name)):
            raise ValueError('Global name must be a nonempty token')
        if name is None and (id is None or alias is not None):
            raise ValueError('An unnamed global requires a numeric slot and no alias')
        if alias is not None and not valid_alias(alias):
            raise ValueError(f'Invalid global source alias: {alias!r}')
        existing = next((r for r in self.records if name is not None and r['name'] == name), None)
        occupied = next((r for r in self.records if id is not None and r['id'] == id), None)
        if existing is not None and id is not None and existing['id'] not in (None, id):
            raise ValueError(f'Global {name!r} already reserves slot {existing["id"]}')
        if occupied is not None and occupied is not existing and name is not None and occupied['name'] is not None:
            raise ValueError(f'Global slot {id} already belongs to {occupied["name"]!r}')
        record = existing if existing is not None else occupied
        if existing is not None and occupied is not None and occupied is not existing:
            self.records.remove(occupied)
        if record is None:
            record = {'id': id, 'name': name, 'alias': None}
            self.records.append(record)
        if id is not None:
            record['id'] = id
        if name is not None:
            record['name'] = name
        if alias is not None:
            if any(r is not record and r['alias'] == alias for r in self.records):
                raise ValueError(f'Duplicate global source alias: {alias}')
            record['alias'] = alias
        self._assign_aliases()
        return record

    def _assign_aliases(self):
        used = {r['alias'] for r in self.records if r['alias'] is not None}
        for record in self.records:
            if record['name'] is None or record['alias'] is not None:
                continue
            base = alias_candidate(record['name'])
            alias = base
            suffix = 2
            while alias in used:
                alias = f'{base}_{suffix}'
                suffix += 1
            record['alias'] = alias
            used.add(alias)

    def use_alias(self, alias):
        if not valid_alias(alias):
            raise ValueError(f'Invalid global source alias: {alias!r}')
        record = next((r for r in self.records if r['alias'] == alias), None)
        if record is None:
            original = next((r for r in self.records if r['name'] == alias), None)
            if original is not None:
                raise ValueError(f'Global name {alias!r} already uses source alias {original["alias"]!r}; '
                                 'use that alias or declare a distinct original name')
            record = self.declare(name=alias, alias=alias)
        return record['name']

    def reserve(self, index):
        return self.declare(id=index)

    def allocate(self):
        next_id = max((r['id'] for r in self.records if r['id'] is not None), default=-1) + 1
        for record in sorted((r for r in self.records if r['id'] is None), key=lambda r: r['name']):
            if next_id > PARAM_INDEX_MASK:
                raise ValueError('Global variable slots exhausted')
            record['id'] = next_id
            next_id += 1
        self.records.sort(key=lambda r: r['id'])

    def to_document(self):
        self.allocate()
        return ModuleDocument(kind='variables', source_file='variables.txt', version=1, header='',
                              records=[dict(r) for r in self.records], metadata=dict(self.metadata))

    def source_map(self):
        return {key: r['alias'] for r in self.records if r['name'] is not None
                for key in (r['name'], r['id']) if key is not None}

    def export_names(self):
        """Fill unnamed/gap slots explicitly without moving any known names."""
        self.allocate()
        by_id = {r['id']: r['name'] for r in self.records}
        used = {name for name in by_id.values() if name is not None}
        names = []
        for index in range(max(by_id, default=-1) + 1):
            name = by_id.get(index)
            if name is None:
                name = f'__interlay_global_{index}'
                while name in used:
                    name += '_'
                used.add(name)
            names.append(name)
        return '\n'.join(names) + ('\n' if names else '')
