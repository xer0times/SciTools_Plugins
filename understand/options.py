from typing import List, Dict, Optional, Union, Tuple, Any

class Options:
    """
    All plugins options object.

    Use this class to define options that users can change. Find the value of an option with lookup.
    Graph plugins only support defining options with the define method.
    IReports and Codechecks only support defining options with checkbox, checkbox_horiz, checkbox_vert, choice, file, integer, radio_horiz, radio_vert, or text.
    """

    @staticmethod
    def checkbox(self, name: str, text: str, default: Optional[bool] = False) -> None:
        """
        Create a checkbox option.

        Parameters:
            name (str): The internal name to use with lookup.
            text (str): The text to display next to the checkbox.
            default (Optional[bool]): The check state. False (unchecked) by default.

        Returns:
            None
        """
        pass

    @staticmethod
    def checkbox_horiz(self, name: str, text: str, choices: List[str], default: Optional[List[str]] = None) -> None:
        """
        Create a horizontal group of checkbox options.

        Parameters:
            name (str): The internal name to use with lookup.
            text (str): The text to display next to the checkboxes.
            choices (List[str]): The options to choose from.
            default (Optional[List[str]]): The list of options currently checked.

        Returns:
            None
        """
        pass

    @staticmethod
    def checkbox_vert(self, name: str, text: str, choices: List[str], default: Optional[List[str]] = None) -> None:
        """
        Create a vertical group of checkbox options.

        Parameters:
            name (str): The internal name to use with lookup.
            text (str): The text to display next to the checkboxes.
            choices (List[str]): The options to choose from.
            default (Optional[List[str]]): The list of options currently checked.

        Returns:
            None
        """
        pass

    @staticmethod
    def choice(self, name: str, text: str, choices: List[str], default: Optional[str] = None) -> None:
        """
        Create a choice option.

        Parameters:
            name (str): The internal name to use with lookup.
            text (str): The text to display next to the choices combination box.
            choices (List[str]): The options to choose from.
            default (Optional[str]): The default choice.

        Returns:
            None
        """
        pass

    @staticmethod
    def define(self, name: str, values: List[str], value: Optional[str] = None) -> None:
        """
        Define a context menu option.

        Parameters:
            name (str): The option name. This appears as a graph menu option.
            values (List[str]): The possible values for the option. These appear in a submenu beneath the option name.
            value (Optional[str]): The default value for the option.

        Returns:
            None
        """
        pass

    @staticmethod
    def file(self, name: str, text: str, default: Optional[str] = "") -> None:
        """
        Create a file option.

        Parameters:
            name (str): The internal name to use with lookup.
            text (str): The text to display next to the file entry field.
            default (Optional[str]): The default file. "" if not provided.

        Returns:
            None
        """
        pass

    @staticmethod
    def integer(self, name: str, text: str, default: Optional[int] = 0) -> None:
        """
        Create an integer option.

        Parameters:
            name (str): The internal name to use with lookup.
            text (str): The text to display next to the integer entry field.
            default (Optional[int]): The default value. 0 if not provided.

        Returns:
            None
        """
        pass

    @staticmethod
    def label(self, name: str, text: str) -> None:
        """
        Create a label.

        Parameters:
            name (str): The internal name to use with lookup.
            text (str): The text to display.

        Returns:
            None
        """
        pass

    @staticmethod
    def lookup(self, name: str) -> Any:
        """
        Lookup an option value by name.

        Parameters:
            name (str): The option name.

        Returns:
            Any: The value. The type of the value depends on the type of the option.
        """
        pass

    @staticmethod
    def radio_horiz(self, name: str, text: str, choices: List[str], default: Optional[str] = None) -> None:
        """
        Create a horizontal radio box option.

        Parameters:
            name (str): The internal name to use with lookup.
            text (str): The text to display next to the radio boxes.
            choices (List[str]): The options to choose from.
            default (Optional[str]): The default choice.

        Returns:
            None
        """
        pass

    @staticmethod
    def radio_vert(self, name: str, text: str, choices: List[str], default: Optional[str] = None) -> None:
        """
        Create a vertical radio box option.

        Parameters:
            name (str): The internal name to use with lookup.
            text (str): The text to display next to the radio boxes.
            choices (List[str]): The options to choose from.
            default (Optional[str]): The default choice.

        Returns:
            None
        """
        pass

    @staticmethod
    def text(self, name: str, text: str, default: Optional[str] = "") -> None:
        """
        Create a text option.

        Parameters:
            name (str): The internal name to use with lookup.
            text (str): The text to display next to the text entry field.
            default (Optional[str]): The default text. "" if not provided.

        Returns:
            None
        """
        pass
