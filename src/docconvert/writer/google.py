"""Docstring writer for Google docstrings."""

from .base import BaseWriter


class GoogleWriter(BaseWriter):
    """Google docstring writer."""

    _args_header = "Args"
    _keywords_header = "Keyword Args"
    _directive_title = {
        "example": "Example",
        "note": "Note",
        "seealso": "See Also",
        "warning": "Warning",
        "reference": "References",
        "todo": "Todo",
    }

    def __init__(self, doc, indent, config, **kwargs):
        """
        Args:
            doc (Docstring): The docstring to write out.
            indent (str): The starting indent of the docstring.
            config (DocconvertConfiguration):
                The configuration options for conversion.
            **kwargs: Keyword arguments to pass on to super constructor.
        """
        super(GoogleWriter, self).__init__(doc, indent, config, **kwargs)

    def write_section_header(self, header):
        """Writes a google section header to output lines.

        Args:
            header (str): Header to write out.
        """
        pass

    def write_directive(self, element):
        """Writes a google directive section to output lines.

        Args:
            element (tuple): The docstring element.
        """
        pass

    def write_args(self, element):
        """Writes an args section in google style to output lines.

        Args:
            element (tuple): The docstring element.
        """
        pass

    def write_var(self, var, use_optional=True):
        """Write a single variable definition in google style.

        Args:
            var (parser.docstring.Field): The docstring var to write.
            use_optional (bool): Whether to add "optional" in the type
                if the argument is optional.
        """
        pass

    def write_attributes(self, element):
        """Write an attributes section in google style to output lines.

        Args:
            element (tuple): The docstring element.
        """
        pass

    def write_raises(self, element):
        """Write a raises section in google style to output lines.

        Args:
            element (tuple): The docstring element.
        """
        pass

    def write_returns(self, element):
        """Write a return section in google style to output lines.

        Args:
            element (tuple): The docstring element.
        """
        pass
