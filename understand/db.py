from typing import List, Dict, Optional, Union, Tuple, Any
import re
from .arch import Arch
from .atn import Atn
from .ent import Ent
from .violation import Violation

class Db:
    """
    An Understand database.
    
    With the exception of Db.close(), all methods require an open database. 
    A database is opened with the module function open(). 
    Once opened, the database can be used to retrieve entities and architectures. 
    Project level metrics are also available.
    """

    @staticmethod
    def add_annotation_file(self) -> None:
        """
        [DEPRECATED] Deprecated since version 6.0.
        
        Deprecated method for adding an annotation file to the database.
        """
        pass

    @staticmethod
    def annotations(self) -> List[Atn]:
        """
        Return a list of annotations for the database.

        Returns:
            List[Atn]: All the annotations in the database.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def archs(self, ent: 'Ent') -> List['Arch']:
        """
        Return a list of architectures that contain the entity.

        Parameters:
            ent (Ent): The entity.

        Returns:
            List[Arch]: Architectures that contain the entity.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def close(self) -> None:
        """
        Close the database.

        This allows a new database to be opened. 
        It will never throw an error and is safe to call even if the database is already closed. 
        After the database is closed, accessing objects associated with the database (ents, refs, etc.) can cause Python to crash.
        """
        pass

    @staticmethod
    def comparison_db(self) -> Optional['Db']:
        """
        Return the comparison database associated with this database.

        Returns:
            Optional[Db]: The comparison database if set, None otherwise.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def ent_from_id(self, id: int) -> 'Ent':
        """
        Return the entity associated with the id.

        Parameters:
            id (int): The id of the entity.

        Returns:
            Ent: The associated entity.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def ents(self, kindstring: Optional[str] = None) -> List['Ent']:
        """
        Return a list of entities in the database.

        Parameters:
            kindstring (Optional[str]): A language-specific entity filter string.

        Returns:
            List[Ent]: A list of entities.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def language(self) -> Tuple[str, ...]:
        """
        Return a tuple with project languages.

        Returns:
            Tuple[str, pass]: The languages enabled in the project.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def lookup(self, name: Union[str, re.Pattern], kindstring: Optional[str] = None) -> List['Ent']:
        """
        Return a list of entities that match the specified name.

        Parameters:
            name (Union[str, re.Pattern]): A regular expression, either compiled or as a string.
            kindstring (Optional[str]): A language-specific entity filter string.

        Returns:
            List[Ent]: A list of matching entities.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def lookup_arch(self, longname: str) -> Optional[Arch]:
        """
        Return the architecture with the given longname, or None if not found.

        Parameters:
            longname (str): The architecture’s long name.

        Returns:
            Optional[Arch]: The architecture if found, None otherwise.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def lookup_uniquename(self, uniquename: str) -> Optional[Ent]:
        """
        Return the entity identified by uniquename.

        Parameters:
            uniquename (str): The unique name of the entity, returned by Ent.uniquename().

        Returns:
            Optional[Ent]: The entity if found, None otherwise.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def metric(self, metriclist: List[str]) -> Dict[str, Union[int, str, None]]:
        """
        Return the metric value for each item in metriclist.

        Parameters:
            metriclist (List[str]): A list of metric names.

        Returns:
            Dict[str, Union[int, str, None]]: The metrics and values.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def metrics(self) -> List[str]:
        """
        Return a list of project level metric names.

        Returns:
            List[str]: A list of project level metric names.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def metrics_treemap(self, file: str, sizemetric: str, colormetric: str, enttype: Optional[str] = None, arch: Optional[Arch] = None) -> None:
        """
        Export a metrics treemap.

        Parameters:
            file (str): The output file name. This must end in .jpg or .png.
            sizemetric (str): The API metric name of the metric determining size.
            colormetric (str): The API metric name of the metric determining color.
            enttype (Optional[str]): The type of entities to use. This must be “file” “class” or “function”. “file” is the default.
            arch (Optional[Arch]): An architecture to group by. If not specified the graph will be flat.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def name(self) -> str:
        """
        Return the filename of the database.

        Returns:
            str: The filename of the database.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def relative_file_name(self, absolute_path: str) -> str:
        """
        Return the relative file path.

        Parameters:
            absolute_path (str): The absolute file path.

        Returns:
            str: The relative file path.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def root_archs(self) -> List[Arch]:
        """
        Return the root architectures for the database.

        Returns:
            List[Arch]: The root architectures.
        
        Raises:
            UnderstandError: If the database is not open.
        """
        pass

    @staticmethod
    def violations(self) -> List[Violation]:
        """
        Return a list of violations for the
        """
        pass
