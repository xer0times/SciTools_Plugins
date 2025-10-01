from typing import List, Dict, Optional, Union, Tuple, Any
from .ref import Ref
from .ent import Ent
from .arch import Arch

class Edge:
    """Graph plugin edge object"""

    @staticmethod
    def set(self, name: str, value: str) -> None:
        """Set edge attribute."""
        pass

    @staticmethod
    def sync(self, ref: Ref) -> None:
        """Sync edge to a reference."""
        pass

    @staticmethod
    def sync(self, arch: Arch) -> None:
        """Sync edge to an architecture."""
        pass

    @staticmethod
    def sync(self, ent: Ent, comparison_ent: Union[Ent, None] = None) -> None:
        """Sync edge to an entity."""
        pass

    @staticmethod
    def sync(self, file: Union[Ent, str], line: Union[int, None] = None, column: Union[int, None] = None) -> None:
        """Sync edge to a file location."""
        pass
