"""triggers.txt source compilation and encoding."""
from src.compiler.trigger_blocks import TriggerEncoder, compile_trigger_table


def compile_source(definitions, recorder, texts, version=1):
    return compile_trigger_table(definitions, 'triggers', recorder, texts, version)


class TriggersCompiler(TriggerEncoder):
    def compile(self, document):
        if document.kind != 'triggers':
            raise ValueError('Expected triggers IR')
        return self.compile_table(document, 'full', 'triggersfile')
