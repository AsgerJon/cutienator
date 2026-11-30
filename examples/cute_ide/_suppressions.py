"""Suppressions reads the comments of a file of Python that silence its
inspections, as PyCharm and flake8 write them, and writes them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import io
import re
import tokenize
from typing import TYPE_CHECKING

from ._inspections import Inspections

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, FrozenSet, List, Optional, Tuple

  from ._problem import Problem

  Keys = Optional[FrozenSet[str]]
  Edit = Tuple[int, int, List[str]]
  Span = Tuple[int, int, Keys]


class Suppressions:
  """
  The comments of a file that silence inspections, in the two forms
  PyCharm and flake8 read:

  - '# noinspection NAME, NAME' alone on its line: the statement that
    follows it, a function or class with its body and decorators,
    where it stands above code; the whole file where it stands above
    all of the code, as PyCharm's 'Suppress for file' writes it;
  - '# noqa' at the end of a line: every inspection on that line, or
    with '# noqa: E501, W291' those named.

  A name is the key of an inspection, as 'unusedLocal' or 'E302', or
  the name PyCharm gives it, as 'PyUnusedLocal'; 'PyPep8' is every rule
  of PEP 8 and 'All' every inspection; see 'Inspections.findKeys'. A
  name of an inspection Cute IDE does not make silences nothing, so a
  file written in PyCharm reads the same. Python's own refusal is
  never silenced.

  'createEdit' writes such a comment for a problem, merged into one
  that is there; 'findScopes' gives where one may be written.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _readNames(text: str) -> Keys:
    """Gives the keys names by commas suppress, None for all."""
    keys = set()
    for name in text.replace(',', ' ').split():
      found = Inspections.findKeys(name)
      if found is None:
        return None
      keys |= found
    return frozenset(keys)

  @staticmethod
  def findStart(node: ast.AST) -> int:
    """Gives the first line of a statement, its decorators counted."""
    lines = [node.lineno] + [decorator.lineno for decorator in getattr(
        node, 'decorator_list', ())]
    return min(lines)

  @staticmethod
  def _findComments(text: str) -> List[Tuple[int, int, str]]:
    """Gives each comment of a text: its line, from 1, its column and
    its text."""
    found = []
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
      if token.type == tokenize.COMMENT:
        found.append((token.start[0], token.start[1], token.string))
    return found

  @classmethod
  def read(cls, text: str, tree: ast.Module) -> Suppressions:
    """
    Reads the comments of a text Python took, as the tree it made.

    Raises
    ------

    tokenize.TokenError
      Python's tokenizer refuses the text, which a text 'ast' took
      never makes it do.
    """
    made = cls()
    if 'noinspection' not in text and 'noqa' not in text.lower():
      return made
    lines = text.split('\n')
    starts = {}  # type: Dict[int, int]
    for node in ast.walk(tree):
      if isinstance(node, ast.stmt):
        start = cls.findStart(node)
        starts[start] = max(starts.get(start, 0), node.end_lineno)
    first = min(starts) if starts else len(lines) + 1
    for line, column, comment in cls._findComments(text):
      noqa = cls.NOQA.search(comment)
      if noqa is not None:
        codes = noqa.group('codes')
        keys = None if codes is None else cls._readNames(codes)
        made._addLine(line, keys)
        continue
      alone = not lines[line - 1][:column].strip()
      named = cls.NOINSPECTION.match(comment.strip())
      if not alone or named is None:
        continue
      keys = cls._readNames(named.group('names'))
      if line < first:
        made._addFile(keys)
        continue
      after = line + 1
      while after <= len(lines) and (
          not lines[after - 1].strip()
          or lines[after - 1].lstrip().startswith('#')):
        after += 1
      if after in starts:
        made.__suppressed_spans__.append((after, starts[after], keys))
    return made

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  NOQA = re.compile(r'#\s*noqa(?::\s*(?P<codes>[\w\s,]+?))?\s*(?:#|$)',
                    re.IGNORECASE)
  NOINSPECTION = re.compile(r'#\s*noinspection\s+(?P<names>[\w\s,]+)$')
  #  The scopes a comment is written for, and how each is named.
  SCOPES = ('line', 'statement', 'function', 'class', 'file')

  #  Fallback Variables

  #  Private Variables
  #  The keys suppressed in the whole file, an empty set for none, None
  #  for all; the spans of statements, each with its keys; the keys of
  #  each line a '# noqa' ends.
  __suppressed_file__ = frozenset()
  __suppressed_spans__ = None
  __suppressed_lines__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isSuppressed(self, problem: Problem) -> bool:
    """Tells whether a comment silences a problem."""
    key = problem.getKey()
    if key is None:
      return False
    line = problem.getLine()

    def covers(keys: Keys) -> bool:
      """Tells whether keys cover the problem's own."""
      return keys is None or key in keys

    if covers(self.__suppressed_file__):
      return True
    if line in self.__suppressed_lines__ and covers(
        self.__suppressed_lines__[line]):
      return True
    return any(first <= line <= last and covers(keys)
               for first, last, keys in self.__suppressed_spans__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _addFile(self, keys: Keys) -> None:
    """Suppresses keys in the whole file."""
    if self.__suppressed_file__ is None or keys is None:
      self.__suppressed_file__ = None
    else:
      self.__suppressed_file__ = self.__suppressed_file__ | keys

  def _addLine(self, line: int, keys: Keys) -> None:
    """Suppresses keys on a line."""
    held = self.__suppressed_lines__.get(line, frozenset())
    self.__suppressed_lines__[line] = (
        None if held is None or keys is None else held | keys)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """Nothing suppressed; see 'read'."""
    self.__suppressed_spans__ = []
    self.__suppressed_lines__ = {}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def findScopes(cls, tree: ast.Module, problem: Problem
                 ) -> List[Tuple[str, Optional[ast.AST]]]:
    """
    Gives where a comment may suppress a problem, the narrowest first:
    'line', by '# noqa', for a rule of PEP 8 or its naming;
    'statement', the one the
    problem is in; 'function' and 'class', the innermost the problem is
    in, where it is in one; and 'file'. Each with its statement, or None
    for 'line' and 'file'.

    Raises
    ------

    ValueError
      The problem was found by no inspection.
    """
    key = problem.getKey()
    if key is None:
      raise ValueError('Python refuses the code; no comment silences it.')
    line = problem.getLine()
    scopes = []
    if Inspections.getEntry(key)[1] != 'Python':
      scopes.append(('line', None))
    within = [node for node in ast.walk(tree) if isinstance(
        node, ast.stmt) and cls.findStart(node) <= line <= node.end_lineno]
    narrow = sorted(within, key=lambda node: node.end_lineno
                    - cls.findStart(node))
    if narrow:
      scopes.append(('statement', narrow[0]))
    for scope, kinds in (('function', (ast.FunctionDef,
                                       ast.AsyncFunctionDef)),
                         ('class', (ast.ClassDef,))):
      inner = [node for node in narrow if isinstance(node, kinds)]
      if inner:
        scopes.append((scope, inner[0]))
    scopes.append(('file', None))
    return scopes

  @classmethod
  def createEdit(cls, text: str, tree: ast.Module, problem: Problem,
                 scope: str) -> Edit:
    """
    Gives the edit of whole lines that writes the comment suppressing a
    problem in a scope of 'findScopes': for 'line' '# noqa: CODE' at the
    end of its line, else '# noinspection NAME' above the statement, or
    at the top of the file, each merged into such a comment there. The
    edit is (first, last, lines), lines from 1.

    Raises
    ------

    ValueError
      The problem was found by no inspection, or the scope is not one
      of its own.
    """
    scopes = dict(cls.findScopes(tree, problem))
    if scope not in scopes:
      raise ValueError("A comment for this problem is for one of %s, not "
                       '%r.' % (', '.join(scopes), scope))
    lines = text.split('\n')
    key = problem.getKey()
    if scope == 'line':
      return cls._createNoqa(text, lines, problem.getLine(), key)
    name = Inspections.getSuppressName(key)
    if scope == 'file':
      at = 1
      while at <= len(lines) and at <= 2 and (
          lines[at - 1].startswith('#!') or re.match(
              r'^#.*coding[:=]', lines[at - 1])):
        at += 1
      return cls._createAbove(lines, at, '', name)
    start = cls.findStart(scopes[scope])
    held = lines[start - 1]
    indent = held[:len(held) - len(held.lstrip())]
    return cls._createAbove(lines, start, indent, name)

  @classmethod
  def _createAbove(cls, lines: List[str], at: int, indent: str,
                   name: str) -> Edit:
    """Gives the edit writing '# noinspection NAME' above a line, or
    adding the name to such a comment right above it."""
    if at > 1:
      above = lines[at - 2]
      named = cls.NOINSPECTION.match(above.strip())
      if named is not None and above[:len(above) - len(
          above.lstrip())] == indent:
        names = named.group('names').replace(',', ' ').split()
        if name not in names:
          names.append(name)
        return (at - 1, at - 1, ['%s# noinspection %s' % (
            indent, ','.join(names))])
    held = lines[at - 1] if at <= len(lines) else ''
    return (at, at, ['%s# noinspection %s' % (indent, name), held])

  @classmethod
  def _createNoqa(cls, text: str, lines: List[str], line: int,
                  key: str) -> Edit:
    """Gives the edit ending a line with '# noqa: CODE', or adding the
    code to the '# noqa' it ends with."""
    held = lines[line - 1]
    for at, column, comment in cls._findComments(text):
      if at != line:
        continue
      noqa = cls.NOQA.search(comment)
      if noqa is None:
        continue
      codes = noqa.group('codes')
      if codes is None:
        return (line, line, [held])
      names = codes.replace(',', ' ').split()
      if key not in names:
        names.append(key)
      start = column + noqa.start()
      end = column + noqa.end('codes')
      return (line, line, [held[:start] + '# noqa: ' + ', '.join(names)
                           + held[end:]])
    return (line, line, [held.rstrip() + '  # noqa: %s' % key])
