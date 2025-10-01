from typing import List, Dict, Optional, Union, Tuple, Any

class CheckViolation:
    """CodeCheck plugin violation object"""

    @staticmethod
    def add_fixit_hint(self, line: int, column: int, end_line: int, end_column: int, text: Optional[str] = None) -> None:
        """Add a fix-it hint associated with this violation."""
        pass
