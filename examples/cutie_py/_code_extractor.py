"""CodeExtractor takes code out into a variable of its own or a function
of its own, Extract Variable and Extract Method as PyCharm names them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import textwrap
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Set, Tuple

  Function = ast.AST


class CodeExtractor:
  """
  Two refactorings, as plain functions of a text that give the new
  text, or raise 'ValueError' saying why they cannot:

  'extractVariable' takes an expression selected out into a name bound
  on the line before the statement it is in, the selection then the
  name.

  'extractMethod' takes whole lines of the body of a function out into
  a function of their own, called where they were: given the names they
  read that the function bound before them, its parameters among them;
  giving back the names they bind that the function reads after them.
  Lines of a method that use 'self' become a method of the class, after
  the method, called on 'self'; others a function of the file, after
  the function they were in. Lines that 'return', 'yield', or 'break'
  or 'continue' a loop around them are refused, since a call cannot do
  that for them; so are lines that do not end where they begin, half a
  statement or a block.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _getEnd(node: ast.AST) -> int:
    """Gives the last line of a node, also where Python 3.7 does not
    tell it."""
    end = getattr(node, 'end_lineno', None)
    if end is not None:
      return end
    return max(getattr(child, 'lineno', 0) for child in ast.walk(node))

  @staticmethod
  def _checkName(name: str) -> None:
    """Raises where a name is no name of Python."""
    if not name.isidentifier():
      raise ValueError("'%s' is no name of Python." % name)

  @classmethod
  def _findStatement(cls, tree: ast.AST, line: int) -> Optional[ast.stmt]:
    """Gives the innermost statement a line lies in."""
    found = None
    for node in ast.walk(tree):
      if isinstance(node, ast.stmt) and node.lineno <= line <= cls._getEnd(
          node):
        if found is None or node.lineno >= found.lineno:
          found = node
    return found

  @classmethod
  def extractVariable(cls, text: str, start: int, end: int, name: str
                      ) -> Tuple[str, int]:
    """
    Gives the text with the expression from one place to another, in
    characters, bound to a name on the line before its statement, and
    the place after the name where the expression was.

    Raises
    ------

    ValueError
      The name is no name, the selection no whole expression, or the
      text not Python.
    """
    cls._checkName(name)
    start, end = min(start, end), max(start, end)
    chosen = text[start:end]
    if not chosen.strip():
      raise ValueError('Select the expression to take out.')
    try:
      ast.parse('(%s)' % chosen.strip(), mode='eval')
    except SyntaxError:
      raise ValueError("'%s' is no whole expression." % chosen.strip())
    try:
      tree = ast.parse(text)
    except SyntaxError as refusal:
      raise ValueError('The file is not whole Python: %s' % refusal)
    line = text.count('\n', 0, start) + 1
    statement = cls._findStatement(tree, line)
    if statement is None:
      raise ValueError('The expression is in no statement.')
    lines = text.split('\n')
    first = statement.lineno - 1
    if isinstance(statement, (ast.FunctionDef, ast.AsyncFunctionDef,
                              ast.ClassDef)) and statement.decorator_list:
      first = statement.decorator_list[0].lineno - 1
    indent = lines[first][:len(lines[first]) - len(lines[first].lstrip())]
    binding = '%s%s = %s\n' % (indent, name, ' '.join(
        chosen.strip().split()))
    head = sum(len(one) + 1 for one in lines[:first])
    changed = text[:start] + name + text[end:]
    changed = changed[:head] + binding + changed[head:]
    return changed, start + len(binding) + len(name)

  @classmethod
  def _findFunction(cls, tree: ast.AST, first: int, last: int
                    ) -> Tuple[Function, Optional[ast.ClassDef]]:
    """Gives the innermost function whose body holds lines, and the
    class it is a method of, or None."""
    found, owner = None, None
    for node in ast.walk(tree):
      if isinstance(node, ast.ClassDef):
        for item in node.body:
          if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
              item.lineno < first and last <= cls._getEnd(item)) and (
              found is None or item.lineno > found.lineno):
            found, owner = item, node
      elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
          node.lineno < first and last <= cls._getEnd(node)) and (
          found is None or node.lineno > found.lineno):
        found, owner = node, None
    if found is None:
      raise ValueError('The lines are in no function.')
    return found, owner

  @staticmethod
  def _findBody(function: Function, first: int, last: int
                ) -> List[ast.stmt]:
    """Gives the statements of one body inside a function that the lines
    are, whole; raises where they are no such."""
    for node in ast.walk(function):
      for field in ('body', 'orelse', 'finalbody'):
        body = getattr(node, field, None)
        if not isinstance(body, list) or not body or not isinstance(
            body[0], ast.stmt):
          continue
        chosen = [one for one in body if one.lineno >= first and (
            CodeExtractor._getEnd(one) <= last)]
        touched = [one for one in body if not (
            CodeExtractor._getEnd(one) < first or one.lineno > last)]
        if chosen and chosen == touched and chosen[0].lineno == first and (
            CodeExtractor._getEnd(chosen[-1]) == last):
          return chosen
    raise ValueError('The lines are no whole statements of one body.')

  @staticmethod
  def _findNames(nodes: List[ast.AST], kind: type) -> Set[str]:
    """Gives the names nodes read, 'ast.Load', or bind, 'ast.Store'."""
    found = set()
    for node in nodes:
      for inner in ast.walk(node):
        if isinstance(inner, ast.Name) and isinstance(inner.ctx, kind):
          found.add(inner.id)
        elif kind is ast.Store and isinstance(inner, (
            ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
          found.add(inner.name)
        elif kind is ast.Store and isinstance(inner, (ast.Import,
                                                      ast.ImportFrom)):
          found.update((a.asname or a.name).split('.')[0]
                       for a in inner.names)
    return found

  @staticmethod
  def _checkFlow(statements: List[ast.stmt]) -> None:
    """Raises where the statements return, yield, or leave a loop
    around them."""

    def visit(node: ast.AST, loops: int) -> None:
      """Looks for what a call cannot do, at a depth of loops."""
      if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                           ast.Lambda, ast.ClassDef)):
        return
      if isinstance(node, ast.Return):
        raise ValueError("The lines 'return'; a call cannot return for "
                         'them.')
      if isinstance(node, (ast.Yield, ast.YieldFrom, ast.Await)):
        raise ValueError("The lines 'yield' or 'await'; a call cannot do "
                         'that for them.')
      if isinstance(node, (ast.Break, ast.Continue)) and not loops:
        raise ValueError('The lines leave a loop around them.')
      inner = loops + isinstance(node, (ast.For, ast.AsyncFor, ast.While))
      for child in ast.iter_child_nodes(node):
        visit(child, inner)

    for statement in statements:
      visit(statement, 0)

  @classmethod
  def extractMethod(cls, text: str, first: int, last: int, name: str,
                    indentUnit: str = '  ') -> Tuple[str, str]:
    """
    Gives the text with the lines from one to another, from 1, taken
    out into a function of a name, see the class, and the line that now
    calls it.

    Raises
    ------

    ValueError
      The name is no name, the lines cannot be taken out, see the
      class, or the text is not Python.
    """
    cls._checkName(name)
    try:
      tree = ast.parse(text)
    except SyntaxError as refusal:
      raise ValueError('The file is not whole Python: %s' % refusal)
    function, owner = cls._findFunction(tree, first, last)
    statements = cls._findBody(function, first, last)
    cls._checkFlow(statements)
    lines = text.split('\n')
    after = []
    for node in ast.walk(function):
      if isinstance(node, ast.stmt) and node.lineno > last and (
          node is not function):
        after.append(node)
    arguments = function.args
    parameters = [a.arg for a in getattr(arguments, 'posonlyargs', []) + (
        arguments.args) + arguments.kwonlyargs]
    if arguments.vararg is not None:
      parameters.append(arguments.vararg.arg)
    if arguments.kwarg is not None:
      parameters.append(arguments.kwarg.arg)
    bound = set(parameters)
    for node in ast.walk(function):
      if isinstance(node, ast.stmt) and node.lineno < first and (
          node is not function):
        bound |= cls._findNames([node], ast.Store)
    read = cls._findNames(statements, ast.Load)
    stored = cls._findNames(statements, ast.Store)
    asMethod = owner is not None and parameters[:1] == ['self'] and (
        'self' in read)
    inputs = [one for one in parameters if one in read and not (
        asMethod and one == 'self')]
    inputs += sorted(one for one in read & bound if one not in parameters)
    outputs = sorted(stored & cls._findNames(after, ast.Load))
    indent = lines[first - 1][:len(lines[first - 1]) - len(
        lines[first - 1].lstrip())]
    outer = lines[function.lineno - 1][:len(lines[function.lineno - 1]) - (
        len(lines[function.lineno - 1].lstrip()))]
    if owner is None:
      outer = ''
    body = textwrap.dedent('\n'.join(lines[first - 1:last]))
    inner = outer + indentUnit
    written = [inner + one if one.strip() else '' for one in body.split(
        '\n')]
    if outputs:
      written.append('%sreturn %s' % (inner, ', '.join(outputs)))
    head = 'def %s(%s)' % (name, ', '.join(
        (['self'] if asMethod else []) + inputs))
    returns = '' if outputs else ' -> None'
    definition = ['', '%s%s%s:' % (outer, head, returns)] + written
    if owner is None:
      definition = [''] + definition
    call = '%s(%s)' % ('self.%s' % name if asMethod else name,
                       ', '.join(inputs))
    if outputs:
      call = '%s = %s' % (', '.join(outputs), call)
    called = indent + call
    end = cls._getEnd(function)
    if owner is None:
      top = function
      for node in tree.body:
        if node.lineno <= function.lineno <= cls._getEnd(node):
          top = node
      end = cls._getEnd(top)
    changed = lines[:first - 1] + [called] + lines[last:end] + (
        definition) + lines[end:]
    return '\n'.join(changed), called
