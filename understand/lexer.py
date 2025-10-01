from typing import List, Dict, Optional, Union, Tuple, Any
from .lexeme import Lexeme

class Lexer:
    """
    A lexical stream generated for a file entity.

    The original file must exist and be unchanged from the last database reparse. The first lexeme (token) in the stream can be accessed using first. A lexer can be iterated over, where each item returned is a lexeme.
    """

    @staticmethod
    def first(self) -> Lexeme:
        """
        Return the first lexeme for the lexer.

        Returns:
            Lexeme: the first Lexeme
        """
        pass

    @staticmethod
    def lexeme(self, line: int, column: int) -> Lexeme:
        """
        Return the lexeme at the specified line and column.

        Parameters:
            line (integer): the line number
            column (integer): the column number

        Returns:
            Lexeme: the lexeme at the location
        """
        pass

    @staticmethod
    def lexemes(self, start_line: Optional[int] = None, end_line: Optional[int] = None) -> List[Lexeme]:
        """
        Return a list of lexemes.

        If the optional parameters start_line or end_line are are specified, only the lexemes within these lines are returned.

        Parameters:
            start_line (integer or None): Optional start line
            end_line (integer or None): Optional start line

        Returns:
            list[Lexeme]: a list of lexemes
        """
        pass

    @staticmethod
    def lines(self) -> int:
        """
        Return the number of lines in the lexer.

        Returns:
            int: the number of lines
        """
        pass
