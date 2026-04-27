"""Utility functions for modifying and querying lines of strings."""


def get_indent(line):
    """Helper function for getting length of indent for line.

    Args:
        line (str): The line to check.

    Returns:
        int: The length of the indent
    """
    pass


def is_indented(line, indent=1, exact=False):
    """Checks if the line is indented.

    By default, a line with indent equal to or greater passes.

    Args:
        line (str): The line to check.
        indent (int): The length of indent to check.
        exact (bool): Whether the indent must be exact.

    Returns:
        bool: True if the line has the indent.
    """
    pass


def dedent(line, indent):
    """Dedents a line by specified amount.

    Args:
        line (str): The line to check.
        indent (int): The length of indent to remove.

    Returns:
        str: The dedented line.
    """
    pass


def dedent_by_minimum(lines):
    """Dedents a group of lines by the minimum indent.

    Args:
        lines (list(str)): The source lines of a section.

    Returns:
        list(str): The dedented lines.
    """
    pass
