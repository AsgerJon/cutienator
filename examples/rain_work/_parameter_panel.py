"""ParameterPanel is the panel of parameters of RainWork: a row for each
parameter the lines use, and buttons playing or stopping them all."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QHBoxLayout, QLabel, QPushButton
from cutienator.QtWidgets import QScrollArea, QVBoxLayout, QWidget

from ._parameter_row import ParameterRow
from ._sheet import Sheet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional


class ParameterPanel(QScrollArea):
  """
  The parameters of the sheet, one 'ParameterRow' each, in the order
  the lines first use them. A row is kept while its parameter is used,
  so the field being typed in keeps the keyboard.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The least height of the panel: room for two parameters.
  LEAST_HEIGHT = 190
  EMPTY = ("A name in a line that is no variable and no function, as "
           "'a' in 'y = a*sin(x)', is a parameter: it gets a slider "
           "here, and can play.")

  #  Fallback Variables

  #  Private Variables
  __panel_sheet__ = None
  __panel_rows__ = None
  __row_column__ = None
  __empty_label__ = None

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

  def _getRows(self) -> Dict[str, ParameterRow]:
    """Gives the rows, by the name of their parameter."""
    if self.__panel_rows__ is None:
      self.__panel_rows__ = {}
    return self.__panel_rows__

  def getOrderedRows(self) -> List[ParameterRow]:
    """Gives the rows in the order of the parameters."""
    rows = self._getRows()
    return [rows[p.getName()] for p in self.getSheet().getParameters()
            if p.getName() in rows]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSheet(self, sheet: Sheet) -> None:
    """
    Shows the parameters of a sheet, and is told when they change.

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteSheet(self, change: str) -> None:
    """The sheet changed: the rows follow."""
    if change == 'ranges':
      self._syncRows()
    elif change == 'values':
      for row in self.getOrderedRows():
        row.showValue()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """An empty panel, with the buttons playing and stopping all."""
    super().__init__(parent)
    self.setWidgetResizable(True)
    self.setMinimumHeight(self.LEAST_HEIGHT)
    self.setHorizontalScrollBarPolicy(
        Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    holder = QWidget()
    column = QVBoxLayout(holder)
    column.setContentsMargins(4, 4, 4, 4)
    column.setSpacing(2)
    buttons = QHBoxLayout()
    for text, playing in (('▶ Play All', True),
                          ('■ Stop All', False)):
      button = QPushButton(text)
      button.clicked.connect(
          lambda *_, on=playing: self.getSheet().setAllPlaying(on))
      buttons.addWidget(button)
    column.addLayout(buttons)
    empty = QLabel(self.EMPTY)
    empty.setWordWrap(True)
    column.addWidget(empty)
    column.addStretch(1)
    self.setWidget(holder)
    self.__row_column__, self.__empty_label__ = column, empty

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _syncRows(self) -> None:
    """Makes a row for each parameter that has none, drops the rows of
    parameters no longer used, puts them in order, and shows each."""
    sheet, rows = self.getSheet(), self._getRows()
    names = [p.getName() for p in sheet.getParameters()]
    for name in [name for name in rows if name not in names]:
      row = rows.pop(name)
      self.__row_column__.removeWidget(row)
      row.hide()
      row.deleteLater()
    for name in names:
      if name not in rows:
        rows[name] = ParameterRow(sheet, name)
    column = self.__row_column__
    for index, row in enumerate(self.getOrderedRows()):
      column.removeWidget(row)
      column.insertWidget(index + 1, row)
      row.showRanges()
    self.__empty_label__.setVisible(not names)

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
