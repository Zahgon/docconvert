"""Base python module parser class."""

import ast
import sys
import tokenize
from collections import namedtuple


Token = namedtuple("Token", ["kind", "value", "start", "end", "source"])
"""Token class for wrapping python token data.

Note:
    Python 3 tokenize already returns namedtuples, but because python 2
    only return tuples, we wrap them all into this custom class.

Attributes:
    kind (int): The python token kind (see :py:mod:`tokenize` for
        token definitions). (e.g. tokenize.TILDE)
    value (str): The token value. (e.g. "~")
    start (tuple(int, int)): A 2-tuple ``(srow, scol)`` of ints
        specifying the row and column where the token begins in the
        source.
    end (tuple(int, int)): A 2-tuple ``(erow, ecol)`` of ints
        specifying the row and column where the token ends in the
        source.
    source (int): The entire line on which the token was found.
"""


RawDocstring = namedtuple(
    "RawDocstring", ["start", "end", "lines", "args", "keywords", "vararg", "kwarg"]
)
"""RawDocstring class for storing raw docstring information.

Attributes:
    start (int): The starting line number of the docstring in the
        module file.
    end (int): The ending line number of the docstring in the
        module file
    lines (list(str)): The text contents of the docstring.
    args (list(str)): A list of arguments for a function docstring.
    keywords (list(str)): A list of keyword arguments for a function
        docstring.
    vararg (str or None): The name of the variable argument to a
        function docstring.
    kwarg (str or None): The name of the variable keyword argument to a
        function docstring.
"""


def default_docstring(start, end, lines):
    """Convenience function for creating default docstring without args.

    Args:
        start (int): The starting line number of the docstring in the
            module file.
        end (int): The ending line number of the docstring in the
            module file
        lines (list(str)): The text contents of the docstring.

    Returns:
        RawDocstring: A docstring that is initialized as follows::

            RawDocstring(
                start=start,
                end=end,
                lines=lines,
                args=[],
                keywords=[],
                vararg=None,
                kwarg=None,
            )
    """
    pass


class TokenStream(object):
    """Wrapper iterator around tokenize generator to manage token stream."""

    def __init__(self, generator):
        """
        Args:
            generator (generator): A token generator that generates
                5-tuples that include (token kind, value,
                start line number, end line number, original source).
        """
        self._generator = generator
        current = next(self._generator, None)
        self.current = Token(*current) if current else None

    def __next__(self):
        """Gets the next tokens and increments the current token.

        Returns:
            Token: The current token.

        Raises:
            StopIteration: If the iterator is exhausted.
        """
        return self.next()

    def __iter__(self):
        """Returns iterator object for iterating over the tokens.

        Returns:
            LineIter: The iterator over the lines.
        """
        return self

    def next(self):
        """Gets the next tokens and increments the current token.

        Our tokenize generator can return an IndentationError because
        we can start parsing at any line in the file. The lines are valid
        python syntax, but without the indentation context from previous
        lines, tokenize will assume the indentation is incorrect. In
        these cases, we catch the exception and return None to stop
        iteration.

        Returns:
            Token: The current token.

        Raises:
            StopIteration: If the iterator is exhausted.
        """
        pass

    def skip(self, kinds=(), values=()):
        """Skip through tokens of the specified kinds or values.

        Args:
            kinds (Iterable(int)): List of token kinds to skip.
            values (Iterable(int)): List of token values to skip.
        """
        pass

    def skip_until(self, kinds=(), values=()):
        """Skip through tokens until a matching token is found.

        Tokens will be skipped until one is found that matches one of
        the specified kinds or values.

        Args:
            kinds (Iterable(int)): List of token kinds to skip until.
            values (Iterable(int)): List of token values to skip until.
        """
        pass

    def consume(self, kind):
        """Consume current token and check kind.

        Args:
            kind (int): Expected token kind of the current token.
        """
        pass


