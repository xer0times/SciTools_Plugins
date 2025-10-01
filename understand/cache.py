from typing import List, Dict, Optional, Union, Tuple, Any
from .ent import Ent

class Cache:

    """Cache object"""

    @staticmethod
    def clear(self) -> None:
        """Clear the cache."""
        pass

    @staticmethod
    def insert(self, value: Union[str, int, float, list], key: Optional[str] = None, file: Optional['Ent'] = None) -> None:
        """Store a value in the cache."""
        pass

    @staticmethod
    def is_empty(self) -> bool:
        """Return True if the cache is empty."""
        pass

    @staticmethod
    def value(self, key: Optional[str] = None, file: Optional['Ent'] = None, value: Optional[Union[str, int, float, list]] = None) -> Union[str, int, float, list, None]:
        """Return the value stored under key and/or file."""
        pass
