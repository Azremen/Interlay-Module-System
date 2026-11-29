"""Generate trigger sources using the script operation-block renderer."""

import json
from pathlib import Path
import re

from src.interlay.triggers import TRIGGER_NAMES
from src.ir0 import ModuleDocument, TriggerDefinition
from src.transpiler import ScriptTranspiler


class TriggerTranspiler(ScriptTranspiler):
    def transpile_definition(self, definition, class_name):
        definition.validate()
        extra = set()

        def number(value):
            if value in TRIGGER_NAMES:
                extra.add(TRIGGER_NAMES[value])
                return TRIGGER_NAMES[value]
            return repr(value)

        attributes = {'check': number(definition.check)}
        if definition.shape == 'full':
            attributes.update(delay=number(definition.delay), rearm=number(definition.rearm))
        blocks = [(name, [operation.to_dict() for operation in operations])
                  for name, operations in definition.blocks()]
        return self.transpile_class(
            class_name, 'interlay.triggers', 'Trigger' if definition.shape == 'full' else 'SimpleTrigger',
            attributes, blocks, sorted(extra), script_package='scripts.',
        )

    def transpile_documents(self, ir0_dir):
        directory = self.output_dir / 'triggers'
        directory.mkdir(parents=True, exist_ok=True)
        for kind in ('simple_triggers', 'triggers'):
            path = Path(ir0_dir) / f'{kind}.json'
            document = ModuleDocument.from_dict(json.loads(path.read_text(encoding='utf-8'))) if path.exists() else None
            if document is not None and document.kind != kind:
                raise ValueError(f'{path.name}: wrong document kind')
            content = []
            names = []
            for index, record in enumerate(document.records if document else []):
                definition = TriggerDefinition.from_dict(record)
                expected = 'simple' if kind == 'simple_triggers' else 'full'
                if definition.shape != expected:
                    raise ValueError(f'{kind}[{index}]: wrong trigger shape')
                name = re.sub(r'[^a-zA-Z0-9_]', '_', definition.name or f'trigger_{index:04d}')
                if not name.startswith('trigger_'):
                    name = 'trigger_' + name
                if name in names:
                    name = f'{name}_{index:04d}'
                while name in names:
                    name += '_'
                names.append(name)
                content.append(self.transpile_definition(definition, name))
            content.append(f'{kind} = [\n' + ''.join(f'    {name},\n' for name in names) + ']\n')
            (directory / f'{kind}.py').write_text('\n\n'.join(content), encoding='utf-8')
        (directory / '__init__.py').write_text(
            'from .simple_triggers import simple_triggers\nfrom .triggers import triggers\n', encoding='utf-8',
        )
