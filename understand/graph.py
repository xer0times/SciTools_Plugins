from typing import List, Dict, Optional, Union, Tuple, Any
from .arch import Arch
from . graph import Graph
from .db import Db
from .edge import Edge
from .legend import Legend
from .node import Node
from .options import Options

class Graph:

    @staticmethod
    def cache(self, id: str) -> Optional[Cache]:
        """
        Return a cache that can be used to store, retrieve, and share data.

        Caches are globally accessible and modifiable from all plugins so graph plugins would normally use this only to access built-in caches.

        This function may return None if caching is not available.

        Parameters:
            id (str): the cache identifier

        Returns:
            Cache: a cache object or None
        """
        pass


    @staticmethod
    def cluster(self, label: Optional[str] = None, arch: Optional[Arch] = None) -> Graph:
        """
        Add a cluster subgraph to the graph.

        Parameters:
            label (str or None): optional, a label for the cluster
            arch (Arch or None): an architecture to sync

        Returns:
            Graph: the new cluster
        """
        pass


    @staticmethod
    def db(self) -> Db:
        """
        Return the database associated with this graph.

        Returns:
            Db: the database
        """
        pass

    @staticmethod
    def default(self, name: str, value: str, kinds: Optional[str] = None) -> None:
        """
        Set graph defaults.

        Parameters:
            name (str): the attribute name
            value (str): the attribute value
            kinds (str or None): optional, the kinds this applies to. Valid kinds are "graph", "node", and "edge". This defaults to "graph,node,edge" when not provided, applying to all three kinds.

        Returns:
            None
        """
        pass


    @staticmethod
    def edge(self, node1: Node, node2: Node, label: Optional[str] = None) -> Edge:
        """
        Add an edge between two nodes in the graph.

        Parameters:
            node1 (Node): the tail (source) node of the edge
            node2 (Node): the head (destination) node of the edge
            label (str or None): optional, a label for the edge

        Returns:
            Edge: the new edge
        """
        pass


    @staticmethod
    def legend(self) -> Legend:
        """
        Return the Legend object associated with this graph.

        Returns:
            Legend: the legend object for the graph

        Defining a legend is optional. Legends are only visible in the Understand GUI and can be toggled on and off from the graph toolbar.
        """
        pass


    @staticmethod
    def node(self, label: str, ent: Optional[Ent] = None) -> Node:
        """
        Add a node to the graph.

        Parameters:
            label (str): The node's label
            ent (Ent or None): an entity to sync

        Returns:
            Node: the new node

        Providing an ent argument is equivalent to calling sync on the returned node object:

        node = graph.node("label")
        node.sync(ent)
        """
        pass


    @staticmethod
    def options(self) -> Options:
        """
        Return the Options object associated with this graph.

        Returns:
            Options: the associated options

        Defined options will appear in the context menu of the graph. Retrieve the values using lookup. Note that graph options only support define, not any of the ui Option methods such as <Options.checkbox>().
        """
        pass

    @staticmethod
    def set(self, name: str, value: str) -> None:
        """
        Set graph attribute.

        Parameters:
            name (str): the attribute name
            value (str): the attribute value

        Returns:
            None
        """
        pass
