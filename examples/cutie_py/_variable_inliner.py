"""VariableInliner puts the value of a variable in place of each use of
it and takes its assignment away, Inline Variable as PyCharm names it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import io
import sys
import tokenize
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple

  Place = Tuple[int, int]


class VariableInliner:
  """
  Inline Variable, as a plain function of a text, 'inline', that gives
  the new text, or raises 'ValueError' saying why it cannot.

  The cursor is on the variable, where it is bound or where it is used.
  It must be bound once in its function, or in the file or class it is
  in, by a plain assignment of it alone, 'name = value' or 'name: type =
  value', and used only after it. Its value goes in place of each use,
  in parentheses unless it is a name, a constant, a call, an attribute,
  an item or a display, which need none, or the use is the whole value
  of a statement, an argument of a call, or an item of a list, a set or
  a dict, where none is needed either; the assignment goes away, or
  becomes 'pass' where it was all its block held.

  A function or class inside that binds the name of its own has a
  variable of its own, left as it is.

  Refused: a variable bound more than once, by 'for', 'with', 'import',
  '+=' or as a parameter; one declared
  'global' or 'nonlocal'; one used before it is bound, or not used; a
  value that reads a name bound again before a use, as the use would
  read the new value; and, before Python 3.12, a use inside an f-string,
  whose places Python does not tell.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _toColumn(lines: List[str], line: int, offset: int) -> int:
    """Gives the column, in letters, of an offset in bytes of UTF-8 on a
    line, from 1, as Python's tree tells places."""
    encoded = lines[line - 1].encode('utf-8')
    return len(encoded[:offset].decode('utf-8', 'replace'))

  @staticmethod
  def _toPlace(starts: List[int], line: int, column: int) -> int:
    """Gives the place in the text of a line, from 1, and a column."""
    return starts[line - 1] + column

  @staticmethod
  def _findScopes(tree: ast.AST) -> List[ast.AST]:
    """Gives the module, the classes and the functions, outermost
    first."""
    kinds = (ast.Module, ast.ClassDef, ast.FunctionDef,
             ast.AsyncFunctionDef, ast.Lambda)
    return [node for node in ast.walk(tree) if isinstance(node, kinds)]

  @staticmethod
  def _walkScope(scope: ast.AST) -> List[ast.AST]:
    """Gives the nodes of a scope, not of the functions and classes in
    it, though the defaults and decorators of those."""
    found, waiting = [], list(ast.iter_child_nodes(scope))
    inner = (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef,
             ast.Lambda)
    while waiting:
      node = waiting.pop()
      found.append(node)
      if isinstance(node, inner):
        if isinstance(node, ast.Lambda):
          waiting.extend(node.args.defaults)
          continue
        waiting.extend(node.decorator_list)
        if not isinstance(node, ast.ClassDef):
          waiting.extend(node.args.defaults)
          waiting.extend(default for default in node.args.kw_defaults
                         if default is not None)
        continue
      waiting.extend(ast.iter_child_nodes(node))
    return found

  @staticmethod
  def _bindsName(scope: ast.AST, name: str) -> bool:
    """Tells whether a function or class binds a name of its own: as a
    parameter, by a store, or declared 'global' or 'nonlocal'."""
    if isinstance(scope, (ast.FunctionDef, ast.AsyncFunctionDef,
                          ast.Lambda)):
      arguments = scope.args
      every = [*getattr(arguments, 'posonlyargs', []), *arguments.args,
               *arguments.kwonlyargs, arguments.vararg, arguments.kwarg]
      if any(argument is not None and argument.arg == name
             for argument in every):
        return True
    for node in VariableInliner._walkScope(scope):
      if isinstance(node, ast.Name) and node.id == name and (
          not isinstance(node.ctx, ast.Load)):
        return True
      if isinstance(node, (ast.Global, ast.Nonlocal)) and (
          name in node.names):
        return True
      if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                           ast.ClassDef)) and node.name == name:
        return True
      if isinstance(node, ast.alias) and (
          node.asname or node.name.split('.')[0]) == name:
        return True
      if isinstance(node, ast.ExceptHandler) and node.name == name:
        return True
    return False

  @staticmethod
  def _needsNoParens(value: ast.AST) -> bool:
    """Tells whether a value may stand anywhere as it is."""
    kinds = [ast.Name, ast.Attribute, ast.Subscript, ast.Call, ast.List,
             ast.Dict, ast.Set, ast.ListComp, ast.DictComp, ast.SetComp,
             ast.GeneratorExp]
    kinds += [getattr(ast, kind) for kind in (
        'Constant', 'Num', 'Str', 'Bytes', 'NameConstant')
              if hasattr(ast, kind)]
    return isinstance(value, tuple(kinds))

  @staticmethod
  def _standsAlone(use: ast.AST, parent: Optional[ast.AST],
                   value: ast.AST) -> bool:
    """Tells whether a value may go in place of a use without
    parentheses where the use is: the whole value of a statement, an
    argument of a call, an item of a list or a key or value of a dict;
    never a tuple, a yield or a walrus, which need them there too."""
    kinds = (ast.Tuple, ast.Yield, ast.YieldFrom, ast.Starred)
    kinds += (ast.NamedExpr,) if hasattr(ast, 'NamedExpr') else ()
    if isinstance(value, kinds):
      return False
    if isinstance(parent, (ast.Return, ast.Expr, ast.Assign,
                           ast.AnnAssign)):
      return getattr(parent, 'value', None) is use
    if isinstance(parent, ast.Call):
      return use in parent.args
    if isinstance(parent, ast.keyword):
      return True
    if isinstance(parent, (ast.List, ast.Set)):
      return True
    if isinstance(parent, ast.Dict):
      return True
    return False

  @classmethod
  def _findValueEnd(cls, text: str, starts: List[int],
                    statement: ast.stmt) -> Tuple[int, int]:
    """Gives where the value of an assignment ends, before a comment,
    and where its line ends, after the line break, as places."""
    tokens = tokenize.generate_tokens(io.StringIO(text).readline)
    last, ended = None, False
    for token in tokens:
      if token.start[0] < statement.lineno:
        continue
      if token.type in (tokenize.NEWLINE, tokenize.ENDMARKER):
        line, column = token.end
        return (cls._toPlace(starts, *last), min(
            cls._toPlace(starts, line, column), len(text)))
      if token.type == tokenize.OP and token.string == ';':
        ended = True
      if token.type not in (tokenize.COMMENT, tokenize.NL) and not ended:
        last = token.end
    raise ValueError('The assignment has no end.')

  @classmethod
  def inline(cls, text: str, line: int,
             column: int) -> Tuple[str, int, str]:
    """
    Gives the text with the variable at a line, from 1, and column, in
    letters from 0, put in place of each use of it, how many uses, and
    its name. See the class.

    Raises
    ------

    ValueError
      Python does not take the text, there is no variable there, or it
      cannot be put in place, see the class.
    """
    try:
      tree = ast.parse(text)
    except SyntaxError as error:
      raise ValueError('Python does not take the file: %s.' % error.msg)
    lines = text.split('\n')
    starts, place = [], 0
    for one in lines:
      starts.append(place)
      place += len(one) + 1
    target = None
    for node in ast.walk(tree):
      if isinstance(node, ast.Name) and node.lineno == line:
        first = cls._toColumn(lines, line, node.col_offset)
        if first <= column <= first + len(node.id):
          target = node
          break
    if target is None:
      raise ValueError('The cursor is on no variable.')
    name = target.id
    scope = None
    for candidate in cls._findScopes(tree):
      if target in cls._walkScope(candidate):
        scope = candidate
        break
    nodes = cls._walkScope(scope)
    stores = [node for node in nodes if isinstance(node, ast.Name) and (
        node.id == name) and not isinstance(node.ctx, ast.Load)]
    if any(isinstance(node, (ast.Global, ast.Nonlocal)) and name in (
        node.names) for node in nodes):
      raise ValueError("'%s' is declared global or nonlocal." % name)
    if isinstance(scope, (ast.FunctionDef, ast.AsyncFunctionDef)):
      arguments = scope.args
      every = [*getattr(arguments, 'posonlyargs', []), *arguments.args,
               *arguments.kwonlyargs, arguments.vararg, arguments.kwarg]
      if any(argument is not None and argument.arg == name
             for argument in every):
        raise ValueError("'%s' is a parameter." % name)
    others = [node for node in nodes if (
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                          ast.ClassDef)) and node.name == name) or (
        isinstance(node, ast.alias) and (
            node.asname or node.name.split('.')[0]) == name) or (
        isinstance(node, ast.ExceptHandler) and node.name == name)]
    if not stores and not others:
      raise ValueError("'%s' is not bound here, in the function, class or "
                       'file the cursor is in.' % name)
    if len(stores) + len(others) != 1:
      raise ValueError("'%s' is bound %d times here; only a variable "
                       'bound once is put in place.' % (
                           name, len(stores) + len(others)))
    assignment = None
    for node in nodes:
      if isinstance(node, ast.Assign) and len(node.targets) == 1 and (
          node.targets[0] is stores[0]):
        assignment = node
      if isinstance(node, ast.AnnAssign) and node.target is stores[0] and (
          node.value is not None):
        assignment = node
    if assignment is None:
      raise ValueError("'%s' is not bound by a plain assignment of it "
                       'alone.' % name)
    uses = cls._findUses(scope, name)
    if not uses:
      raise ValueError("'%s' is not used." % name)
    if sys.version_info < (3, 12):
      for node in ast.walk(scope):
        if isinstance(node, ast.JoinedStr) and any(
            isinstance(inner, ast.Name) and inner.id == name
            for inner in ast.walk(node)):
          raise ValueError("'%s' is used in an f-string, whose places "
                           'Python before 3.12 does not tell.' % name)
    value = assignment.value
    valueStart = cls._toPlace(starts, value.lineno, cls._toColumn(
        lines, value.lineno, value.col_offset))
    valueEnd, lineEnd = cls._findValueEnd(text, starts, assignment)
    statementStart = cls._toPlace(starts, assignment.lineno, cls._toColumn(
        lines, assignment.lineno, assignment.col_offset))
    for use in uses:
      if (use.lineno, use.col_offset) < (value.lineno, value.col_offset):
        raise ValueError("'%s' is used before it is bound, on line %d." % (
            name, use.lineno))
      if cls._toPlace(starts, use.lineno, 0) < valueEnd:
        raise ValueError("'%s' is used on the line it is bound." % name)
    lastUse = max(use.lineno for use in uses)
    read = {node.id for node in ast.walk(value)
            if isinstance(node, ast.Name)}
    endLine = text.count('\n', 0, valueEnd) + 1
    for node in nodes:
      if isinstance(node, ast.Name) and node.id in read and not (
          isinstance(node.ctx, ast.Load)) and (
          endLine < node.lineno <= lastUse):
        raise ValueError("'%s' is bound again on line %d, before a use, "
                         "which would then read the new value." % (
                             node.id, node.lineno))
    shown = text[valueStart:valueEnd]
    parents = {child: node for node in ast.walk(tree)
               for child in ast.iter_child_nodes(node)}
    edits: List[Tuple[int, int, str]] = []
    for use in uses:
      start = cls._toPlace(starts, use.lineno, cls._toColumn(
          lines, use.lineno, use.col_offset))
      bare = cls._needsNoParens(value) or cls._standsAlone(
          use, parents.get(use), value)
      edits.append((start, start + len(name),
                    shown if bare else '(%s)' % shown))
    before = text[starts[assignment.lineno - 1]:statementStart]
    after = text[valueEnd:lineEnd].strip()
    if before.strip() or (after and not after.startswith('#')):
      raise ValueError("The assignment of '%s' shares its line with "
                       'another statement.' % name)
    body = cls._findBody(tree, assignment)
    if body is not None and len(body) == 1:
      edits.append((statementStart, valueEnd, 'pass'))
    else:
      edits.append((starts[assignment.lineno - 1], lineEnd, ''))
    changed = text
    for start, end, made in sorted(edits, reverse=True):
      changed = changed[:start] + made + changed[end:]
    try:
      ast.parse(changed)
    except SyntaxError as error:
      raise ValueError('Putting it in place would break the file: %s.' % (
          error.msg))
    return changed, len(uses), name

  @classmethod
  def _findUses(cls, scope: ast.AST, name: str) -> List[ast.Name]:
    """Gives where a scope reads a name: in it, and in the functions
    and classes in it that do not bind the name of their own."""
    uses = []
    for node in cls._walkScope(scope):
      if isinstance(node, ast.Name) and node.id == name and isinstance(
          node.ctx, ast.Load):
        uses.append(node)
      inner = (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef,
               ast.Lambda)
      if isinstance(node, inner) and not cls._bindsName(node, name):
        uses.extend(cls._findUses(node, name))
    return uses

  @staticmethod
  def _findBody(tree: ast.AST,
                statement: ast.stmt) -> Optional[List[ast.stmt]]:
    """Gives the block a statement is in."""
    for node in ast.walk(tree):
      for field in ('body', 'orelse', 'finalbody'):
        block = getattr(node, field, None)
        if isinstance(block, list) and statement in block:
          return block
      for handler in getattr(node, 'handlers', []):
        if statement in handler.body:
          return handler.body
    return None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
