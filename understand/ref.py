from typing import List, Dict, Optional, Union, Tuple, Any
from .ent import Ent
from.kind import Kind

class Ref:
    """
    An Understand reference.

    A reference connects is a connection between two entities. For example func1 calls func2 is a reference where func1 is the scope and func2 is the referenced ent. 
    The reference kind would be “call” represented with a Kind object. The string version of the kind is available with kindname and the direction (“call” versus “callby”) is available with isforward.

    References occur a location in the code. The location can be retrieved with file, line and column. A reference may have come from a macro expansion. 
    In that case, the text can be retrieved with macroexpansion.
    """

    @staticmethod
    def column(self) -> int:
        """
        Return the column in source where the reference occurred (8 tab width).

        Returns:
            int: The column.
        """
        pass

    @staticmethod
    def ent(self) -> Ent:
        """
        Return the entity being referenced.

        Returns:
            Ent: The referenced entity.
        """
        pass

    @staticmethod
    def file(self) -> Ent:
        """
        Return the file where the reference occurred.

        Returns:
            Ent: The file entity containing the reference.
        """
        pass

    @staticmethod
    def isforward(self) -> bool:
        """
        Return True if the reference is forward.

        Returns:
            bool: True if the reference is forward.
        """
        pass

    @staticmethod
    def kind(self) -> Kind:
        """
        Return the reference kind.

        Returns:
            Kind: The reference kind.
        """
        pass

    @staticmethod
    def kindname(self) -> str:
        """
        Return the short name of the reference kind.

        Returns:
            str: The kind name.
        """
        pass

    @staticmethod
    def line(self) -> int:
        """
        Return the line in source where the reference occurred.

        Returns:
            int: The line.
        """
        pass

    @staticmethod
    def macroexpansion(self) -> str:
        """
        Return the macro expansion text for the reference file, line, and column.

        Returns:
            str: The macro expansion text or None if no text is available.
        """
        pass

    @staticmethod
    def scope(self) -> Ent:
        """
        Return the entity performing the reference.

        Returns:
            Ent: The scope entity.
        """
        pass
