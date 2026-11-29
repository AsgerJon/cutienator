"""CompletionSource gives the names Cute IDE offers to finish the word at
the cursor."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import inspect
import re
import sys
from typing import TYPE_CHECKING

from ._fuzzy_match import FuzzyMatch
from ._python_lexer import PythonLexer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional, Tuple

  from ._code_analysis import CodeAnalysis

  Candidate = Tuple[str, str, str]


class CompletionSource:
  """
  The names offered to finish the word at the cursor, each a name, a
  kind and a detail, as the arguments of a function:

  - After 'self.' or 'cls.': the methods and attributes of the class
    around the cursor, those 'self' is given too.
  - After the name of a module imported, or of a class in one: its
    members, read from the module itself. Only modules already imported
    by Cute IDE and modules of Python's own library are opened for this,
    as importing runs the code of a module; others give the words that
    follow that name in the file.
  - Anywhere else: the names the file gives values to, the builtins,
    the keywords, and the other words of the file.

  'filter' then orders them for what is typed: names beginning with it
  in its case first, then in any case, then names it matches as the
  pickers do; see 'FuzzyMatch'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findPrefix(line: str, column: int) -> Tuple[int, str, Optional[str]]:
    """Gives, for a cursor at a column of a line, where the word being
    typed begins, the part of it typed, and the dotted name before it,
    as 'os.path', or '' after a dot behind something else than a name,
    or None when no dot is before it."""
    before = line[:column]
    word = re.search(r'[^\W\d]\w*$|$', before).group()
    start = column - len(word)
    if not before[:start].endswith('.'):
      return start, word, None
    owner = re.search(r'(?:[^\W\d]\w*\.)*[^\W\d]\w*\.$', before[:start])
    if owner is None:
      return start, word, ''
    return start, word, owner.group()[:-1]

  @classmethod
  def filter(cls, candidates: List[Candidate], typed: str
             ) -> List[Candidate]:
    """Gives the candidates that match what is typed, the best first, no
    more than 'LIMIT'."""
    ranked = []
    lowered = typed.lower()
    for candidate in candidates:
      name = candidate[0]
      if name.startswith('_') and not typed.startswith('_'):
        hidden = 1
      else:
        hidden = 0
      if not typed or name.startswith(typed):
        group, points = 0, 0.0
      elif name.lower().startswith(lowered):
        group, points = 1, 0.0
      else:
        scored = FuzzyMatch.score(typed, name)
        if scored is None:
          continue
        group, points = 2, -scored[0]
      rank = cls.__kind_ranks__.get(candidate[1], 1)
      ranked.append(((hidden, group, rank, points, len(name), name),
                     candidate))
    ranked.sort(key=lambda pair: pair[0])
    return [candidate for _, candidate in ranked[:cls.LIMIT]]

  @classmethod
  def complete(cls, analysis: Optional[CodeAnalysis], text: str,
               owner: Optional[str], line: int) -> List[Candidate]:
    """Gives every candidate for a word after a dotted name, or after
    nothing, at a line of a text, from what is known of the text."""
    if owner is None:
      return cls._findPlain(analysis, text)
    if owner in ('self', 'cls') and analysis is not None:
      named = analysis.getClassAt(line)
      if named is not None:
        members = analysis.getClassMembers(named)
        return [(name, kind, '') for name, kind in sorted(members.items())]
    found = cls._findObject(owner, analysis) if owner else None
    if found is not None:
      return cls._describeMembers(found)
    if not owner:
      return []
    words = set(re.findall(r'\b%s\.([^\W\d]\w*)' % re.escape(owner), text))
    return [(word, 'attribute', '') for word in sorted(words)]

  @classmethod
  def _findPlain(cls, analysis: Optional[CodeAnalysis], text: str
                 ) -> List[Candidate]:
    """Gives the names of the file, the builtins, the keywords and the
    words of the file."""
    found = {}
    if analysis is not None:
      details = {e.getName(): e.getDetail() for e in analysis.getOutline()}
      for name, kind in analysis.getNames().items():
        found[name] = (name, kind, details.get(name, ''))
    for name in PythonLexer.BUILTINS:
      found.setdefault(name, (name, 'builtin', ''))
    for word in PythonLexer.KEYWORDS + ('True', 'False', 'None'):
      found.setdefault(word, (word, 'keyword', ''))
    for word in set(re.findall(r'[^\W\d]\w{2,}', text)):
      found.setdefault(word, (word, 'word', ''))
    return list(found.values())

  @classmethod
  def _findObject(cls, owner: str, analysis: Optional[CodeAnalysis]
                  ) -> Optional[Any]:
    """Gives the module, or the object in a module, a dotted name stands
    for, when it may be opened; see the class."""
    head, _, rest = owner.partition('.')
    imports = analysis.getImports() if analysis is not None else {}
    if head in imports:
      module, name, level = imports[head]
      if level:
        return None
      dotted = '%s.%s' % (module, name) if name else module
      if rest:
        dotted = '%s.%s' % (dotted, rest)
    else:
      dotted = owner
    if dotted in sys.modules:
      return sys.modules[dotted]
    top = dotted.split('.')[0]
    if top not in sys.modules and not cls._isLibrary(top):
      return None
    try:
      return importlib.import_module(dotted)
    except ImportError:
      pass
    parent, _, last = dotted.rpartition('.')
    if not parent:
      return None
    try:
      return getattr(importlib.import_module(parent), last, None)
    except ImportError:
      return None

  @classmethod
  def _isLibrary(cls, name: str) -> bool:
    """Tells whether a module is of Python's own library, and safe to
    import: 'antigravity' opens a browser and 'this' prints."""
    if name in ('antigravity', 'this', 'idlelib', 'turtledemo'):
      return False
    names = getattr(sys, 'stdlib_module_names', None)
    if names is not None:
      return name in names
    return name in sys.builtin_module_names

  @classmethod
  def _describeMembers(cls, found: Any) -> List[Candidate]:
    """Gives the members of a module or a class, with their kinds and
    the arguments of those that are called."""
    known = cls.__described__.get(id(found))
    if known is not None and known[0] is found:
      return known[1]
    members = []
    for name in dir(found):
      try:
        value = getattr(found, name)
      except AttributeError:
        continue
      if inspect.ismodule(value):
        kind, detail = 'module', ''
      elif inspect.isclass(value):
        kind, detail = 'class', cls._describeCall(value)
      elif callable(value):
        kind, detail = 'function', cls._describeCall(value)
      else:
        kind, detail = 'variable', type(value).__name__
      members.append((name, kind, detail))
    cls.__described__[id(found)] = (found, members)
    return members

  @staticmethod
  def _describeCall(value: Any) -> str:
    """Gives the arguments of something called, or nothing when Python
    cannot say them, as for many builtins."""
    try:
      text = str(inspect.signature(value))
    except (TypeError, ValueError):
      return ''
    return text if len(text) <= 60 else text[:57] + '...'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  LIMIT = 200

  #  Fallback Variables

  #  Private Variables
  __kind_ranks__ = {
      'parameter': 0, 'variable': 0, 'function': 0, 'class': 0,
      'module': 0, 'attribute': 0, 'method': 0, 'builtin': 1,
      'keyword': 1, 'word': 2,
  }
  #  The members of each module or class described, by its id.
  __described__ = {}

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
