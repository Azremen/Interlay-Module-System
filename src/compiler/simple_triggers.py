"""simple_triggers.txt source compilation and encoding."""
from src.compiler.trigger_blocks import TriggerEncoder, compile_trigger_table


def compile_source(definitions, recorder, texts, version=1):
    return compile_trigger_table(definitions, 'simple_triggers', recorder, texts, version)


class SimpleTriggersCompiler(TriggerEncoder):
    def compile(self, document):
        if document.kind != 'simple_triggers':
            raise ValueError('Expected simple_triggers IR')
        return self.compile_table(document, 'simple', 'simple_triggers_file')
