"""Docstring writer for reST docstrings."""

from .base import BaseWriter


class RestWriter(BaseWriter):
    """ReST docstring writer."""

    _directive_token = ".. {0}::"
    _var_token = ":{0} {1}:"
    _field_token = ":{0}:"

    _attr_type = "vartype"

    def __init__(self, doc, indent, config, **kwargs):
        """
        Args:
            doc (Docstring): The docstring to write out.
            indent (str): The starting indent of the docstring.
            config (DocconvertConfiguration):
                The configuration options for conversion.
            **kwargs: Keyword arguments to pass on to super constructor.
        """
        super(RestWriter, self).__init__(doc, indent, config, **kwargs)

    def write_directive(self, element):
        """Write a directive section in reST style.

        Args:
            element (tuple): The docstring element.
        """
        pass

    def write_var(self, var, field, type_field="type", use_optional=True):
        """Write a single variable definition in reST style.

        Args:
            var (parser.docstring.Field): The docstring var to write.
            field (str): The field name of the var to write.
            type_field (str): The field type of the var to write.
            use_optional (bool): Whether to add "optional" in the type
                if the argument is optional.
        """
        pass

    def write_args(self, element):
        """Write an args section in reST style.

        Args:
            element (tuple): The docstring element.
        """
        pass

    def write_attributes(self, element):
        """Write an attribute section in reST style.

        Args:
            element (tuple): The docstring element.
        """
        pass

    def write_raises(self, element):
        """Write a raises section in reST style.

        Args:
            element (tuple): The docstring element.
        """
        pass

    def write_returns(self, element):
        """Write a returns section in reST style.

        Args:
            element (tuple): The docstring element.
        """
        pass
