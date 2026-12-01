"""QuickFixes gives the fixes Alt+Enter offers for a problem an
inspection found, each the text of the file as it would be after it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import io
import re
import tokenize
from typing import TYPE_CHECKING

from ._code_formatter import CodeFormatter
from ._house_style_fixes import HouseStyleFixes
from ._import_cleaner import ImportCleaner
from ._text_units import TextUnits

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional, Sequence, Tuple, Type

  from ._ide_settings import IdeSettings
  from ._problem import Problem

  Fix = Tuple[str, Callable[[], str]]
  Edit = Tuple[int, int, Optional[List[str]]]


class QuickFixes:
  """
  The fixes of a problem, as PyCharm offers them on Alt+Enter: each a
  title and a function that gives the whole text after the fix, which
  the editor puts in as one step to undo, changing only the lines that
  differ. A fix is offered only where it can be made: a statement
  sharing its line with another by ';', or a span the fix would have to
  cut across lines, has none.

  - unusedImport: the name taken out of its import, or the import;
  - unusedLocal: the assignment taken out, its value kept as a
    statement when it calls anything; or the variable renamed with '_'
    before it in its function;
  - mutableDefault: None the default, and the value made at the top of
    the body;
  - unreachable: the code after the 'return' taken out;
  - emptyFString: the 'f' taken off;
  - compileWarning, an invalid escape: the backslash doubled;
  - E711, E712: '==' as 'is', '!=' as 'is not'; E713, E714: 'not x in
    y' as 'x not in y', 'not x is y' as 'x is not y';
  - E722: 'except Exception:'; E731: the lambda as a def; E401: one
    import a line;
  - W291, W293, W292, W391: the spaces and blank lines at the ends
    taken away;
  - the other rules of the layout of PEP 8: the file reformatted to
    the style of the settings, see 'CodeFormatter';
  - redundantParentheses: the parentheses taken away;
    augmentedAssignment: 'x += y'; methodMayBeStatic: '@staticmethod'
    put above it and its first parameter taken away;
    unnecessaryBackslash: the backslash taken away;
    singleQuotedDocstring: the docstring in triple double quotes, where
    it holds none;
  - the inspections of the group 'House Style', and a missing
    docstring: see 'HouseStyleFixes'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _applyEdits(lines: List[str], edits: Sequence[Edit]) -> str:
    """Gives a text with edits of whole lines made, each the first and
    last line, from 1, and the lines in their place, or None where they
    go; the edits do not overlap."""
    made = list(lines)
    for first, last, held in sorted(edits, key=lambda edit: -edit[0]):
      made[first - 1:last] = held or []
    return '\n'.join(made)

  @staticmethod
  def _getIndent(line: str) -> str:
    """Gives the spaces a line begins with."""
    return line[:len(line) - len(line.lstrip())]

  @staticmethod
  def _findColumn(lines: List[str], line: int, offset: int) -> int:
    """Gives the column in characters of a column in bytes of 'ast'."""
    return TextUnits.fromBytes(lines[line - 1], offset)

  @classmethod
  def _findNode(cls, tree: ast.AST, lines: List[str], problem: Problem,
                kinds: Tuple[Type[ast.AST], ...]) -> Optional[ast.AST]:
    """Gives the node of a kind where a problem begins, or None."""
    for node in ast.walk(tree):
      if isinstance(node, kinds) and getattr(node, 'lineno', None) == (
          problem.getLine()) and cls._findColumn(
          lines, node.lineno, node.col_offset) == problem.getColumn():
        return node
    return None

  @classmethod
  def _getSpan(cls, lines: List[str], node: ast.AST
               ) -> Optional[Tuple[int, int, int]]:
    """Gives the line of a node on one line and its first and last
    column in characters, or None for one on several lines."""
    if node.lineno != node.end_lineno:
      return None
    return (node.lineno, cls._findColumn(lines, node.lineno,
                                         node.col_offset),
            cls._findColumn(lines, node.lineno, node.end_col_offset))

  @classmethod
  def _replaceSpan(cls, lines: List[str], node: ast.AST,
                   text: str) -> Optional[str]:
    """Gives the text with a node on one line written anew, or None."""
    span = cls._getSpan(lines, node)
    if span is None:
      return None
    line, first, last = span
    held = lines[line - 1]
    return cls._applyEdits(lines, [(line, line, [
        held[:first] + text + held[last:]])])

  @staticmethod
  def _isAlone(lines: List[str], node: ast.stmt) -> bool:
    """Tells whether a statement has its lines to itself: nothing but
    spaces before it, nor a ';' after it."""
    first = lines[node.lineno - 1][:node.col_offset]
    rest = lines[node.end_lineno - 1].encode('utf-8')[
        node.end_col_offset:].decode('utf-8', 'ignore').strip()
    return not first.strip() and (not rest or rest.startswith('#'))

  @staticmethod
  def _findParents(tree: ast.AST) -> dict:
    """Gives the parent of each node, by its id."""
    parents = {}
    for node in ast.walk(tree):
      for child in ast.iter_child_nodes(node):
        parents[id(child)] = node
    return parents

  @staticmethod
  def _findBody(parent: ast.AST, node: ast.stmt) -> Optional[List[ast.stmt]]:
    """Gives the body of a parent a statement stands in."""
    for field in ('body', 'orelse', 'finalbody', 'handlers'):
      body = getattr(parent, field, None)
      if isinstance(body, list) and any(item is node for item in body):
        return body
    return None

  @staticmethod
  def _findStart(node: ast.AST) -> int:
    """Gives the first line of a statement, its decorators counted."""
    return min([node.lineno] + [decorator.lineno for decorator in getattr(
        node, 'decorator_list', ())])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The rules of PEP 8 of the layout a reformat fixes, by their codes'
  #  beginnings.
  LAYOUT = ('E1', 'E2', 'E3', 'W1', 'W2', 'W3')
  #  What may follow a backslash in a string that is not raw.
  ESCAPES = frozenset('\n\\\'"abfnrtv01234567xNuU')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def findFixes(cls, text: str, problem: Problem,
                settings: IdeSettings) -> List[Fix]:
    """Gives the fixes of a problem in a text, none where Python cannot
    read the text or the inspection has none; see the class."""
    key = problem.getKey()
    if key is None:
      return []
    try:
      tree = ast.parse(text)
    except SyntaxError:
      return []
    lines = text.split('\n')
    finders = {
        'unusedImport': cls._fixImport, 'unusedLocal': cls._fixLocal,
        'mutableDefault': cls._fixDefault,
        'unreachable': cls._fixUnreachable,
        'emptyFString': cls._fixFString, 'compileWarning': cls._fixEscape,
        'E711': cls._fixCompare, 'E712': cls._fixCompare,
        'E713': cls._fixNot, 'E714': cls._fixNot, 'E722': cls._fixExcept,
        'E731': lambda *given: cls._fixLambda(*given, unit=(
            settings.getIndentUnit())), 'E401': cls._fixImports,
        'W291': cls._fixSpaces, 'W293': cls._fixSpaces,
        'W292': cls._fixEnd, 'W391': cls._fixEnd,
        'redundantParentheses': cls._fixParentheses,
        'augmentedAssignment': cls._fixAugmented,
        'methodMayBeStatic': cls._fixStatic,
        'unnecessaryBackslash': cls._fixBackslash,
        'singleQuotedDocstring': cls._fixQuotes,
    }
    fixes = []
    finder = finders.get(key)
    if finder is not None:
      fixes += finder(text, tree, lines, problem)
    fixes += HouseStyleFixes.findFixes(text, tree, problem,
                                       settings.get('maxLineLength'))
    if key.startswith(cls.LAYOUT):
      fixes.append(('Reformat File', lambda: CodeFormatter(
          settings).reformat(text)))
    return fixes

  @classmethod
  def _fixImport(cls, text: str, tree: ast.AST, lines: List[str],
                 problem: Problem) -> List[Fix]:
    """Takes an unused name out of its import."""
    found = re.match(r"Unused import '(.+)'", problem.getMessage())
    if found is None:
      return []
    bound = found.group(1)
    for node in ast.walk(tree):
      if not isinstance(node, (ast.Import, ast.ImportFrom)) or not (
          node.lineno <= problem.getLine() <= node.end_lineno):
        continue
      if not cls._isAlone(lines, node):
        return []
      pairs = [(alias.name, alias.asname) for alias in node.names]
      kept = [pair for pair in pairs
              if (pair[1] or pair[0].split('.')[0]) != bound]
      if len(kept) == len(pairs):
        return []
      record = {'column': cls._findColumn(lines, node.lineno,
                                          node.col_offset),
                'module': node.module or '' if isinstance(
                    node, ast.ImportFrom) else None,
                'level': getattr(node, 'level', 0) or 0}
      written = ImportCleaner.writeImport(record, kept) if kept else None
      title = ("Remove '%s' from the import" % bound if kept
               else "Remove the import of '%s'" % bound)
      return [(title, lambda written=written, node=node: cls._applyEdits(
          lines, [(node.lineno, node.end_lineno, written)]))]
    return []

  @classmethod
  def _fixLocal(cls, text: str, tree: ast.AST, lines: List[str],
                problem: Problem) -> List[Fix]:
    """Takes out an assignment to a local never read, or renames it."""
    target = cls._findNode(tree, lines, problem, (ast.Name,))
    if target is None:
      return []
    name = target.id
    parents = cls._findParents(tree)
    statement = parents.get(id(target))
    function = statement
    while function is not None and not isinstance(
        function, (ast.FunctionDef, ast.AsyncFunctionDef)):
      function = parents.get(id(function))
    fixes = []
    if isinstance(statement, (ast.Assign, ast.AnnAssign)) and (
        cls._isAlone(lines, statement)) and (
        isinstance(statement, ast.AnnAssign) or (
            len(statement.targets) == 1)):
      body = cls._findBody(parents.get(id(statement)), statement)
      indent = cls._getIndent(lines[statement.lineno - 1])
      calls = statement.value is not None and any(
          isinstance(node, (ast.Call, ast.Await, ast.Yield,
                            ast.YieldFrom))
          for node in ast.walk(statement.value))
      if calls:
        written = [indent + ast.unparse(statement.value)]
      elif body is not None and len(body) == 1:
        written = [indent + 'pass']
      else:
        written = None
      fixes.append(("Remove the assignment to '%s'" % name,
                    lambda: cls._applyEdits(lines, [(
                        statement.lineno, statement.end_lineno, written)])))
    if function is not None:
      fixes.append(("Rename to '_%s'" % name, lambda: cls._renameIn(
          text, function, name, '_' + name)))
    return fixes

  @staticmethod
  def _renameIn(text: str, scope: ast.AST, old: str, new: str) -> str:
    """Gives a text with a name renamed within the lines of a scope, not
    where it follows a dot, as an attribute."""
    lines = text.split('\n')
    places, before = [], None
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
      if token.type == tokenize.NAME and token.string == old and (
          scope.lineno <= token.start[0] <= scope.end_lineno) and not (
          before is not None and before.string == '.'):
        places.append(token.start)
      if token.type not in (tokenize.NL, tokenize.COMMENT):
        before = token
    for line, column in reversed(places):
      held = lines[line - 1]
      lines[line - 1] = held[:column] + new + held[column + len(old):]
    return '\n'.join(lines)

  @classmethod
  def _fixDefault(cls, text: str, tree: ast.AST, lines: List[str],
                  problem: Problem) -> List[Fix]:
    """Makes a mutable default None, the value made in the body."""
    default = cls._findNode(tree, lines, problem, (ast.expr,))
    if default is None:
      return []
    for function in ast.walk(tree):
      if not isinstance(function, (ast.FunctionDef, ast.AsyncFunctionDef)):
        continue
      arguments = function.args
      named = list(zip((arguments.posonlyargs + arguments.args)[
          len(arguments.posonlyargs + arguments.args)
          - len(arguments.defaults):], arguments.defaults)) + [
          pair for pair in zip(arguments.kwonlyargs, arguments.kw_defaults)
          if pair[1] is not None]
      for argument, value in named:
        if value is not default:
          continue
        first = function.body[0]
        if first.lineno == function.lineno:
          return []
        keep = first if isinstance(first, ast.Expr) and isinstance(
            first.value, ast.Constant) and isinstance(
            first.value.value, str) else None
        indent = cls._getIndent(lines[first.lineno - 1])
        step = indent[len(cls._getIndent(lines[function.lineno - 1])):]
        made = ['%sif %s is None:' % (indent, argument.arg),
                '%s%s%s = %s' % (indent, step, argument.arg,
                                 ast.unparse(default))]
        at = keep.end_lineno + 1 if keep is not None else first.lineno
        if at > len(lines):
          return []
        span = cls._getSpan(lines, default)
        if span is None:
          return []
        line, left, right = span
        held = lines[line - 1]
        edits = [(line, line, [held[:left] + 'None' + held[right:]]),
                 (at, at, made + [lines[at - 1]])]
        return [('Replace the default with None', lambda: cls._applyEdits(
            lines, edits))]
    return []

  @classmethod
  def _fixUnreachable(cls, text: str, tree: ast.AST, lines: List[str],
                      problem: Problem) -> List[Fix]:
    """Takes out the code after a statement that leaves its body."""
    for node in ast.walk(tree):
      for field in ('body', 'orelse', 'finalbody'):
        body = getattr(node, field, None)
        if not isinstance(body, list):
          continue
        for index, statement in enumerate(body):
          if isinstance(statement, ast.stmt) and cls._findStart(
              statement) == problem.getLine() and index > 0:
            last = body[-1].end_lineno
            if not cls._isAlone(lines, body[-1]):
              return []
            return [('Remove the unreachable code', lambda: (
                cls._applyEdits(lines, [(problem.getLine(), last,
                                         None)])))]
    return []

  @classmethod
  def _fixFString(cls, text: str, tree: ast.AST, lines: List[str],
                  problem: Problem) -> List[Fix]:
    """Takes the 'f' off an f-string without placeholders."""
    line, column = problem.getLine(), problem.getColumn()
    held = lines[line - 1]
    end = column
    while end < len(held) and held[end] in 'rRbBuUfF':
      end += 1
    prefix = held[column:end]
    if 'f' not in prefix.lower():
      return []
    node = cls._findNode(tree, lines, problem, (ast.JoinedStr,))
    span = None if node is None else cls._getSpan(lines, node)
    if span is None or '{{' in held[span[1]:span[2]] or (
        '}}' in held[span[1]:span[2]]):
      return []
    plain = prefix.replace('f', '').replace('F', '')
    return [("Remove the 'f' prefix", lambda: cls._applyEdits(lines, [(
        line, line, [held[:column] + plain + held[end:]])]))]

  @classmethod
  def _fixEscape(cls, text: str, tree: ast.AST, lines: List[str],
                 problem: Problem) -> List[Fix]:
    """Doubles the backslash of each invalid escape in the strings of a
    line Python warns of."""
    if 'escape sequence' not in problem.getMessage():
      return []
    line = problem.getLine()
    pieces = []
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
      if token.type == tokenize.STRING and token.start[0] == line == (
          token.end[0]):
        pieces.append(token)
    held, changed = lines[line - 1], False
    for token in reversed(pieces):
      prefix = re.match(r'[A-Za-z]*', token.string).group(0)
      if 'r' in prefix.lower():
        continue
      body, written, index = token.string, [], 0
      while index < len(body):
        written.append(body[index])
        if body[index] == '\\' and index + 1 < len(body):
          if body[index + 1] not in cls.ESCAPES:
            written.append('\\')
            changed = True
          else:
            written.append(body[index + 1])
            index += 1
        index += 1
      first, last = token.start[1], token.end[1]
      held = held[:first] + ''.join(written) + held[last:]
    if not changed:
      return []
    return [('Escape the backslash', lambda: cls._applyEdits(lines, [(
        line, line, [held])]))]

  @classmethod
  def _fixCompare(cls, text: str, tree: ast.AST, lines: List[str],
                  problem: Problem) -> List[Fix]:
    """Writes '==' as 'is' and '!=' as 'is not' in a comparison to None,
    True or False."""
    node = cls._findNode(tree, lines, problem, (ast.Compare,))
    if node is None or len(node.ops) != 1 or not isinstance(
        node.ops[0], (ast.Eq, ast.NotEq)):
      return []
    left, right = node.left, node.comparators[0]
    if left.end_lineno != right.lineno:
      return []
    line = left.end_lineno
    held = lines[line - 1]
    start = cls._findColumn(lines, line, left.end_col_offset)
    end = cls._findColumn(lines, line, right.col_offset)
    equal = isinstance(node.ops[0], ast.Eq)
    between = held[start:end].replace('==' if equal else '!=',
                                      'is' if equal else 'is not', 1)
    title = "Replace '%s' with '%s'" % (
        '==' if equal else '!=', 'is' if equal else 'is not')
    return [(title, lambda: cls._applyEdits(lines, [(line, line, [
        held[:start] + between + held[end:]])]))]

  @classmethod
  def _fixNot(cls, text: str, tree: ast.AST, lines: List[str],
              problem: Problem) -> List[Fix]:
    """Writes 'not x in y' as 'x not in y', 'not x is y' as 'x is not
    y'."""
    node = cls._findNode(tree, lines, problem, (ast.UnaryOp,))
    if node is None or not isinstance(node.operand, ast.Compare):
      return []
    compare = node.operand
    word = 'not in' if isinstance(compare.ops[0], ast.In) else 'is not'
    written = '%s %s %s' % (ast.unparse(compare.left), word,
                            ast.unparse(compare.comparators[0]))
    made = cls._replaceSpan(lines, node, written)
    if made is None:
      return []
    return [("Use '%s'" % word, lambda: made)]

  @classmethod
  def _fixExcept(cls, text: str, tree: ast.AST, lines: List[str],
                 problem: Problem) -> List[Fix]:
    """Writes a bare 'except:' as 'except Exception:'."""
    line, column = problem.getLine(), problem.getColumn()
    held = lines[line - 1]
    found = re.match(r'except\s*:', held[column:])
    if found is None:
      return []
    return [("Catch 'Exception'", lambda: cls._applyEdits(lines, [(
        line, line, [held[:column] + 'except Exception:'
                     + held[column + found.end():]])]))]

  @classmethod
  def _fixLambda(cls, text: str, tree: ast.AST, lines: List[str],
                 problem: Problem, unit: str) -> List[Fix]:
    """Writes a lambda given a name as a def, its body indented by a
    step of the style."""
    node = cls._findNode(tree, lines, problem, (ast.Assign, ast.AnnAssign))
    if node is None or not cls._isAlone(lines, node):
      return []
    target = node.targets[0] if isinstance(node, ast.Assign) else (
        node.target)
    function = node.value
    indent = cls._getIndent(lines[node.lineno - 1])
    made = ['%sdef %s(%s):' % (indent, target.id,
                               ast.unparse(function.args)),
            '%s%sreturn %s' % (indent, unit, ast.unparse(function.body))]
    return [('Replace with a def', lambda: cls._applyEdits(lines, [(
        node.lineno, node.end_lineno, made)]))]

  @classmethod
  def _fixImports(cls, text: str, tree: ast.AST, lines: List[str],
                  problem: Problem) -> List[Fix]:
    """Puts each import of 'import a, b' on its own line."""
    node = cls._findNode(tree, lines, problem, (ast.Import,))
    if node is None:
      for one in ast.walk(tree):
        if isinstance(one, ast.Import) and one.lineno == problem.getLine():
          node = one
    if node is None or len(node.names) < 2 or not cls._isAlone(lines, node):
      return []
    indent = cls._getIndent(lines[node.lineno - 1])
    made = ['%simport %s' % (indent, '%s as %s' % (
        alias.name, alias.asname) if alias.asname else alias.name)
            for alias in node.names]
    return [('Put each import on its own line', lambda: cls._applyEdits(
        lines, [(node.lineno, node.end_lineno, made)]))]

  @classmethod
  def _fixSpaces(cls, text: str, tree: ast.AST, lines: List[str],
                 problem: Problem) -> List[Fix]:
    """Takes the spaces off the end of a line, or of every line."""
    line = problem.getLine()
    return [
        ('Remove the trailing spaces', lambda: cls._applyEdits(lines, [(
            line, line, [lines[line - 1].rstrip()])])),
        ('Remove the trailing spaces of every line', lambda: '\n'.join(
            held.rstrip() for held in lines))]

  @classmethod
  def _fixEnd(cls, text: str, tree: ast.AST, lines: List[str],
              problem: Problem) -> List[Fix]:
    """Ends the file with one line break, no blank lines before it."""
    return [('End the file with one line break', lambda: (
        text.rstrip('\n \t') + '\n'))]

  @classmethod
  def _fixParentheses(cls, text: str, tree: ast.AST, lines: List[str],
                      problem: Problem) -> List[Fix]:
    """Takes away parentheses that do nothing."""
    line, column = problem.getLine(), problem.getColumn()
    held = lines[line - 1]
    last = column + problem.getLength() - 1
    if held[column:column + 1] != '(' or held[last:last + 1] != ')':
      return []
    inner = held[column + 1:last].strip()
    before = held[:column]
    if before and not before.endswith(' '):
      inner = ' ' + inner
    return [('Remove the redundant parentheses', lambda: cls._applyEdits(
        lines, [(line, line, [before + inner + held[last + 1:]])]))]

  @classmethod
  def _fixAugmented(cls, text: str, tree: ast.AST, lines: List[str],
                    problem: Problem) -> List[Fix]:
    """Writes 'x = x + y' as 'x += y'."""
    node = cls._findNode(tree, lines, problem, (ast.Assign,))
    if node is None or not cls._isAlone(lines, node):
      return []
    value = node.value
    operator = {ast.Add: '+', ast.Sub: '-', ast.Mult: '*', ast.Div: '/',
                ast.FloorDiv: '//', ast.Mod: '%', ast.Pow: '**',
                ast.BitOr: '|', ast.BitAnd: '&', ast.BitXor: '^',
                ast.LShift: '<<', ast.RShift: '>>',
                ast.MatMult: '@'}.get(type(value.op))
    if operator is None:
      return []
    indent = cls._getIndent(lines[node.lineno - 1])
    made = ['%s%s %s= %s' % (indent, node.targets[0].id, operator,
                             ast.unparse(value.right))]
    return [("Replace with '%s='" % operator, lambda: cls._applyEdits(
        lines, [(node.lineno, node.end_lineno, made)]))]

  @classmethod
  def _fixStatic(cls, text: str, tree: ast.AST, lines: List[str],
                 problem: Problem) -> List[Fix]:
    """Puts '@staticmethod' above a method and takes its first parameter
    away."""
    node = None
    for one in ast.walk(tree):
      if isinstance(one, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
          one.lineno == problem.getLine()):
        node = one
    if node is None:
      return []
    first = (node.args.posonlyargs + node.args.args)[0]
    if first.lineno != node.lineno:
      return []
    held = lines[node.lineno - 1]
    start = cls._findColumn(lines, first.lineno, first.col_offset)
    end = cls._findColumn(lines, first.lineno, first.end_col_offset)
    rest = held[end:]
    gone = re.match(r'\s*(?::[^,)]*)?\s*,\s*', rest)
    if gone is not None:
      written = held[:start] + rest[gone.end():]
    else:
      closing = re.match(r'\s*(?::[^,)]*)?\s*\)', rest)
      if closing is None:
        return []
      written = held[:start] + rest[closing.end() - 1:]
    indent = cls._getIndent(held)
    return [('Make the method static', lambda: cls._applyEdits(lines, [(
        node.lineno, node.lineno, ['%s@staticmethod' % indent, written])]))]

  @classmethod
  def _fixBackslash(cls, text: str, tree: ast.AST, lines: List[str],
                    problem: Problem) -> List[Fix]:
    """Takes away a backslash brackets do not need."""
    line, column = problem.getLine(), problem.getColumn()
    held = lines[line - 1]
    if held[column:column + 1] != '\\':
      return []
    return [('Remove the backslash', lambda: cls._applyEdits(lines, [(
        line, line, [held[:column].rstrip()])]))]

  @classmethod
  def _fixQuotes(cls, text: str, tree: ast.AST, lines: List[str],
                 problem: Problem) -> List[Fix]:
    """Writes a docstring in triple double quotes."""
    node = cls._findNode(tree, lines, problem, (ast.Constant,))
    if node is None or not isinstance(node.value, str) or (
        '"' in node.value) or '\\' in ast.get_source_segment(
        text, node):
      return []
    first, last = node.lineno, node.end_lineno
    start = cls._findColumn(lines, first, node.col_offset)
    end = cls._findColumn(lines, last, node.end_col_offset)
    head, tail = lines[first - 1][:start], lines[last - 1][end:]
    written = (head + '"""' + node.value + '"""' + tail).split('\n')
    return [('Use triple double quotes', lambda: cls._applyEdits(lines, [(
        first, last, written)]))]
