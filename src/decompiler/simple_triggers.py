"""simple_triggers.txt parser."""
from src.decompiler.trigger_blocks import TriggerTableDecompiler


class SimpleTriggersDecompiler(TriggerTableDecompiler):
    kind = 'simple_triggers'
    shape = 'simple'
    header = 'simple_triggers_file'
