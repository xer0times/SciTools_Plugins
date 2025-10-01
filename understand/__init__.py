# Importing classes
from .arch import Arch
from .atn import Atn
from .automatic_arch import AutomaticArch
from .cache import Cache
from .cfgraph import CFGraph
from .cfnode import CFNode
from .check_violation import CheckViolation
from .check import Check
from .db import Db
from .edge import Edge
from .ent import Ent
from .graph import Graph
from .ireport import IReport
from .kind import Kind
from .legend import Legend
from .lexeme import Lexeme
from .lexer import Lexer
from .metric_id import MetricId
from .metric import Metric
from .node import Node
from .options import Options
from .ref import Ref
from .understand_error import UnderstandError
from .violation import Violation

from typing import List, Dict, Optional, Union, Tuple, Any

def version() -> str:
    """
    Return the current version (Major and Minor) and the build number for this module separated by ‘.’

    Returns:
        str: The current version and build number.
    """
    pass

def setlicensecode(name: str) -> None:
    """
    Set an Understand license code.

    Parameters:
        name (str): The license code.

    Returns:
        None
    """
    pass

def open(dbname: str) -> Union['Db', 'UnderstandError']:
    """
    Open a database from the passed-in filename.

    Parameters:
        dbname (str): The filename of the database.

    Returns:
        Union[Db, Error]: An opened database if successful, otherwise an Error.

    Raises:
        UnderstandError: If unable to open the database. Possible causes for error are:
            - DBAlreadyOpen: Only one database may be open at once.
            - DBCorrupt: Bad database file.
            - DBOldVersion: Database needs to be rebuilt.
            - DBUnknownVersion: Database needs to be rebuilt.
            - DBUnableOpen: Database is unreadable or does not exist.
            - NoApiLicense: Understand license required.
    """
    pass

def license(name: str) -> None:
    """
    Set a regcode string or a specific path to an Understand license.

    Parameters:
        name (str): The license code or path to an Understand license.

    Returns:
        None
    """
    pass

def checksum(text: str, length: int = 32) -> str:
    """
    Return a checksum of the text.

    Parameters:
        text (str): The text to checksum.
        length (int, optional): The length of the checksum. This should be a value between 1 and 32, and defaults to 32.

    Returns:
        str: The checksum.
    """
    pass


# Defining what should be available when importing `understand`
__all__ = ["Arch", "Atn", "AutomaticArch", "Cache", "CFGraph", "CFNode", "CheckViolation", "Check", "Db", "Edge", "Ent", "Graph", "IReport", "Kind", "Legend", "Lexeme", "Lexer", "MetricId", "Metric", "Node", "Options", "Ref", "UnderstandError", "Violation"]