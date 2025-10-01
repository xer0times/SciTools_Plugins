from typing import List, Dict, Optional, Union, Tuple, Any
from .cache import Cache
from .ent import Ent

class AutomaticArch:
    """
    Automatic architecture plugin architecture object.

    This object is provided to an automatic architecture plugin's `generate()` function. Use the `map()` method to define the architecture.
    """

    @staticmethod
    def cache(self, id: Optional[str] = None) -> Optional['Cache']:
        """
        Return a cache that can be used to store, retrieve, and share data.

        Args:
            id (Optional[str]): The identifier for the cache. If not given, it will be a script-specific identifier.

        Returns:
            Optional[Cache]: A cache object, or `None` if caching is not available.
        """
        pass

    @staticmethod
    def is_aborted(self) -> bool:
        """
        Return `True` if architecture generation has been aborted by the user.

        Returns:
            bool: `True` if architecture generation has been aborted, `False` otherwise.
        """
        pass

    @staticmethod
    def map(self, ent: Ent, name: str) -> None:
        """
        Map an entity to the given name within this architecture.

        Args:
            ent (Ent): The entity to map.
            name (str): Forward slash separated long name.
        """
        pass
