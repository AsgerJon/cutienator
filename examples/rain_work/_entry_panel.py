"""EntryPanel is the panel of lines of RainWork: a row for each line of
the sheet, and a button adding one."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QPushButton, QScrollArea, QVBoxLayout
from cutienator.QtWidgets import QWidget

from ._entry_row import EntryRow
from ._sheet import Sheet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional

  from ._entry import Entry

  EntryAction = Callable[[Optional['Entry']], None]


class EntryPanel(QScrollArea):
  """
  The lines of the sheet, one 'EntryRow' each, which scroll where there
  are many. A row is made for a line once, and kept while the line is,
  so the field being typed in keeps the keyboard; the row of a line
  just added gets it.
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
  __panel_sheet__ = None
  #  The rows, by the id of their line, and in order.
  __panel_rows__ = None
  __row_column__ = None
  __add_button__ = None
  __current_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSheet(self) -> Sheet:
    """
    Gives the sheet shown.

    Raises
    ------

    MissingVariable
      'setSheet' has not been called.
    """
    if self.__panel_sheet__ is None:
      raise MissingVariable(self, '__panel_sheet__', Sheet)
    return self.__panel_sheet__

  def _getRows(self) -> Dict[int, EntryRow]:
    """Gives the rows, by the id of their line."""
    if self.__panel_rows__ is None:
      self.__panel_rows__ = {}
    return self.__panel_rows__

  def getOrderedRows(self) -> List[EntryRow]:
    """Gives the rows in the order of the lines."""
    rows = self._getRows()
    return [rows[id(entry)] for entry in self.getSheet().getEntries()
            if id(entry) in rows]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSheet(self, sheet: Sheet) -> None:
    """
    Shows the lines of a sheet, and is told when they change.

    Raises
    ------

    TypeException
      It is not a 'Sheet'.
    """
    if not isinstance(sheet, Sheet):
      raise TypeException('sheet', sheet, Sheet)
    self.__panel_sheet__ = sheet
    sheet.addListener(self._noteSheet)
    self._syncRows()

  def setCurrentAction(self, action: EntryAction) -> None:
    """Has a function told the line being edited."""
    self.__current_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteSheet(self, change: str) -> None:
    """The sheet changed: the rows follow."""
    if change == 'rows':
      self._syncRows()
    elif change in ('lines', 'values'):
      for row in self.getOrderedRows():
        row.showLook()
        row.showNote()

  def _noteCurrent(self, row: EntryRow) -> None:
    """A row got the keyboard."""
    if self.__current_action__ is not None:
      self.__current_action__(row.getEntry())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """An empty panel, with the button adding a line."""
    super().__init__(parent)
    self.setWidgetResizable(True)
    self.setHorizontalScrollBarPolicy(
        Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    holder = QWidget()
    column = QVBoxLayout(holder)
    column.setContentsMargins(4, 4, 4, 4)
    column.setSpacing(2)
    add = QPushButton('+ Add Line')
    add.clicked.connect(lambda *_: self.getSheet().addEntry())
    column.addWidget(add)
    column.addStretch(1)
    self.setWidget(holder)
    self.__row_column__, self.__add_button__ = column, add

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _syncRows(self) -> None:
    """Makes a row for each line that has none, drops the rows of lines
    gone, and puts them in the order of the lines. The row of a line
    the user added gets the keyboard."""
    sheet, rows = self.getSheet(), self._getRows()
    entries = sheet.getEntries()
    kept = {id(entry) for entry in entries}
    for key in [key for key in rows if key not in kept]:
      row = rows.pop(key)
      self.__row_column__.removeWidget(row)
      row.hide()
      row.deleteLater()
    added = []
    for entry in entries:
      if id(entry) not in rows:
        row = EntryRow(sheet, entry)
        row.setFocusAction(self._noteCurrent)
        row.setStepAction(self._stepFrom)
        rows[id(entry)] = row
        added.append(row)
    column = self.__row_column__
    for index, row in enumerate(self.getOrderedRows()):
      column.removeWidget(row)
      column.insertWidget(index, row)
    if len(added) == 1 and len(entries) > 1:
      added[0].getField().setFocus()

  def _stepFrom(self, row: EntryRow, steps: int) -> None:
    """Gives the keyboard to the row some steps above or below a row."""
    ordered = self.getOrderedRows()
    index = [id(r) for r in ordered].index(id(row)) + steps
    if 0 <= index < len(ordered):
      ordered[index].getField().setFocus()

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
