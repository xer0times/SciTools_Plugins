from typing import List, Dict, Optional, Union, Tuple, Any

class Legend:

    @staticmethod
    def define(self, name: str, shape: str, label: str, fore: Optional[str] = None, back: Optional[str] = None, row: Optional[int] = None, column: Optional[int] = None) -> None:
        """
        Define legend entries.

        Parameters:
            name (str): an internal entry name. Use this for the set argument if this entry is updated later.
            shape (str): the shape to draw in the legend. See below for available shapes.
            label (str): the text that will appear in the legend
            fore (str or None): optional, the foreground color
            back (str or None): optional the background color
            row (int or None): optional, the grid row within the legend where this entry should appear.
            column (int or None): optional, the grid column within the legend where this entry should appear.

        Returns:
            None

        If row and columns are provided, they should be provided for all entries. Available shapes are:

            rectangle
            roundedrect
            ellipse / circle
            arrow
            dasharrow / dashedarrow
            dotarrow / dottedarrow
            line
            dashline / dashedline
            dotline / dottedline
            none
        """
        pass


    @staticmethod
    def set(self, name: str, attr: str, value: str) -> None:
        """
        Set legend entry attributes.

        Parameters:
            name (str): the name provided to define
            attr (str): the attribute to change
            value (str): the new value

        Returns:
            None

        Possible attribute names are:

            shape
            desc / description
            fore / color
            back / fillcolor
            row
            column
        """
        pass
