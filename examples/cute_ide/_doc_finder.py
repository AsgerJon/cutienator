"""DocFinder finds what Quick Documentation of Cute IDE shows of a
name: how it is defined, and its docstring."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import builtins
import html
import inspect
from typing import TYPE_CHECKING

from ._code_analysis import CodeAnalysis

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple

  Found = Tuple[str, str, Optional[int]]


class DocFinder:
  """
  What to show of a name: the line that defines it, as 'def name(a, b)
  -> int' or 'class Name(Base)', its docstring, and the line it is
  defined at, or None. The definitions are read from the text of a file
  with 'ast', so nothing of the file is run; a name Python itself
  defines, as 'len', is asked of Python, with 'inspect'.

  'describeHtml' gives what Qt shows in a tip.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def formatNode(node: ast.AST) -> str:
    """Gives the short text of an expression of a definition, as a base
    or the type a function gives."""
    unparse = getattr(ast, 'unparse', None)
    if unparse is not None:
      text = unparse(node)
      return text if len(text) <= 60 else text[:57] + '...'
    return CodeAnalysis.formatExpression(node)

  @classmethod
  def describeNode(cls, node: ast.AST, source: str = '') -> Tuple[str, str]:
    """Gives the line that defines a node of a definition, and its
    docstring: a function, a class, or a name assigned, whose line is
    taken from the source."""
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
      head = 'async def' if isinstance(node, ast.AsyncFunctionDef) else (
          'def')
      line = '%s %s%s' % (head, node.name,
                          CodeAnalysis.formatArguments(node.args))
      if node.returns is not None:
        line += ' -> %s' % cls.formatNode(node.returns)
      return line, ast.get_docstring(node) or ''
    if isinstance(node, ast.ClassDef):
      bases = ', '.join(cls.formatNode(base) for base in node.bases)
      line = 'class %s(%s)' % (node.name, bases) if bases else (
          'class %s' % node.name)
      return line, ast.get_docstring(node) or ''
    lines = source.split('\n')
    number = getattr(node, 'lineno', 0)
    text = lines[number - 1].strip() if 0 < number <= len(lines) else ''
    return text, ''

  @classmethod
  def findInText(cls, source: str, name: str,
                 line: Optional[int] = None) -> Optional[Found]:
    """Gives what defines a name in the text of a file, at a line from
    1 when given, the first definition else; or None."""
    try:
      tree = ast.parse(source)
    except (SyntaxError, ValueError):
      return None
    for node in ast.walk(tree):
      if line is not None and getattr(node, 'lineno', None) != line:
        continue
      if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                           ast.ClassDef)) and node.name == name:
        return cls.describeNode(node) + (node.lineno,)
      if isinstance(node, (ast.Assign, ast.AnnAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else [
            node.target]
        for target in targets:
          if isinstance(target, ast.Name) and target.id == name:
            return cls.describeNode(node, source) + (node.lineno,)
    return None

  @classmethod
  def findInFile(cls, path: str, name: Optional[str]) -> Optional[Found]:
    """Gives what defines a name in a file, or, without a name, the
    docstring of the file as a module; or None."""
    try:
      with open(path, 'rb') as file:
        source = file.read().decode('utf-8', 'replace')
    except OSError:
      return None
    if name is not None:
      return cls.findInText(source, name)
    try:
      tree = ast.parse(source)
    except (SyntaxError, ValueError):
      return None
    return 'module', ast.get_docstring(tree) or '', 1

  @staticmethod
  def findBuiltin(name: str) -> Optional[Found]:
    """Gives what Python says of a name it defines itself, or None."""
    found: Any = getattr(builtins, name, None)
    if found is None:
      return None
    try:
      line = '%s%s' % (name, inspect.signature(found))
    except (TypeError, ValueError):
      line = name
    return line, inspect.getdoc(found) or '', None

  @staticmethod
  def describeHtml(found: Found, place: str = '') -> str:
    """Gives the rich text of a tip of what was found, where it is
    defined under it when given."""
    line, doc, _ = found
    parts = ['<b><tt>%s</tt></b>' % html.escape(line)]
    if place:
      parts.append('<span style="color:#8a8a92">%s</span>' % html.escape(
          place))
    if doc:
      kept = doc if len(doc) <= 2400 else doc[:2400] + '\n...'
      parts.append('<pre>%s</pre>' % html.escape(kept))
    else:
      parts.append('<i>No docstring.</i>')
    return '<br>'.join(parts)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
