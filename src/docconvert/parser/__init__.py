"""The parser submodule."""

import enum

from .base import BaseParser
from .docstring import Docstring
from .epytext import EpytextParser
from .module import ModuleParser
from .rest import RestParser


class InputStyle(enum.Enum):
    GUESS = "guess"
    REST = "rest"
    EPYTEXT = "epytext"

    def __str__(self):
        return self.value


_PARSERS = {InputStyle.REST: RestParser, InputStyle.EPYTEXT: EpytextParser}


def get_parser(lines, input_style=None):
    """Get the correct parsing based on input docstring style.

    If no input_style is specified, loop through lines and return
    first parser that matches a line as a token.

    Args:
        lines (list(str)): The lines to parse.
        input_style (InputStyle or None): The input style if directly
            specified.

    Returns:
        parser.base.BaseParser: A docstring parser object to use.

    Raises:
        ValueError: If input style is not supported.
    """
    pass
