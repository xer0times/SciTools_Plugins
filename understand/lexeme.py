from typing import List, Dict, Optional, Union, Tuple, Any
from .ent import Ent
from .lexeme import Lexeme
from .ref import Ref

class Lexeme:
    """
    A token recieved from a lexer.

    It has an associated range represented with line_begin, column_begin, line_end, and column_end. A lexeme also has the text for the range and a token describing the kind (comment, whitespace, etc). The inactive method can be used to test if the lexeme is in inactive code.

    If a corresponding entity and/or reference exists for the lexeme, it can be retrieved with ent and ref respectively. Lexemes can be navigated with next and previous
    """

    @staticmethod
    def column_begin(self) -> int:
        """
        Return the beginning column number of the lexeme.

        Returns:
            int: the beginning column
        """
        pass

    @staticmethod
    def column_end(self) -> int:
        """
        Return the ending column number of the lexeme.

        Returns:
            int: the ending column
        """
        pass

    @staticmethod
    def ent(self) -> Optional[Ent]:
        """
        Return the entity associated with the lexeme or None if none.

        Returns:
            Ent: the associated entity or None if none
        """
        pass

    @staticmethod
    def inactive(self) -> bool:
        """
        Return True if the lexeme is part of inactive code.

        Returns:
            bool: True if the lexeme is part of inactive code
        """
        pass

    @staticmethod
    def line_begin(self) -> int:
        """
        Return the beginning line number of the lexeme.

        Returns:
            int: the beginning line
        """
        pass

    @staticmethod
    def line_end(self) -> int:
        """
        Return the ending line number of the lexeme.

        Returns:
            int: the ending line
        """
        pass

    @staticmethod
    def next(self, ignore_whitespace: bool = False, ignore_comments: bool = False) -> Optional[Lexeme]:
        """
        Return the next lexeme, or None if no lexemes remain.

        Parameters:
            ignore_whitespace (bool or None): if True, skip whitespace lexemes. False by default.
            ignore_comments (bool or None): if True, skip comment lexemes. False by default.

        Returns:
            Lexeme: the next lexeme if it exists
        """
        pass

    @staticmethod
    def previous(self, ignore_whitespace: bool = False, ignore_comments: bool = False) -> Optional[Lexeme]:
        """
        Return the previous lexeme, or None if beginning of file.

        Parameters:
            ignore_whitespace (bool or None): if True, skip whitespace lexemes. False by default.
            ignore_comments (bool or None): if True, skip comment lexemes. False by default.

        Returns:
            Lexeme: the previous lexeme if it exists
        """
        pass

    @staticmethod
    def ref(self) -> Optional[Ref]:
        """
        Return the reference associated with the lexeme, or None if none.

        Returns:
            Ref: the associated reference or None if none
        """
        pass

    @staticmethod
    def text(self) -> str:
        """
        Return the text for the lexeme, which may be empty (“”).

        Returns:
            str: the associated text which may be empty
        """
        pass

    @staticmethod
    def token(self) -> str:
        """
        Return the token kind of the lexeme.

        Returns:
            str: a token value

        Values include:

            Comment
            Continuation
            EndOfStatement
            Identifier
            Keyword
            Label
            Literal
            Newline
            Operator
            Preprocessor
            Punctuation
            String
            Whitespace
            Indent
            Dedent
        """
        pass
