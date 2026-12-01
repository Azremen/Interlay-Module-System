from .base import Entity

class OperationBlock(Entity):
    """Python macro source that emits a Warband operation block."""

    def run(self) -> object:
        pass


class Script(OperationBlock):
    """Base class for all scripts.
    
    Attributes:
        ID (int): The script ID/index from the original module system.
    """
    ID: int = -1
