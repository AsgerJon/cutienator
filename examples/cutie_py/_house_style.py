"""HouseStyle checks a file of Python against the style of the house:
the future import, one class to a file, no em-dash, the section banners
of a class, private names of more than one word, docstrings on one line
where they fit, and hints Python 3.7 reads."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import re
import types
from typing import TYPE_CHECKING

from ._text_units import TextUnits

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, FrozenSet, List, Optional, Tuple

  Finding = Tuple[int, int, int, str, str]
  IsOn = Callable[[str], bool]


def _findSpecialNames() -> FrozenSet[str]:
  """Gives the names in double underscores Python itself gives a
  meaning: those of its own types, and the hooks of a class and a
  module that no type of it has."""
  found = set()
  for kind in (object, type, int, float, complex, bool, str, bytes,
               bytearray, list, tuple, dict, set, frozenset, range, slice,
               memoryview, property, staticmethod, classmethod,
               BaseException, types.FunctionType, types.ModuleType,
               types.GeneratorType, types.CoroutineType):
    found.update(name for name in dir(kind) if name.startswith('__'))
  found.update((
      '__slots__', '__all__', '__match_args__', '__set_name__', '__get__',
      '__set__', '__delete__', '__enter__', '__exit__', '__aenter__',
      '__aexit__', '__await__', '__aiter__', '__anext__', '__fspath__',
      '__index__', '__class_getitem__', '__init_subclass__', '__prepare__',
      '__instancecheck__', '__subclasscheck__', '__missing__',
      '__length_hint__', '__post_init__', '__version__', '__author__',
      '__path__', '__file__', '__spec__', '__loader__', '__package__',
      '__builtins__', '__debug__', '__mro_entries__', '__abstractmethods__',
      '__copy__', '__deepcopy__', '__getstate__', '__setstate__',
      '__reduce__', '__reduce_ex__', '__getnewargs__', '__getnewargs_ex__',
      '__bytes__', '__complex__', '__round__', '__trunc__', '__floor__',
      '__ceil__', '__buffer__', '__release_buffer__', '__dataclass_fields__',
      '__orig_bases__', '__parameters__', '__type_params__'))
  return frozenset(found)


class HouseStyle:
  """
  The inspections of the group 'House Style', each by its key, as
  'Inspections' lists them; 'check' gives each finding as (line,
  column, length, key, message), the line from 1 and the columns in
  characters, for the inspections 'isOn' says are made:

  - futureAnnotations: a file with code and no 'from __future__ import
    annotations';
  - oneClassPerFile: each class of a file after its first, at the top of
    the file;
  - emDash: each em-dash, in code, a comment or a text;
  - sectionBanners: a class with no section banner in it, a line as
    '#  GETTERS  # # #', see 'BANNERS';
  - singleWordDunder: a name of a class, or of its instances through
    'self' or 'cls', in double underscores and of one word, as
    '__value__', that Python gives no meaning ('SPECIAL'); the house
    names them in two or more, as '__ritual_files__';
  - oneLineDocstring: a docstring over several lines whose words fit on
    one line of the width, with its indentation and quotes;
  - unionOperator: 'X | Y' in a hint, which Python 3.7 cannot read;
    'Optional[X]' and 'Union[X, Y]' are what it reads.

  The width is the margin of Code Style, 'maxLineLength'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def getDocstring(node: ast.AST) -> Optional[ast.Expr]:
    """Gives the statement of the docstring of a module, class or
    function, or None."""
    body = getattr(node, 'body', None)
    if body and isinstance(body[0], ast.Expr) and isinstance(
        body[0].value, ast.Constant) and isinstance(
        body[0].value.value, str):
      return body[0]
    return None

  @classmethod
  def isBanner(cls, line: str) -> bool:
    """Tells whether a line is the title of a section banner, as
    '  #  GETTERS  # # # #'."""
    return cls.BANNER_LINE.match(line) is not None

  @staticmethod
  def findOneLine(lines: List[str], node: ast.Expr,
                  width: int) -> Optional[str]:
    """Gives a docstring over several lines as one line, its words
    joined by single spaces in triple double quotes, where it is one
    paragraph in triple double quotes with no backslash and fits the
    width; else None."""
    first, last = node.lineno, node.end_lineno
    if last == first:
      return None
    source = '\n'.join(lines[first - 1:last])
    indent = lines[first - 1][:len(lines[first - 1]) - len(
        lines[first - 1].lstrip())]
    held = source.strip()
    if not (held.startswith('"""') and held.endswith('"""')) or (
        '\\' in held) or len(held) < 6:
      return None
    inner = held[3:-3]
    if not inner.strip() or re.search(r'\n\s*\n', inner.strip()):
      return None
    made = '%s"""%s"""' % (indent, ' '.join(inner.split()))
    if len(made) > width:
      return None
    return made

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  KEYS = ('futureAnnotations', 'oneClassPerFile', 'emDash',
          'sectionBanners', 'singleWordDunder', 'oneLineDocstring',
          'unionOperator')
  #  The sections of a class, in their order, and the parts of the
  #  section NAMESPACE, as the house writes them.
  BANNERS = ('STATIC METHODS', 'NAMESPACE', 'GETTERS', 'SETTERS',
             'NOTIFIERS', 'CONSTRUCTORS', 'DOMAIN SPECIFIC',
             'OPTIONAL METHODS', 'REQUIRED METHODS', 'PARENT METHODS',
             'PUBLIC METHODS')
  VARIABLES = ('Class Variables', 'Fallback Variables',
               'Private Variables', 'Public Variables',
               'Virtual Variables')
  BANNER_LINE = re.compile(r'^\s*#  \S.*?\s+#( #)+\s*$')
  LABEL_LINE = re.compile(r'^\s*#  (%s)\s*$' % '|'.join(VARIABLES))
  EM_DASH = '—'
  SPECIAL = _findSpecialNames()
  ONE_WORD = re.compile(r'^__[A-Za-z0-9]+__$')
  FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)

  #  Fallback Variables

  #  Private Variables
  __style_lines__ = None
  __style_tree__ = None
  __style_on__ = None
  __style_width__ = None
  __style_found__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, text: str, tree: ast.Module, isOn: IsOn,
               width: int) -> None:
    """A checker of a text, as the tree Python made of it, to a width."""
    self.__style_lines__ = text.split('\n')
    self.__style_tree__ = tree
    self.__style_on__ = isOn
    self.__style_width__ = width
    self.__style_found__ = []

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _add(self, line: int, column: int, length: int, key: str,
           message: str) -> None:
    """Notes a finding, the column in characters."""
    self.__style_found__.append((line, column, max(1, length), key,
                                 message))

  def _column(self, line: int, offset: int) -> int:
    """Gives the column in characters of a column in bytes of 'ast'."""
    return TextUnits.fromBytes(self.__style_lines__[line - 1], offset)

  def _addNode(self, node: ast.AST, key: str, message: str) -> None:
    """Notes a finding over a node, or the rest of its first line."""
    column = self._column(node.lineno, node.col_offset)
    if node.end_lineno == node.lineno:
      length = self._column(node.lineno, node.end_col_offset) - column
    else:
      length = len(self.__style_lines__[node.lineno - 1]) - column
    self._add(node.lineno, column, length, key, message)

  def _addName(self, node: ast.AST, key: str, message: str) -> None:
    """Notes a finding over the name of a class or function."""
    text = self.__style_lines__[node.lineno - 1]
    found = re.search(r'\b(?:def|class)\s+(%s)\b' % re.escape(node.name),
                      text)
    column = found.start(1) if found else self._column(
        node.lineno, node.col_offset)
    self._add(node.lineno, column, len(node.name), key, message)

  def _checkFuture(self) -> None:
    """futureAnnotations: code without the future import."""
    tree = self.__style_tree__
    body = list(tree.body)
    if body and self.getDocstring(tree) is not None:
      body = body[1:]
    if not body:
      return
    for statement in body:
      if isinstance(statement, ast.ImportFrom) and (
          statement.module == '__future__') and any(
          alias.name == 'annotations' for alias in statement.names):
        return
    self._addNode(body[0], 'futureAnnotations',
                  "No 'from __future__ import annotations'")

  def _checkClasses(self) -> None:
    """oneClassPerFile: each class of the module after its first."""
    classes = [node for node in self.__style_tree__.body
               if isinstance(node, ast.ClassDef)]
    for node in classes[1:]:
      self._addName(node, 'oneClassPerFile', "'%s' is a class of the file "
                    "beside '%s': one class to a file" % (
                        node.name, classes[0].name))

  def _checkDashes(self) -> None:
    """emDash: each em-dash of the text."""
    for number, line in enumerate(self.__style_lines__, 1):
      for found in re.finditer(self.EM_DASH, line):
        self._add(number, found.start(), 1, 'emDash', 'An em-dash')

  def _checkBanners(self) -> None:
    """sectionBanners: a class with no section banner."""
    lines = self.__style_lines__
    for node in ast.walk(self.__style_tree__):
      if not isinstance(node, ast.ClassDef):
        continue
      held = lines[node.lineno:node.end_lineno]
      if not any(self.isBanner(line) for line in held):
        self._addName(node, 'sectionBanners', "Class '%s' has no section "
                      'banners' % node.name)

  def _checkDunders(self) -> None:
    """singleWordDunder: a private name of a class or its instances of
    one word."""
    seen = set()
    for node in ast.walk(self.__style_tree__):
      found = []
      if isinstance(node, ast.ClassDef):
        for statement in node.body:
          targets = statement.targets if isinstance(
              statement, ast.Assign) else [statement.target] if (
              isinstance(statement, ast.AnnAssign)) else []
          found += [target for target in targets
                    if isinstance(target, ast.Name)]
      elif isinstance(node, ast.Attribute) and isinstance(
          node.ctx, ast.Store) and isinstance(node.value, ast.Name) and (
          node.value.id in ('self', 'cls')):
        found.append(node)
      for target in found:
        name = target.id if isinstance(target, ast.Name) else target.attr
        if not self.ONE_WORD.match(name) or name in self.SPECIAL or (
            id(target) in seen):
          continue
        seen.add(id(target))
        self._addNode(target, 'singleWordDunder', "'%s' is a private name "
                      'of one word; the house names them in two or more, '
                      "as '__%s_kept__'" % (name, name.strip('_')))

  def _checkDocstrings(self) -> None:
    """oneLineDocstring: a docstring over several lines that fits on
    one."""
    lines, width = self.__style_lines__, self.__style_width__
    for node in ast.walk(self.__style_tree__):
      if not isinstance(node, (ast.Module, ast.ClassDef, *self.FUNCTIONS)):
        continue
      docstring = self.getDocstring(node)
      if docstring is None:
        continue
      if self.findOneLine(lines, docstring, width) is not None:
        self._addNode(docstring, 'oneLineDocstring',
                      'A docstring that fits on one line')

  def _checkUnions(self) -> None:
    """unionOperator: 'X | Y' in a hint."""
    hints = []
    for node in ast.walk(self.__style_tree__):
      if isinstance(node, ast.arg) and node.annotation is not None:
        hints.append(node.annotation)
      elif isinstance(node, self.FUNCTIONS) and node.returns is not None:
        hints.append(node.returns)
      elif isinstance(node, ast.AnnAssign):
        hints.append(node.annotation)
    for hint in hints:
      for found in self.findUnions(hint):
        self._addNode(found, 'unionOperator', "'X | Y' in a hint, which "
                      "Python 3.7 cannot read: 'Optional' or 'Union'")

  @classmethod
  def findUnions(cls, hint: ast.AST) -> List[ast.BinOp]:
    """Gives the outermost 'X | Y' of a hint, each once."""
    if isinstance(hint, ast.BinOp) and isinstance(hint.op, ast.BitOr):
      return [hint]
    found = []
    for child in ast.iter_child_nodes(hint):
      found += cls.findUnions(child)
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def check(cls, text: str, tree: ast.Module, isOn: IsOn,
            width: int) -> List[Finding]:
    """Gives what the inspections of the house that are on find in a
    text Python took, as the tree it made, to the width of a line."""
    checker = cls(text, tree, isOn, width)
    for key, method in (('futureAnnotations', checker._checkFuture),
                        ('oneClassPerFile', checker._checkClasses),
                        ('emDash', checker._checkDashes),
                        ('sectionBanners', checker._checkBanners),
                        ('singleWordDunder', checker._checkDunders),
                        ('oneLineDocstring', checker._checkDocstrings),
                        ('unionOperator', checker._checkUnions)):
      if isOn(key):
        method()
    return sorted(checker.__style_found__)
