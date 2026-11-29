"""Conservative trigger sharing and source names for trigger-owning records."""

import json
import keyword
import re

from src.ir0 import TriggerDefinition


def python_name(name, prefix='entity_'):
    symbol = re.sub(r'[^a-zA-Z0-9_]', '_', name)
    if not symbol or symbol[0].isdigit() or keyword.iskeyword(symbol) or symbol.startswith('__'):
        symbol = prefix + symbol
    return symbol


def trigger_fingerprint(record):
    data = TriggerDefinition.from_dict(record).to_dict()
    data.pop('name', None)
    data.pop('id', None)
    for field in ('check', 'delay', 'rearm'):
        if field in data:
            data[field] = float(data[field])
    for field in ('operations', 'conditions', 'consequences'):
        for operation in data.get(field, []):
            operation['flags'] = sorted(set(operation['flags']))
    return json.dumps(data, sort_keys=True, separators=(',', ':'))


def plan_trigger_sharing(records):
    """Share exact payloads across owners; retain every ordered attachment."""
    definitions = {}
    owners = {}
    attachments = []
    for owner_index, owner in enumerate(records):
        keys = []
        for record in owner['triggers']:
            key = trigger_fingerprint(record)
            definitions.setdefault(key, record)
            owners.setdefault(key, set()).add(owner_index)
            keys.append(key)
        attachments.append(keys)
    shared = {}
    for key in definitions:
        if len(owners[key]) > 1:
            shared[key] = f'common_trigger_{len(shared) + 1}'
    return definitions, attachments, shared
