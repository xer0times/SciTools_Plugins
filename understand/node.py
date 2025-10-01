from typing import List, Dict, Optional, Union, Tuple, Any
from .ref import Ref
from .arch import Arch
from .ent import Ent

class Node:
    """
    Graph plugin node object.

    A node in a graph. Nodes are created from Graph objects with node. Graphviz attributes can be set.
    Use sync to associate entities, references, or locations with the node.
    """

    @staticmethod
    def set(self, name: str, value: str) -> None:
        """
        Set node attribute.

        Parameters:
            name (str): The attribute name.
            value (str): The attribute value.

        Returns:
            None

        Refer to Graphviz for available attributes.
        """
        pass

    @staticmethod
    def sync(self, 
             ref: Optional[Ref] = None, 
             arch: Optional[Arch] = None, 
             ent: Optional[Ent] = None, 
             comparison_ent: Optional[Ent] = None, 
             file: Optional[Ent or str] = None, 
             line: Optional[int] = None, 
             column: Optional[int] = None) -> None:
        """
        Sync node to a reference, entities, or file location.

        Parameters:
            ref (Optional[Ref]): A reference to sync. Defaults to None.
            arch (Optional[Arch]): An architecture to sync. Defaults to None.
            ent (Optional[Ent]): An entity to sync. Defaults to None.
            comparison_ent (Optional[Ent]): An entity from the comparison database. Defaults to None.
            file (Optional[Ent or str]): A file entity or file path. Defaults to None.
            line (Optional[int]): A line number. Defaults to None.
            column (Optional[int]): A column number. Defaults to None.

        Returns:
            None
        """
        pass
