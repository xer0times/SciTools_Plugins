from typing import List, Dict, Optional, Union, Tuple, Any

class CFNode:
    """
    A node in a control flow graph.
    """

    @staticmethod
    def child_label(self, child: 'CFNode') -> Optional[str]:
        """
        Return the label from this node to the given child node.

        Args:
            child (CFNode): A child node.

        Returns:
            Optional[str]: The label or `None` if none. Most nodes do not have labelled children.
            
            Possible labels include:
                - "yes": conditionals/loops
                - "no": conditionals/loops
                - "<0": arith-if
                - "=0": arith-if
                - ">0": arith-if
                - "default": computed-goto, io-control
                - "end": io-control
                - "eor": io-control
                - "err": io-control
                - "0", "1", etc.: computed-goto
        """
        pass

    @staticmethod
    def children(self, flags: Optional[int] = None) -> List['CFNode']:
        """
        Return the children of this node.

        Args:
            flags (Optional[int]): Optional flags to control the type of children. The available flags are:
                - `understand.CFNode_Normal`
                - `understand.CFNode_Deferred`

                If flags are not provided, normal children are returned.

        Returns:
            List[CFNode]: A list of child nodes.
        """
        pass

    @staticmethod
    def column_begin(self) -> Optional[int]:
        """
        Return the beginning column number of the node, if available.

        Returns:
            Optional[int]: The beginning column number, or `None` if the information is not available.
        """
        pass

    @staticmethod
    def column_end(self) -> Optional[int]:
        """
        Return the ending column number of the node, if available.

        Returns:
            Optional[int]: The ending column number, or `None` if the information is not available.
        """
        pass

    @staticmethod
    def end_node(self) -> Optional['CFNode']:
        """
        Return the end node if applicable, otherwise `None`.

        Returns:
            Optional[CFNode]: The end node, or `None` if there is none. Structures such as loops and conditionals have an end node.
        """
        pass

    @staticmethod
    def kind(self) -> str:
        """
        Return the kind of the node.

        Returns:
            str: The kind of the node. Possible kinds are listed in the class docstring.
        """
        pass

    @staticmethod
    def line_begin(self) -> Optional[int]:
        """
        Return the beginning line number of the node, if available.

        Returns:
            Optional[int]: The beginning line number, or `None` if the information is not available.
        """
        pass

    @staticmethod
    def line_end(self) -> Optional[int]:
        """
        Return the ending line number of the node, if available.

        Returns:
            Optional[int]: The ending line number, or `None` if the information is not available.
        """
        pass
