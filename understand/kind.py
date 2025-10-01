from typing import List, Dict, Optional, Union, Tuple, Any

class Kind:
    @staticmethod
    def check(self, kindstring: str) -> bool:
        """
        Return true if the kind matches the filter string kindstring.

        Parameters:
            kindstring (str): a kindstring to match

        Returns:
            bool: True if kind matches
        """
        pass

    @staticmethod
    def inv(self) -> Kind:
        """
        Return the logical inverse of a reference kind.

        Raises:
            UnderstandError: if called with an entity kind

        Returns:
            Kind: the inverse reference kind

        For example, the inverse of a “call” reference is a “callby” reference. This will throw an UnderstandError if called with an entity kind.
        """
        pass

    @staticmethod
    def list_entity(self, entkind: Optional[str] = None) -> List[Kind]:
        """
        Return the list of entity kinds that match the filter entkind.

        Parameters:
            entkind (str or None): optional, a kindstring to match

        Returns:
            list[Kind]: a list of matching kinds

        If no entkind is given, all entity kinds are returned. For example, to get the list of all c function entity kinds:

            kinds = Kind.list_entity(“c function”)
        """
        pass

    @staticmethod
    def list_reference(self, refkind: Optional[str] = None) -> List[Kind]:
        """
        Return the list of reference kinds that match the filter refkind.

        Parameters:
            refkind (str or None): optional, a kindstring to match

        Returns:
            list[Kind]: a list of matching kinds

        If no refkind is given, all reference kinds are returned. For example, to get the list of all ada declare reference kinds:

            kinds = Kind.list_entity(“ada declare”)
        """
        pass

    @staticmethod
    def longname(self) -> str:
        """
        Return the long form of the kind name.

        Returns:
            str: the long form of the kind name

        This is usually more detailed than desired for human reading. It is the same as repr(kind)
        """
        pass

    @staticmethod
    def name(self) -> str:
        """
        Return the name of the kind.

        Returns:
            str: the name of the kind

        This is the same as str(kind).
        """
        pass