class ModuleParser(object):
    """Class for parsing through lines of file to find all docstrings.

    Attributes:
        docstrings (list(RawDocstring)): The list of docstrings found in
            this python module after running :py:meth:`parse()`.
    """

    def __init__(self, lines):
        """
        Args:
            lines (list(str)): The source lines of the file.
        """
        self.lines = lines
        self.current_line_num = 0
        self.docstrings = []
        self._siblings = []

    def _get_next_line(self):
        """Callable for getting lines.

        Returns the current line and increments current line. Returns
        an empty string to denote the end of the lines.

        Note:
            For use with ``_get_tokens()`` because tokenize
            expects a callable function that returns lines.

        Returns:
            str: The current line.
        """
        pass

    def _get_tokens(self, start):
        """Gets token stream for tokens starting at a specific line.

        Args:
            start (int): The line to start at.

        Returns:
            TokenStream: A stream of Token namedtuples.
        """
        pass

    def _find_docstring(self, tokens, start):
        """Find exact line start and line end of the docstring.

        Args:
            tokens (TokenStream): A token stream object.
            start (int): The starting line of the definition.

        Returns:
            tuple(int, int) or None: Tuple containing start and end line
            of docstring if it exists, else None.
        """
        pass

    def _parse_definition(self, start):
        """Parse through start of class or func def and find docstring.

        Args:
            start (int): The starting line of the definition.

        Returns:
            tuple(int, int) or None: Tuple containing start and end line
            of docstring if it exists, else None.
        """
        pass

    def _visit_module(self, node):
        """Add module docstring if it exists.

        Args:
            node (ast.Module): The ast node defining a Python module.
        """
        pass

    def _visit_functiondef(self, node):
        """Add function docstring if it exists.

        Args:
            node (ast.FunctionDef): The ast node defining the start of
                a function definition.
        """
        pass

    def _visit_asyncfunctiondef(self, node):
        """Add function docstring if it exists.

        Args:
            node (ast.AsyncFunctionDef): The ast node defining the start of
                a function definition.
        """
        pass

    def _visit_classdef(self, node):
        """Add class docstring if it exists.

        Args:
            node (ast.ClassDef): The ast node defining the start of
                a class definition.
        """
        pass

    def _visit_assign(self, node):
        """Add an attribute docstring, if the node is an attribute assignment.

        Args:
            node (ast.Assign): The ast node defining an assignment.
        """
        pass

    def _visit_children(self, node):
        """Iterate children of this node and process them.

        Args:
            node (ast.Node): An AST node to iterate under.
        """
        pass

    def _generic_visit(self, node):
        """Visit a node.

        Either the visit method specific to the type of node is called,
        or the children of the node are visited.

        Args:
            node (ast.Node): An AST node, of any type, to visit.
        """
        pass

    def parse(self):
        """Parse python file for docstrings.

        Walk abstract syntax tree of file and parse module, function,
        and class docstrings. Each docstring found will be appended to
        the docstrings attribute.
        """
        pass


def _get_arguments(arguments):
    """Get arguments and keywords from arguments.

    Args:
        arguments (ast.arguments): An ast arguments object.

    Returns:
        tuple(list(str), list(str)): A 2-tuple containing list of arg
        names and list of keyword names.
    """
    pass


def _get_var_arg(arg):
    """Helper function to get var arg name depending on py version."""
    pass


def _get_arg_name(arg):
    """Helper function to get arg name for any py version."""
    pass


def _is_string_node(node):
    """Check if ast node is a string constant for any py version."""
    pass


def _get_string_start_end(node):
    """Get the start and end line for a string ast node."""
    pass


class _Peekable(object):
    """Make a peekable version of a generator.

    Can peek at next item without incrementing main iterator.
    """

    def __init__(self, generator):
        self.generator = generator
        self.peeked = False
        self.peek_value = None

    def __iter__(self):
        return self

    def next(self):
        pass

    def __next__(self):
        if self.peeked:
            self.peeked = False
            return self.peek_value
        else:
            return next(self.generator)

    def peek(self, default=None):
        """Peak at next item in generator."""
        pass
