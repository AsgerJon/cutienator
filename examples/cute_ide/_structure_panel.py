"""StructurePanel lists the classes and functions of the file shown in
Cute IDE."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QSize

from ..cute_kit import Row, RowList
from ._outline_entry import OutlineEntry

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from cutienator.QtWidgets import QWidget

  from ._code_analysis import CodeAnalysis


class StructurePanel(RowList):
  """
  The outline of the file shown: its classes, their methods, its
  functions and its names, each indented as it is nested, with its
  arguments. A row chosen goes to its line; the row of the entry the
  cursor is in is made current as the cursor moves.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  BADGES = {
      OutlineEntry.CLASS: ('C', 'cyan'),
      OutlineEntry.FUNCTION: ('f', 'blue'),
      OutlineEntry.METHOD: ('m', 'blue'),
      OutlineEntry.VARIABLE: ('v', 'yellow'),
  }

  #  Fallback Variables

  #  Private Variables
  __go_action__ = None
  __shown_analysis__ = None
  __followed_line__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setGoAction(self, action: Callable[[int, int], None]) -> None:
    """Sets the function given the line and the column of an entry
    chosen."""
    self.__go_action__ = action

  def setAnalysis(self, analysis: Optional[CodeAnalysis]) -> None:
    """Shows the outline of what was found of a file, or nothing."""
    if analysis is self.__shown_analysis__:
      return
    self.__shown_analysis__ = analysis
    self.__followed_line__ = None
    if analysis is None:
      self.setEmptyText('No file of Python is shown.')
      self.setRows([])
      return
    if not analysis.isParsed():
      self.setEmptyText('Python does not take the file as it is.')
      return
    rows = [Row(entry.getName(), entry.getDetail(),
                self.BADGES[entry.getKind()], entry, entry.getDepth())
            for entry in analysis.getOutline()]
    self.setEmptyText('Nothing is defined in the file.')
    self.setRows(rows, keep=True)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """An empty outline; a row chosen goes to its line."""
    super().__init__(parent)
    self.setEmptyText('No file of Python is shown.')
    self.setChooseAction(self._go)
    self.setSingleClick(True)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _go(self, row: Row) -> None:
    """Goes to the line of the entry of a row."""
    entry = row.getPayload()
    if self.__go_action__ is not None:
      self.__go_action__(entry.getLine(), entry.getColumn())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def sizeHint(self) -> QSize:
    """As wide as the project panel."""
    return QSize(280, 300)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def follow(self, line: int) -> None:
    """Makes the row of the innermost entry around a line current."""
    if line == self.__followed_line__:
      return
    self.__followed_line__ = line
    best = -1
    for index, row in enumerate(self.getRows()):
      entry = row.getPayload()
      if entry.contains(line):
        best = index
    if best >= 0:
      self.setCurrentIndex(best, tell=False)
