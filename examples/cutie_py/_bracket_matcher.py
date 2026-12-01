"""BracketMatcher finds the bracket that closes or opens the one at the
cursor."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtGui import QTextBlock, QTextDocument

from ._python_lexer import PythonLexer
from ._text_units import TextUnits

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple


class BracketMatcher:
  """
  Finds the partner of the bracket before the cursor, or, if there is
  none, after it: '(' and ')', '[' and ']', '{' and '}'. In Python the
  brackets in strings and comments do not count; which these are is
  known from 'PythonLexer' and the state Qt keeps with each line. It
  looks no further than 'REACH' lines away.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def findPair(cls, document: QTextDocument, position: int,
               python: bool) -> Optional[Tuple[int, int]]:
    """Gives the positions, in Qt's units, of the bracket at a position
    of the cursor and of its partner, or None."""
    block = document.findBlock(position)
    if not block.isValid():
      return None
    text = block.text()
    column = TextUnits.fromUnits(text, position - block.position())
    code = cls._findCode(block, text, python)
    for at in (column - 1, column):
      if 0 <= at < len(text) and code[at] and text[at] in cls.__partners__:
        found = cls._findPartner(block, at, python)
        if found is None:
          return None
        here = block.position() + TextUnits.toUnits(text, at)
        return here, found
    return None

  @classmethod
  def _findPartner(cls, block: QTextBlock, column: int,
                   python: bool) -> Optional[int]:
    """Gives the position of the partner of the bracket at a column of a
    line, or None."""
    bracket = block.text()[column]
    partner = cls.__partners__[bracket]
    ahead = bracket in '([{'
    depth = 0
    for _ in range(cls.REACH):
      text = block.text()
      code = cls._findCode(block, text, python)
      if ahead:
        indexes = range(column, len(text))
      else:
        indexes = range(column if column is not None else len(text) - 1,
                        -1, -1)
      for index in indexes:
        if not code[index]:
          continue
        if text[index] == bracket:
          depth += 1
        elif text[index] == partner:
          depth -= 1
          if not depth:
            return block.position() + TextUnits.toUnits(text, index)
      block = block.next() if ahead else block.previous()
      if not block.isValid():
        return None
      column = 0 if ahead else None
    return None

  @staticmethod
  def _findCode(block: QTextBlock, text: str, python: bool) -> List[bool]:
    """Gives for each character of a line whether it is code, not in a
    string or a comment."""
    code = [True] * len(text)
    if not python:
      return code
    before = block.previous()
    state = before.userState() if before.isValid() else 0
    for start, length, kind in PythonLexer.lex(text, max(0, state))[0]:
      if kind in ('string', 'comment'):
        code[start:start + length] = [False] * length
    return code

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  REACH = 2000

  #  Fallback Variables

  #  Private Variables
  __partners__ = {'(': ')', '[': ']', '{': '}',
                  ')': '(', ']': '[', '}': '{'}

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
