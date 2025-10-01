from typing import List, Dict, Optional, Union, Tuple, Any
from .cache import Cache
from .db import Db
from .ent import Ent

class Check:
    """
    CodeCheck plugin check object.

    The `Check` object is passed to the `define_options(check)` and `check(check)` functions of CodeCheck plugins. It's used to retrieve arguments such as the database and to report violations. Plugins can define and retrieve custom Options with the `options()` method.

    """

    @staticmethod
    def cache(self, id: Optional[str] = None) -> Optional[Cache]:
        """
        Return a cache that can be used to store, retrieve, and share data.

        Args:
            id (Optional[str]): The identifier for the cache. If not given, it will be a script-specific identifier.

        Returns:
            Optional[Cache]: A cache object, or `None` if caching is not available.
        """
        pass

    @staticmethod
    def db(self) -> Db:
        """
        Return the database associated with this check.

        Returns:
            Db: The database.
        """
        pass

    @staticmethod
    def files(self) -> List[Ent]:
        """
        Return the list of files associated with this check.

        Returns:
            List[Ent]: The list of file entities.
        """
        pass

    @staticmethod
    def id(self) -> str:
        """
        Return the ID of this check.

        Returns:
            str: The check ID.
        """
        pass

    @staticmethod
    def is_aborted(self) -> bool:
        """
        Return `True` if the check has been aborted by the user.

        Returns:
            bool: `True` if the check has been aborted, `False` otherwise.
        """
        pass

    @staticmethod
    def option(self) -> 'Options':
        """
        Equivalent to `options()`.
        """
        pass

    @staticmethod
    def options(self) -> 'Options':
        """
        Return the Options object associated with this check.

        Returns:
            Options: The Options object associated with this check.
        """
        pass

    @staticmethod
    def violation(self, entity: Optional[Ent], file: Optional[Ent], line: int, column: int, text: str) -> 'CheckViolation':
        """
        Emit a violation of this check.

        Args:
            entity (Optional[Ent]): An entity causing the violation.
            file (Optional[Ent]): The file entity the violation occurs in.
            line (int): The line number of the violation.
            column (int): The column number of the violation.
            text (str): The text describing the violation. This can contain placeholders (%1, %2, etc) and any additional arguments will be used to populate the placeholders.

        Returns:
            CheckViolation: The violation object that was created.
        """
        pass
