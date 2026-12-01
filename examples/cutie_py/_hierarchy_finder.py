"""HierarchyFinder finds the parents and the children of a class, and who
calls a function, in the files of a project: Type Hierarchy and Call
Hierarchy as PyCharm names them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Set, Tuple

  ClassFound = Tuple[str, str, int, List[str]]
  Caller = Tuple[Optional[str], str, str, int]
  #  A row: its text, its detail, the file and line it opens, or None
  #  and 0, its indentation, and whether it is the one asked about.
  Line = Tuple[str, str, Optional[str], int, int, bool]


class HierarchyFinder:
  """
  The hierarchies, as plain functions of the texts of the files of a
  project by path, by names alone, as Python's tree gives them:

  'readClasses' gives each class: its name, file, line and the last
  part of the name of each base, 'Base' of 'module.Base'.

  'writeTypeRows' gives the rows of the hierarchy of a class: its
  parents, each a step further in than its child, the class itself, and
  its children, each a step in from its parent; a parent not defined in
  the project shows with no place. A class defined in more files than
  one is taken from the file given first, where it has one.

  'findCallers' gives each call of a name, as 'name(...)' or
  'x.name(...)': the function it is in, its name and as 'Class.method',
  '<module>' at the top of a file, and where the call is. 'writeCallRows'
  gives the rows of who calls a function, and who calls those, to a
  depth, a function already on the way down not followed again.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _parse(text: str) -> Optional[ast.AST]:
    """Gives the tree of a text, or None where Python does not take
    it."""
    try:
      return ast.parse(text)
    except (SyntaxError, ValueError):
      return None

  @staticmethod
  def _lastName(node: ast.AST) -> Optional[str]:
    """Gives the last part of a name, 'b' of 'a.b' and of 'a.b[c]'."""
    if isinstance(node, ast.Subscript):
      node = node.value
    if isinstance(node, ast.Name):
      return node.id
    if isinstance(node, ast.Attribute):
      return node.attr
    return None

  @classmethod
  def findEnclosing(cls, text: str, line: int,
                    classes: bool) -> Optional[str]:
    """Gives the name of the innermost class, or function, a line of a
    text lies in, from 1, or None."""
    tree = cls._parse(text)
    if tree is None:
      return None
    kinds = (ast.ClassDef,) if classes else (ast.FunctionDef,
                                             ast.AsyncFunctionDef)
    found, depth = None, -1
    for node in ast.walk(tree):
      if not isinstance(node, kinds):
        continue
      end = getattr(node, 'end_lineno', None) or max(
          getattr(one, 'lineno', 0) for one in ast.walk(node))
      first = min([node.lineno] + [one.lineno
                                   for one in node.decorator_list])
      if first <= line <= end and first > depth:
        found, depth = node.name, first
    return found

  @classmethod
  def readClasses(cls, texts: Dict[str, str]) -> List[ClassFound]:
    """Gives the classes of the texts, see the class."""
    found = []
    for path in sorted(texts):
      tree = cls._parse(texts[path])
      if tree is None:
        continue
      for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
          bases = [cls._lastName(base) for base in node.bases]
          found.append((node.name, path, node.lineno,
                        [base for base in bases if base]))
    return found

  @staticmethod
  def _pick(classes: List[ClassFound], name: str,
            here: Optional[str]) -> Optional[ClassFound]:
    """Gives the class of a name, from the file given where it is
    there."""
    named = [one for one in classes if one[0] == name]
    for one in named:
      if one[1] == here:
        return one
    return named[0] if named else None

  @classmethod
  def writeTypeRows(cls, texts: Dict[str, str], name: str,
                    here: Optional[str] = None) -> List[Line]:
    """
    Gives the rows of the hierarchy of a class, see the class.

    Raises
    ------

    ValueError
      No class of the name is in the texts.
    """
    classes = cls.readClasses(texts)
    chosen = cls._pick(classes, name, here)
    if chosen is None:
      raise ValueError("No class '%s' in the project." % name)
    rows: List[Line] = []

    def up(bases: List[str], depth: int, seen: Set[str]) -> None:
      for base in bases:
        found = cls._pick(classes, base, None)
        if found is None:
          rows.append((base, 'not in the project', None, 0, depth, False))
          continue
        rows.append((base, cls._show(found[1]), found[1], found[2],
                     depth, False))
        if base not in seen:
          up(found[3], depth + 1, seen | {base})

    def down(parent: str, depth: int, seen: Set[str]) -> None:
      for one in classes:
        if parent in one[3] and one[0] not in seen:
          rows.append((one[0], cls._show(one[1]), one[1], one[2],
                       depth, False))
          down(one[0], depth + 1, seen | {one[0]})

    rows.append((chosen[0], cls._show(chosen[1]), chosen[1],
                 chosen[2], 0, True))
    up(chosen[3], 1, {chosen[0]})
    parents = len(rows) - 1
    if parents:
      rows.insert(1, ('Parents', '', None, 0, 0, False))
    before = len(rows)
    down(chosen[0], 1, {chosen[0]})
    if len(rows) > before:
      rows.insert(before, ('Children', '', None, 0, 0, False))
    return rows

  @staticmethod
  def _show(path: str) -> str:
    """Gives a path as the rows show it: its folder and file."""
    parts = path.replace(os.sep, '/').split('/')
    return '/'.join(parts[-2:])

  @classmethod
  def findCallers(cls, texts: Dict[str, str], name: str) -> List[Caller]:
    """Gives each call of a name in the texts, see the class."""
    found: List[Caller] = []
    for path in sorted(texts):
      tree = cls._parse(texts[path])
      if tree is None:
        continue

      def visit(node: ast.AST, outer: List[ast.AST]) -> None:
        if isinstance(node, ast.Call) and cls._lastName(
            node.func) == name and not isinstance(node.func, ast.Subscript):
          functions = [one for one in outer if isinstance(
              one, (ast.FunctionDef, ast.AsyncFunctionDef))]
          label = '.'.join(one.name for one in outer if isinstance(
              one, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)))
          caller = functions[-1].name if functions else None
          found.append((caller, label or '<module>', path, node.lineno))
        inner = outer + [node] if isinstance(node, (
            ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) else outer
        for child in ast.iter_child_nodes(node):
          visit(child, inner)

      visit(tree, [])
    return found

  @classmethod
  def writeCallRows(cls, texts: Dict[str, str], name: str,
                    depth: int = 3, most: int = 500) -> List[Line]:
    """Gives the rows of who calls a function, see the class, at most
    'most' of them."""
    rows: List[Line] = [(name, 'called by', None, 0, 0, True)]
    known: Dict[str, List[Caller]] = {}

    def callers(called: str) -> List[Caller]:
      if called not in known:
        known[called] = cls.findCallers(texts, called)
      return known[called]

    def walk(called: str, level: int, way: Set[str]) -> None:
      for caller, label, path, line in callers(called):
        if len(rows) >= most:
          return
        rows.append((label, '%s:%d' % (cls._show(path), line),
                     path, line, level, False))
        if caller is not None and level < depth and caller not in way:
          walk(caller, level + 1, way | {caller})

    walk(name, 1, {name})
    if len(rows) == 1:
      rows.append(('No calls found.', '', None, 0, 1, False))
    return rows

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
