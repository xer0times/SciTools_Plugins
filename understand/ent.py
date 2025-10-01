from typing import List, Dict, Optional, Union, Tuple, Any
from .arch import Arch
from .atn import Atn
from .ent import Ent
from .cfgraph import CFGraph
from .ref import Ref
from .lexer import Lexer
from .violation import Violation

class Ent:
    """
    An Understand entity.

    An entity is anything Understand has information on from the project's source code, such as a file, class, function, or variable. The kind of the entity is returned from kind. Entities are connected to other entities through references like func1 calls func2. The refs method returns a list of references and the ref returns the first one.

    Attributes:
        _ent (Ent): The underlying Understand entity object.
    """

    @staticmethod
    def add_to_arch(self, arch: Union[str, Arch]) -> None:
        """
        Add the entity to the given architecture.

        Parameters:
            arch (str or Arch): the architecture to add the entity to. This can be the longname of the architecture (which does not have to exist) or an arch object

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def annotate(self, text: str, author: Optional[str] = None, offset: Optional[int] = None) -> None:
        """
        Add an annotation to the entity

        Parameters:
            text (str): the text of the annotation
            author (str or None): optional, the author of the annotation. Defaults to the current username
            offset (int or None): optional, a line number to annotate. When not provided, the annotation is associated with the entity rather than a line.

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def annotations(self) -> List[Atn]:
        """
        Return the annotations associated with the entity.

        Returns:
            list[Atn]: the list of annotations which may be empty
        """
        pass

    @staticmethod
    def comments(self, style: Optional[str] = None, raw: Optional[bool] = None, refkindstring: Optional[str] = None) -> Union[str, List[str]]:
        """
        Return the comments associated with the entity.

        Parameters:
            style (str or None): optional, the comments location. Either “before” or “after”
            raw (bool or None): optional, True will preserve the original formatting. False by default.
            refkindstring (str or None): optional, a reference kind string. Use to pick between define and declare references.

        Returns:
            str or list(str): the comments associated with the entity.

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def contents(self) -> str:
        """
        Return the contents of the entity.

        Returns:
            str: the entity’s contents

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def control_flow_graph(self) -> Optional[CFGraph]:
        """
        Return a control flow graph for the entity.

        Returns:
            CFGraph: the control flow graph if known or None

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def depends(self) -> Dict[Ent, List[Ref]]:
        """
        Return the dependencies of the class or file

        Returns:
            dict(Ent,list[Ref]): the dependencies as a dictionary

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def dependsby(self) -> Dict[Ent, List[Ref]]:
        """
        Return the ents depended on by the class or file

        Returns:
            dict(Ent,list[Ref]): the dependencies to this entity as a dictionary

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def draw(self, graph: str, filename: str, options: Optional[str] = None, variant: Optional[str] = None) -> None:
        """
        Generate a graphics file for the entity

        Parameters:
            graph (str): the name of the graph to generate
            filename (str): the output file
            options (str or None): optional, graph options
            variant (str or None): the variant of the graph to generate

        Raises:
            UnderstandError: if an error occurs
        """
        pass

    @staticmethod
    def ents(self, refkindstring: Optional[str] = None, entkindstring: Optional[str] = None) -> List[Ent]:
        """
        Return a list of entities that reference, or are referenced by, the entity.

        Parameters:
            refkindstring (str): a language-specific reference filter string
            entkindstring (str or None): a language-specific entity filter string

        Returns:
            list[Ent]: referenced entities

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def file_type(self) -> str:
        """
        Return the file type of the entity

        Returns:
            str: the file type of the entity

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def filerefs(self, refkindstring: Optional[str] = None, entkindstring: Optional[str] = None, unique: Optional[bool] = None) -> List[Ref]:
        """
        Return a list of all references that occur in a file entity.

        Parameters:
            refkindstring (str or None): optional, a language-specific reference filter string
            entkindstring (str or None): optional, a language-specific entity filter string
            unique (bool or None): optional, if True return only the first matching reference to each unique entity. False by default

        Returns:
            list(Ref): a list of references that occur in a file entity

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def freetext(self, option: str) -> Union[str, bool]:
        """
        Return extra parser information

        Parameters:
            option (str): the type of information

        Returns:
            str or bool: the value stored by the parser

        Raises:
            UnderstandError: if unknown option
        """
        pass

    @staticmethod
    def ib(self, options: Optional[str] = None) -> List[str]:
        """
        Return the Info Browser information for an entity.

        Parameters:
            options (str or None): formatting options

        Returns:
            list[str]: the Info Browser information

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def id(self) -> int:
        """
        Return a unique numeric identifier for the entity.

        Returns:
            int: a unique identifer

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def kind(self) -> Kind:
        """
        Return the kind object for the entity.

        Returns:
            Kind: the kind object for the entity.

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def kindname(self) -> str:
        """
        Return the simple name for the kind of the entity.

        Returns:
            str: the simple kind name

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def language(self) -> str:
        """
        Return the language of the entity

        Returns:
            str: the language of the entity

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def lexer(self, lookup_ents: Optional[bool] = True, tabstop: Optional[int] = None, show_inactive: Optional[bool] = True, expand_macros: Optional[bool] = False) -> Lexer:
        """
        Return a lexer object for the specified file entity.

        Parameters:
            lookup_ents (bool or None): optional, enable entity and reference lookup from lexemes (Lexeme.ent() and Lexeme.ref()). True by default. Set to False to speed up lexer construction.
            tabstop (int or None): optional, the width of tabs. 8 by default. If given, it must be greater than 0.
            show_inactive (bool or None): optional, include lexemes in inactive code. True by default.
            expand_macros (bool or None): optional, If true and if macro expansion text is stored, lexemes that are macros will be replaced with the lexeme stream of the expansion text. False by default.

        Returns:
            Lexer: a lexer for the file entity

        Raises:
            UnderstandError: if unable to construct the lexer
        """
        pass

    @staticmethod
    def library(self) -> str:
        """
        Return the library the entity belongs to.

        Returns:
            str: the library of the entity

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def longname(self) -> str:
        """
        Return the long name of the entity.

        Returns:
            str: the long name of the entity

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def metric(self, metriclist: Union[List[str], Tuple[str]]) -> Dict[str, Any]:
        """
        Return the metric value for each item in metriclist

        Parameters:
            metriclist (list(str) or tuple(str)): a list or tuple of metric names

        Returns:
            dict(str, metric value): a dictionary of metric values

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def metrics(self) -> List[str]:
        """
        Return a list of metric names defined for the entity.

        Returns:
            list[str]: a list of metric names defined for the entity.

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def name(self) -> str:
        """
        Return the shortname for an entity.

        Returns:
            str: the short name for the entity.

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def parameters(self, shownames: Optional[bool] = True) -> Optional[str]:
        """
        Return a string containing the parameters for the entity.

        Parameters:
            shownames (bool or None): optional, if True, return both names and types of the parameters. If False, return only the types of the parameters. True by default.

        Returns:
            str or None: a string with the entity’s parameters.

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def parent(self) -> Optional[Ent]:
        """
        Return the parent of the entity or None if none

        Returns:
            Ent: the parent if it exists or None

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def parsetime(self) -> int:
        """
        Return the last time the file entity was parse in the database.

        Returns:
            int: the last time the entity was parsed in Unix/Postix Time. If the entity is not a parse file, it will be 0.

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def ref(self, refkindstring: Optional[str] = None, entkindstring: Optional[str] = None) -> Optional[Ref]:
        """
        This is the same as ent.refs()[:1]

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def refs(self, refkindstring: Optional[str] = None, entkindstring: Optional[str] = None, unique: Optional[bool] = None) -> List[Ref]:
        """
        Return a list of references.

        Parameters:
            refkindstring (str or None): optional, a language-specific reference filter string
            entkindstring (str or None): optional, a language-specific entity filter string
            unique (bool or None): optional, if True return only the first matching reference to each unique entity. False by default

        Returns:
            list(Ref): a list of references

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def relname(self) -> Optional[str]:
        """
        Return the relative name of the file entity.

        Returns:
            str: the relative name of the file entity.

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def simplename(self) -> str:
        """
        Return the simplename for the entity.

        Deprecated since version 1048: Equivalent to Ent.name()

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def type(self) -> Optional[str]:
        """
        Return the type string of the entity.

        Returns:
            str: the type of the entity

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def uniquename(self) -> str:
        """
        Return the unique name of the entity.

        Returns:
            str: the unique name

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def value(self) -> Optional[str]:
        """
        Return the value associated with the entity.

        Returns:
            str: the value associated with the entity

        Raises:
            UnderstandError: if unable to annotate
        """
        pass

    @staticmethod
    def violations(self) -> List[Violation]:
        """
        Return a list of violations located inside the file entity.

        Returns:
            list[Violation]: list of violations.

        Raises:
            UnderstandError: if unable to annotate
        """
        pass
