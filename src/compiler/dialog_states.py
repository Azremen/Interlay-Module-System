"""Optional dialogue-state metadata validation and source declarations."""
def state_name(value):
    if not isinstance(value, str) or not value.strip() or '\n' in value or '\r' in value:
        raise ValueError('Dialogue state names must be nonempty single-line labels')
    return value

def collect_states(modules, baseline):
    from interlay.dialogues import DialogueState
    ids, names = set(), set()
    for record in baseline:
        if type(record['id']) is not int or record['id'] < 0 or record['id'] in ids or record['name'] in names:
            raise ValueError('Invalid or duplicate dialogue state metadata')
        state_name(record['name'])
        ids.add(record['id'])
        names.add(record['name'])
    by_name = {r['name']: dict(r) for r in baseline if r.get('name') is not None}
    seen = set()
    def collect(value):
        if id(value) in seen:
            return
        seen.add(id(value))
        if isinstance(value, DialogueState):
            state_name(value.name)
            if value.id is not None and (type(value.id) is not int or value.id < 0):
                raise ValueError('Dialogue state IDs must be nonnegative integers')
            old = by_name.get(value.name)
            if old and value.id is not None and old['id'] != value.id:
                raise ValueError(f'Conflicting dialogue state ID for {value.name}')
            by_name[value.name] = {'name': value.name, 'id': value.id if value.id is not None else (old['id'] if old else None)}
        elif isinstance(value, (list, tuple, dict)):
            for item in (value.values() if isinstance(value, dict) else value):
                collect(item)
    for module in modules:
        for name, value in vars(module).items():
            if not name.startswith('_'):
                collect(value)
    records = list(by_name.values())
    ids = [r['id'] for r in records if r['id'] is not None]
    if len(set(ids)) != len(ids):
        raise ValueError('Duplicate dialogue state slot')
    return records

def export_dialogue_states(document):
    records = document.metadata.get('states', [])
    if not records and 'states_source' not in document.metadata:
        return None
    by_id = {}
    used = set()
    for r in records:
        if type(r['id']) is not int or r['id'] < 0 or r['id'] in by_id or r['name'] in used:
            raise ValueError('Invalid or duplicate dialogue state metadata')
        state_name(r['name'])
        by_id[r['id']] = r['name']
        used.add(r['name'])
    lines = []
    for index in range(max(by_id, default=-1) + 1):
        name = by_id.get(index)
        if name is None:
            name = f'__interlay_state_{index}'
            while name in used:
                name += '_'
            used.add(name)
        lines.append(name)
    return '\n'.join(lines) + ('\n' if lines else '')
