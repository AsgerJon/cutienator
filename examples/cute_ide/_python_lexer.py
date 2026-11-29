"""PythonLexer splits a line of Python into the spans the editor of Cute
IDE colors."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import builtins
import keyword
import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Tuple

  Span = Tuple[int, int, str]


class PythonLexer:
  """
  Splits one line of Python at a time into spans, each a start, a length
  and a kind, for 'PythonHighlighter'. A string of three quotes may go on
  over several lines, so the state a line ends in tells the next line
  whether it begins inside one: 0 outside, 1 inside three single quotes,
  2 inside three double quotes.

  The kinds are 'keyword', 'constant' (True, False, None), 'builtin',
  'self' (self and cls), 'string', 'comment', 'number', 'decorator',
  'definition' (the name after 'def' or 'class') and 'magic' (a name
  with two underscores at each end). Other text has no span.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findClose(text: str, start: int, quote: str) -> int:
    """Gives where the string closed by a quote ends, after the quote, or
    -1 if it does not end on the line. A quote after an odd number of
    backslashes does not close it."""
    index = start
    while True:
      found = text.find(quote, index)
      if found < 0:
        return -1
      slashes = 0
      while found - slashes > start and text[found - slashes - 1] == '\\':
        slashes += 1
      if not slashes % 2:
        return found + len(quote)
      index = found + 1

  @classmethod
  def lex(cls, text: str, state: int = 0) -> Tuple[List[Span], int]:
    """Gives the spans of a line, and the state it ends in, from the
    state the line before ended in."""
    spans = []
    index = 0
    if state in (1, 2):
      quote = cls.__state_quotes__[state]
      end = cls.findClose(text, 0, quote)
      if end < 0:
        return [(0, len(text), 'string')], state
      spans.append((0, end, 'string'))
      index = end
    named = False
    pattern = cls.__token_pattern__
    while True:
      match = pattern.search(text, index)
      if match is None:
        return spans, 0
      kind, (start, end) = match.lastgroup, match.span()
      if kind == 'comment':
        spans.append((start, len(text) - start, 'comment'))
        return spans, 0
      if kind == 'string':
        quote = match.group('quote')
        close = cls.findClose(text, end, quote)
        if close < 0 and len(quote) == 3:
          spans.append((start, len(text) - start, 'string'))
          return spans, 1 if quote == "'''" else 2
        if close < 0:
          close = len(text)
        spans.append((start, close - start, 'string'))
        index, named = close, False
        continue
      index = end
      if kind != 'name':
        spans.append((start, end - start, kind))
        continue
      word = match.group()
      if named:
        spans.append((start, end - start, 'definition'))
        named = False
        continue
      found = cls.__word_kinds__.get(word)
      if found is None and word[:2] == '__' == word[-2:] and len(word) > 4:
        found = 'magic'
      if found is not None:
        spans.append((start, end - start, found))
      named = word in ('def', 'class')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  KEYWORDS = tuple(word for word in keyword.kwlist
                   if word not in ('True', 'False', 'None'))
  BUILTINS = tuple(name for name in dir(builtins)
                   if not name.startswith('_'))

  #  Fallback Variables

  #  Private Variables
  __state_quotes__ = {1: "'''", 2: '"""'}
  __word_kinds__ = {
      **{name: 'builtin' for name in BUILTINS},
      **{word: 'keyword' for word in KEYWORDS},
      'True': 'constant', 'False': 'constant', 'None': 'constant',
      'self': 'self', 'cls': 'self',
  }
  __token_pattern__ = re.compile(r"""
      (?P<comment>\#)
    | (?P<string>[rRbBuUfFtT]{0,2}(?P<quote>'''|\"\"\"|'|\"))
    | (?P<number>(?<![\w.])(?:0[xX][0-9a-fA-F_]+|0[oO][0-7_]+|0[bB][01_]+
        |\d[\d_]*(?:\.[\d_]*)?(?:[eE][+-]?\d+)?[jJ]?
        |\.\d[\d_]*(?:[eE][+-]?\d+)?[jJ]?))
    | (?P<decorator>^\s*@[\w.]+)
    | (?P<name>[^\W\d]\w*)
  """, re.VERBOSE)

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
