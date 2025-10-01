from typing import List, Dict, Optional, Union, Tuple, Any

from .ent import Ent
from .ref import Ref

class Arch:
    """
    An Understand architecture.

    An architecture groups entities into a tree-like structure. There are built-in architectures such as the "Directory Structure" architecture. The "Directory Structure" architecture groups file entities by path. Custom architectures can also be created. An architecture can contain entities and/or child architectures. These are retrieved with `ents()` and `children()` respectively. Dependencies, metrics, and graphs are available at an architecture level.

    """
    
    @staticmethod
    def children(self) -> List['Arch']:
        """
        Return the child architectures of this architecture.

        Returns:
            List[Arch]: The child architectures.
        """
        pass

    @staticmethod
    def contains(self, entity: Ent, recursive: Optional[bool] = False) -> bool:
        """
        Return `True` if the given entity is contained in this architecture.

        Args:
            entity (Ent): The entity to search for.
            recursive (Optional[bool]): If `True`, search child architectures as well. Defaults to `False`.

        Returns:
            bool: `True` if the entity is contained in this architecture, `False` otherwise.
        """
        pass

    @staticmethod
    def depends(self, recursive: Optional[bool] = True, group: Optional[bool] = False) -> Dict['Arch', List['Ref']]:
        """
        Return the dependencies of this architecture.

        Args:
            recursive (Optional[bool]): If `True`, include child architecture dependencies. Defaults to `True`.
            group (Optional[bool]): If `True`, group the returned keys into as few keys as possible. Defaults to `False`.

        Returns:
            Dict[Arch, List[Ref]]: A dictionary mapping dependent architectures to the references that cause the dependency.
        """
        pass

    @staticmethod
    def dependsby(self, recursive: Optional[bool] = True, group: Optional[bool] = False) -> Dict['Arch', List['Ref']]:
        """
        Return the architectures depended on by this architecture.

        Args:
            recursive (Optional[bool]): If `True`, include child architecture dependencies. Defaults to `True`.
            group (Optional[bool]): If `True`, group the returned keys into as few keys as possible. Defaults to `False`.

        Returns:
            Dict[Arch, List[Ref]]: A dictionary mapping architectures depended on by this architecture to the references that cause the dependency.
        """
        pass

    @staticmethod
    def draw(self, graph: str, filename: str, options: Optional[str] = None, variant: Optional[str] = None) -> None:
        """
        Generate a graphics file for the architecture.

        Args:
            graph (str): The name of the graph to generate.
            filename (str): The output file name.
            options (Optional[str]): Optional graph options.
            variant (Optional[str]): The variant of the graph to generate.

        Raises:
            understand.UnderstandError: If an error occurs during the drawing process.
        """
        pass

    @staticmethod
    def ents(self, recursive: Optional[bool] = False) -> List['Ent']:
        """
        Return the entities within this architecture.

        Args:
            recursive (Optional[bool]): If `True`, include entities from child architectures. Defaults to `False`.

        Returns:
            List[Ent]: The entities within this architecture.
        """
        pass

    @staticmethod
    def longname(self) -> str:
        """
        Return the long name of this architecture.

        Returns:
            str: The long name of the architecture.
        """
        pass

    @staticmethod
    def metric(self, metriclist: Union[List[str], Tuple[str, ...]]) -> Dict[str, Union[int, str, None]]:
        """
        Return the metric values for the given list of metric names.

        Args:
            metriclist (Union[List[str], Tuple[str, pass]]): A list or tuple of metric names.

        Returns:
            Dict[str, Union[int, str, None]]: A dictionary mapping metric names to their values. Values can be integers, strings containing decimal values, or `None` if the metric is not available.
        """
        pass

    @staticmethod
    def metrics(self) -> List[str]:
        """
        Return a list of metric names defined for this architecture.

        Returns:
            List[str]: The metric names defined for this architecture.
        """
        pass

    @staticmethod
    def name(self) -> str:
        """
        Return the short name of this architecture.

        Returns:
            str: The short name of the architecture.
        """
        pass

    @staticmethod
    def parent(self) -> Optional['Arch']:
        """
        Return the parent of this architecture, or `None` if it is a root architecture.

        Returns:
            Optional[Arch]: The parent architecture, or `None` if this is a root architecture.
        """
        pass
