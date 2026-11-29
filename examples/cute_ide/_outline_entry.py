"""OutlineEntry is one class, function or name of the outline of a file
of Python."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  pass


class OutlineEntry:
  """
  One entry of the outline of a file: a class, a function, a method of a
  class, or a name given a value at the top of the module. It has the
  lines it spans, counted from 1, how deep it is nested, and a detail:
  the arguments of a function, or the bases of a class.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  CLASS = 'class'
  FUNCTION = 'function'
  METHOD = 'method'
  VARIABLE = 'variable'

  #  Fallback Variables

  #  Private Variables
  __entry_kind__ = None
  __entry_name__ = None
  __entry_line__ = None
  __entry_end__ = None
  __entry_column__ = None
  __entry_depth__ = None
  __entry_detail__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKind(self) -> str:
    """Gives 'CLASS', 'FUNCTION', 'METHOD' or 'VARIABLE'."""
    return self.__entry_kind__

  def getName(self) -> str:
    """Gives the name."""
    return self.__entry_name__

  def getLine(self) -> int:
    """Gives the line of the name."""
    return self.__entry_line__

  def getEnd(self) -> int:
    """Gives the last line of the body."""
    return self.__entry_end__

  def getColumn(self) -> int:
    """Gives the column of the name, in characters."""
    return self.__entry_column__

  def getDepth(self) -> int:
    """Gives how deep it is nested: 0 at the top of the module."""
    return self.__entry_depth__

  def getDetail(self) -> str:
    """Gives the arguments of a function or the bases of a class."""
    return self.__entry_detail__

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
    """Says what and where."""
    return 'OutlineEntry(%s %s%s, %d-%d)' % (
        self.__entry_kind__, self.__entry_name__, self.__entry_detail__,
        self.__entry_line__, self.__entry_end__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, kind: str, name: str, line: int, end: int,
               column: int, depth: int, detail: str = '') -> None:
    """An entry of a kind and a name, at lines, a column and a depth."""
    self.__entry_kind__ = kind
    self.__entry_name__ = name
    self.__entry_line__ = line
    self.__entry_end__ = max(line, end)
    self.__entry_column__ = column
    self.__entry_depth__ = depth
    self.__entry_detail__ = detail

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

  def contains(self, line: int) -> bool:
    """Tells whether a line is in it."""
    return self.__entry_line__ <= line <= self.__entry_end__
