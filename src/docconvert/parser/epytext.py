"""EpyText docstring parser."""

import re

from .base import NotParsableError
from .rest import RestParser


class EpytextParser(RestParser):
    """Parser class for parsing epytext docstrings."""

    # example match: "@blah blah:" or "@blah:""
    _field_re = re.compile(r"^@([^\s:]+)\s*([^\s:]*)\s*:")

    _group_fields = ()

    _single_fields = RestParser._return_fields

    @classmethod
    def match(cls, line):
        """Checks if the specified line matches an epytext token.

        Args:
            line (str): Source docstring line.

        Returns:
            bool: Whether the line matches a rest token.
        """
        pass

    def parse_token(self):
        """Checks if current line matches any epytext token.

        If the line matches an epytext token, the function will parse it.

        Raises:
            NotParsableError: If the line cannot be parsed.
        """
        pass

    def parse_arg(self, match):
        """Parses an epytext argument field.

        Args:
            match (re.MatchObject): The match object for the
                field expression.
        """
        pass

    def parse_var(self, match):
        """Parses epytext variable fields.

        Args:
            match (re.MatchObject): The match object for the
                field expression.
        """
        pass
