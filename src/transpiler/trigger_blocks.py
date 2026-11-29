"""Generate trigger sources using the script operation-block renderer."""


from src.interlay.triggers import TRIGGER_NAMES
from src.transpiler.operations import OperationRenderer


class TriggerTranspiler(OperationRenderer):
    def transpile_definition(self, definition, class_name):
        definition.validate()
        extra = set()

        def number(value):
            if value in TRIGGER_NAMES:
                extra.add(TRIGGER_NAMES[value])
                return TRIGGER_NAMES[value]
            return repr(value)

        attributes = {'check': number(definition.check)}
        if definition.id is not None:
            attributes = {'id': repr(definition.id), **attributes}
            if definition.name is not None and definition.name != class_name:
                attributes['name'] = repr(definition.name)
        if definition.shape == 'full':
            attributes.update(delay=number(definition.delay), rearm=number(definition.rearm))
        blocks = [(name, [operation.to_dict() for operation in operations])
                  for name, operations in definition.blocks()]
        return self.transpile_class(
            class_name, 'interlay.triggers', 'Trigger' if definition.shape == 'full' else 'SimpleTrigger',
            attributes, blocks, sorted(extra), script_package='scripts.',
        )
