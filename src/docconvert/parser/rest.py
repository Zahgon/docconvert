"""RestructuredText docstring parser."""

import re

from .. import dict_utils
from .. import line_utils
from .base import BaseParser
from .base import NotParsableError


class RestParser(BaseParser):
    """Parser class for parsing restructured text docstrings."""

    # example match: ":blah blah blah:" or ":blah blah:" or ":blah:"
    _field_re = re.compile(r"^:\s*([^\s:]+)\s*([^\s:]*)\s*([^\s:]*)\s*:")
    _arg_fields = (
        "param",
        "parameter",
        "arg",
        "argument",
        "key",
        "keyword",
        "kwarg",
        "kwparam",
    )
    _type_fields = ("type", "vartype")
    _raises_fields = ("raise", "raises", "except", "exception")
    _return_fields = ("return", "returns", "rtype", "returntype")
    _var_fields = ("var", "variable", "ivar", "ivariable", "cvar", "cvariable")
    _group_fields = (
        "parameters",
        "keywords",
        "attributes",
        "exceptions",
        "raises",
        "variables",
        "ivariables",
        "cvariables",
        "example",
        "examples",
    )
    _triple_fields = _arg_fields + _var_fields
    _double_fields = _arg_fields + _type_fields + _raises_fields + _var_fields
    _single_fields = _group_fields + _return_fields

    @classmethod
    def _match_rest(cls, line):
        """Runs a match regex on the line to find reST tokens.

        Args:
            line (str): Source docstring line.

        Returns:
            bool, re.MatchObject or None: Whether the line matches a
            reST token and the match object if it exists.
        """
        pass

    @classmethod
    def match(cls, line):
        """Checks if the specified line matches a reST token.

        Args:
            line (str): Source docstring line.

        Returns:
            bool: Whether the line matches a reST token.
        """
        pass

    def __init__(self, lines, **kwargs):
        """
        Args:
            lines (list(str)): List of source lines.
            **kwargs: Variable list of keyword to pass to super class
                initializer.
        """
        super(RestParser, self).__init__(lines, **kwargs)
        self._parse_map = dict_utils.setup_map(
            [
                (self._group_fields, self.parse_group),
                (self._type_fields, self.parse_type),
                (self._return_fields, self.parse_return),
                (self._var_fields, self.parse_var),
                (self._raises_fields, self.parse_raise),
                (self._arg_fields, self.parse_arg),
            ]
        )

    def parse_token(self):
        """Checks if current line matches any of the reST tokens.

        If the line matches a reST token, the function will parse it.

        Raises:
            NotParsableError: If the line cannot be parsed.
        """
        pass

    def parse_arg(self, match):
        """Parses a reST argument field.

        Args:
            match (re.MatchObject): The match object for the
                field expression.
        """
        pass

    def parse_type(self, match):
        """Parses a reST type field.

        If field is explicitly marked 'vartype', type will be added for
        var of matching name. If field is 'type', it will check if an
        arg or var matches and add the type. If no match exists, it is
        assumed to be an arg.

        Args:
            match (re.MatchObject): The match object for the
                field expression.
        """
        pass

    def parse_return(self, match):
        """Parses return and return type fields.

        Args:
            match (re.MatchObject): The match object for the
                field expression.
        """
        pass

    def parse_var(self, match):
        """Parses reST variable fields.

        Args:
            match (re.MatchObject): The match object for the
                field expression.
        """
        pass

    def parse_raise(self, match):
        """Parses reST raises fields.

        Args:
            match (re.MatchObject): The match object for the
                field expression.
        """
        pass

    def parse_group(self, match):
        """Parses reST group consolidated field.

        ReST consolidated fields are supported by epydoc as outlined in
        `Epydoc Fields`_.

        Args:
            match (re.MatchObject): The match object for the
                field expression.

        .. _`Epydoc Fields`: http://epydoc.sourceforge.net/fields.html#rst
        """
        pass
