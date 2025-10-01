from typing import List, Dict, Optional, Union, Tuple, Any
from .ent import Ent

class Atn:
    """
    An Understand annotation.

    Annotations can be obtained for a database (`understand.Db.annotations()`) or for an entity (`understand.Ent.annotations()`).

    """

    @staticmethod
    def author(self) -> str:
        """
        Return the author who created the annotation.

        Returns:
            str: The author of the annotation.
        """
        pass

    @staticmethod
    def date(self) -> str:
        """
        Return the date the annotation was last modified.

        Returns:
            str: The date and time the annotation was last modified, in the format "YYYY-MM-DDTHH:MM:SS".
        """
        pass

    @staticmethod
    def ent(self) -> Optional['Ent']:
        """
        Return the entity this annotation belongs to.

        Returns:
            Optional[Ent]: The entity this annotation belongs to, or `None` if the annotation is orphaned.
        """
        pass

    @staticmethod
    def line(self) -> int:
        """
        Return the line number if applicable.

        Returns:
            int: The line number (in the file) of the annotation, or -1 if the annotation is not a line annotation.
        """
        pass

    @staticmethod
    def text(self) -> str:
        """
        Return the text of the annotation.

        Returns:
            str: The text of the annotation.
        """
        pass
