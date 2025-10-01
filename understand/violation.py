from typing import List, Dict, Optional, Union, Tuple, Any

class Violation:
    """
    A violation class representing errors and warnings.

    Violations have a location that can be accessed with file, line, and column.
    Use text to get a description of the error or warning.
    The id method will return the check id the violation came from.
    Analysis errors and warnings have the check ids “UND_ERROR” and “UND_WARNING” respectively.
    """

    @staticmethod
    def check_id(self) -> str:
        """
        Return the id of the check this violation came from.

        Returns:
            str: The violation’s check id.
        """
        pass

    @staticmethod
    def column(self) -> int:
        """
        Return the column number.

        Returns:
            int: The column number.
        """
        pass

    @staticmethod
    def file(self) -> str:
        """
        Return the file the issue is located in.

        Returns:
            str: The violation’s file.
        """
        pass

    @staticmethod
    def line(self) -> int:
        """
        Return the line number.

        Returns:
            int: The line number.
        """
        pass

    @staticmethod
    def text(self) -> str:
        """
        Return the text describing the violation.

        Returns:
            str: The violation’s text.
        """
        pass