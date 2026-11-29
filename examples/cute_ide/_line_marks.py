"""LineMarks are lines marked in the text of an editor of Cute IDE, as
breakpoints or bookmarks, that stay with their lines as the text is
edited."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtGui import QTextCursor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterable, List

  from cutienator.QtGui import QTextDocument


class LineMarks:
  """
  Lines marked in a document, each by a 'QTextCursor' at the start of
  its line, which Qt moves as text is put in or taken out before it: a
  line pushed down by a new line above keeps its mark, and so does a
  line typed into at its start. Two marks on one line, as when the line
  between them is taken out, become one.

  The lines are counted from 0, as the blocks of the document are.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __marks_document__ = None
  __marks_cursors__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getLines(self) -> List[int]:
    """Gives the lines marked, from 0, in order; a second mark on a line
    is dropped."""
    seen, kept = set(), []
    for cursor in self.__marks_cursors__:
      line = cursor.blockNumber()
      if line in seen:
        continue
      seen.add(line)
      kept.append(cursor)
    self.__marks_cursors__ = kept
    return sorted(seen)

  def hasLine(self, line: int) -> bool:
    """Tells whether a line, from 0, is marked."""
    return line in self.getLines()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setLines(self, lines: Iterable[int]) -> None:
    """Marks the lines given, from 0, and no others; lines past the end
    are left out."""
    self.__marks_cursors__ = []
    for line in lines:
      self.addLine(line)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __len__(self) -> int:
    """Gives how many lines are marked."""
    return len(self.getLines())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, document: QTextDocument) -> None:
    """No lines marked yet in a document."""
    self.__marks_document__ = document
    self.__marks_cursors__ = []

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

  def addLine(self, line: int) -> bool:
    """Marks a line, from 0; tells whether it is a line of the
    document."""
    block = self.__marks_document__.findBlockByNumber(int(line))
    if not block.isValid() or self.hasLine(block.blockNumber()):
      return block.isValid()
    cursor = QTextCursor(self.__marks_document__)
    cursor.setPosition(block.position())
    self.__marks_cursors__.append(cursor)
    return True

  def removeLine(self, line: int) -> None:
    """Takes the mark off a line, from 0."""
    self.__marks_cursors__ = [cursor for cursor in self.__marks_cursors__
                              if cursor.blockNumber() != line]

  def toggleLine(self, line: int) -> bool:
    """Marks a line, from 0, or takes its mark off; tells whether it is
    marked now."""
    if self.hasLine(line):
      self.removeLine(line)
      return False
    return self.addLine(line)

  def clear(self) -> None:
    """Takes every mark off."""
    self.__marks_cursors__ = []
