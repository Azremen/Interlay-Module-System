"""triggers.txt parser."""
from src.decompiler.trigger_blocks import TriggerTableDecompiler


class TriggersDecompiler(TriggerTableDecompiler):
    kind = 'triggers'
    shape = 'full'
    header = 'triggersfile'
