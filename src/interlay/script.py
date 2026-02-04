from .base import Entity

class Script(Entity):
    """Base class for all scripts.
    
    Attributes:
        ID (int): The script ID/index from the original module system.
    """
    ID: int = -1
    
    def run(self):
        """Execute the script logic."""
        pass
