from typing import List, Dict, Optional, Union, Tuple, Any
from .cache import Cache
from .ent import Ent
from .db import Db
from .options import Options

class IReport:
    """
    IReport plugin report object.
    
    This object is provided to an IReport plugin’s init and generate functions. 
    Use options to define and lookup custom options. 
    The remaining methods control the report output.
    """

    @staticmethod
    def bgcolor(self, color: str) -> None:
        """
        Set the report background color.

        Parameters:
            color (str): The new background color.
        """
        pass

    @staticmethod
    def bold(self, bold: bool = True) -> None:
        """
        Set the bold attribute.

        Parameters:
            bold (bool): Optional. Turn bold on or off. True (on) by default.
        """
        pass

    @staticmethod
    def cache(self, id: Optional[str] = None) -> Cache:
        """
        Return a cache that can be used to store, retrieve, and share data.
        
        Parameters:
            id (Optional[str]): Optional. The cache identifier. If not given, it will be a script-specific identifier.
        
        Returns:
            Cache: A cache object or None.
        """
        pass

    @staticmethod
    def compare(self, left_ent: Optional[Ent] = None, right_ent: Optional[Ent] = None) -> None:
        """
        Begin or end an entity comparison link.

        Parameters:
            left_ent (Optional[Ent]): Optional. The entity that will appear in the left panel of a diff view.
            right_ent (Optional[Ent]): Optional. The entity that will appear in the right panel of a diff view.
        """
        pass

    @staticmethod
    def db(self) -> Db:
        """
        Return the database associated with this report.

        Returns:
            Db: The database.
        """
        pass

    @staticmethod
    def entity(self, entity: Optional[Ent] = None) -> None:
        """
        Begin or end an entity link.

        Parameters:
            entity (Optional[Ent]): Optional. The entity to link to or None to end the link.
        """
        pass

    @staticmethod
    def fontbgcolor(self, color: Optional[str] = None) -> None:
        """
        Set font background color attribute.

        Parameters:
            color (Optional[str]): Optional. The background color.
        """
        pass

    @staticmethod
    def fontcolor(self, color: Optional[str] = None) -> None:
        """
        Set font foreground color attribute.

        Parameters:
            color (Optional[str]): Optional. The foreground color.
        """
        pass

    @staticmethod
    def hover(self, text: Optional[str] = None) -> None:
        """
        Begin or end hover text range.

        Parameters:
            text (Optional[str]): Optional. The hover text or None to end the range.
        """
        pass

    @staticmethod
    def italic(self, italic: bool = True) -> None:
        """
        Set the italic attribute.

        Parameters:
            italic (bool): Optional. Turn italic on or off. True (on) by default.
        """
        pass

    @staticmethod
    def nobold(self) -> None:
        """
        Disable the bold attribute.
        """
        pass

    @staticmethod
    def noitalic(self) -> None:
        """
        Disable the italic attribute.
        """
        pass

    @staticmethod
    def options(self) -> Options:
        """
        Return the Options object associated with this report.

        Returns:
            Options: The options object.
        """
        pass

    @staticmethod
    def print(self, text: str) -> None:
        """
        Print text to the report with the currently set attributes.

        Parameters:
            text (str): The text to print.
        """
        pass

    @staticmethod
    def progress(self, value: int, msg: Optional[str] = None) -> None:
        """
        Report progress value in percent and optional message.

        Parameters:
            value (int): The current progress.
            msg (Optional[str]): Optional. Text describing the current state/progress.
        """
        pass

    @staticmethod
    def syncfile(self, file: Optional[str] = None, line: Optional[int] = None, column: Optional[int] = None) -> None:
        """
        Begin or end a file link.

        Parameters:
            file (Optional[str]): Optional. The file path.
            line (Optional[int]): Optional. The line number.
            column (Optional[int]): Optional. The column number.
        """
        pass

    @staticmethod
    def tree(self, level: Optional[int] = None, state: Optional[bool] = None) -> None:
        """
        Begin or end a tree branch.

        Parameters:
            level (Optional[int]): Optional. The level of the tree or 0 to end the tree. Defaults to 0.
            state (Optional[bool]): Optional. The open (True) or closed (False) state of this branch. Defaults to False (closed).
        """
        pass
