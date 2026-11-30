"""Problem is one thing wrong in a file, as Cute IDE finds it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class Problem:
  """
  One thing wrong in a file: the line, counted from 1, the column and
  the length in characters, how bad it is and what it is. 'ERROR' is
  code Python refuses, 'WARNING' code that runs but is likely wrong,
  'WEAK' code that does nothing, as an import never used; 'INFO' one
  the profile of inspections wants listed, and not marked in the code.
  An inspection's profile may give its problems any of the four.

  A problem an inspection found has its key, as 'E302' or
  'unusedLocal', by which a comment may suppress it; see
  'Suppressions'. Python's own refusal has none.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  ERROR = 'error'
  WARNING = 'warning'
  WEAK = 'weak'
  INFO = 'info'

  #  Fallback Variables

  #  Private Variables
  __problem_line__ = None
  __problem_column__ = None
  __problem_length__ = None
  __problem_severity__ = None
  __problem_message__ = None
  __problem_key__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getLine(self) -> int:
    """Gives the line, counted from 1."""
    return self.__problem_line__

  def getColumn(self) -> int:
    """Gives the column where it begins, in characters from 0."""
    return self.__problem_column__

  def getLength(self) -> int:
    """Gives how many characters it covers, at least one."""
    return self.__problem_length__

  def getSeverity(self) -> str:
    """Gives 'ERROR', 'WARNING', 'WEAK' or 'INFO'."""
    return self.__problem_severity__

  def getKey(self) -> Optional[str]:
    """Gives the key of the inspection that found it, or None for
    Python's own refusal."""
    return self.__problem_key__

  def getMessage(self) -> str:
    """Gives what is wrong, in a sentence."""
    return self.__problem_message__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __repr__(self) -> str:
    """Says where and what."""
    return 'Problem(%d:%d %s %r)' % (
        self.__problem_line__, self.__problem_column__,
        self.__problem_severity__, self.__problem_message__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, line: int, column: int, length: int, severity: str,
               message: str, key: Optional[str] = None) -> None:
    """A problem at a line and a column, of a length, a severity and a
    message."""
    if severity not in (self.ERROR, self.WARNING, self.WEAK, self.INFO):
      raise ValueError('no severity %r' % (severity,))
    self.__problem_line__ = max(1, int(line))
    self.__problem_column__ = max(0, int(column))
    self.__problem_length__ = max(1, int(length))
    self.__problem_severity__ = severity
    self.__problem_message__ = message
    self.__problem_key__ = key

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
