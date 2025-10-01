from typing import List, Dict, Optional, Union, Tuple, Any
from .cfnode import CFNode

class CFGraph:
    """
    A control flow graph.

    Control flow graphs are returned from applicable entities with `understand.Ent.control_flow_graph()`. The graph contains control flow nodes which can be retrieved with `nodes()`. The edges out of each node are given with the `children()` method. Some nodes may be unreachable from the start node.

    """

    @staticmethod
    def is_trivial(self) -> bool:
        """
        Return `True` if the graph is trivial.

        Returns:
            bool: `True` if the graph is trivial.
        """
        pass

    @staticmethod
    def nodes(self) -> List['CFNode']:
        """
        Return a list of all nodes in the graph.

        Returns:
            List[CFNode]: All nodes in the graph.
        """
        pass

    @staticmethod
    def start(self) -> 'CFNode':
        """
        Return the start node of the graph.

        Returns:
            CFNode: The start node of the graph.
        """
        pass
