"""LinesPanel is the panel of the lines of RainWork: the field they are
typed in, and under it a note for each line, what it is or why it
cannot be read."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import html
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QLabel, QVBoxLayout, QWidget

from ..cute_kit import Theme

from ._formula_error import FormulaError
from ._lines_editor import LinesEditor
from ._sheet import Sheet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional

  from ._entry import Entry

  EntryAction = Callable[[Optional['Entry']], None]


class LinesPanel(QWidget):
  """
  The 'LinesEditor', and under it the notes: for each line that is no
  comment and not empty, its number and what it is, as 'Curve y = f(x)'
  with what it found, as the value of an integral; or, in red, why it
  cannot be read, or why its plot could not be drawn.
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
  __panel_editor__ = None
  __notes_label__ = None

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

  def getEditor(self) -> LinesEditor:
    """Gives the field of the lines."""
    return self.__panel_editor__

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
    self.__panel_editor__.setSheet(sheet)
    sheet.addListener(self._noteSheet)
    self.showNotes()

  def setCurrentAction(self, action: EntryAction) -> None:
    """Has a function told the line the cursor is on."""
    self.__panel_editor__.setCurrentAction(action)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteSheet(self, change: str) -> None:
    """The sheet changed: the notes follow."""
    if change in ('rows', 'lines', 'values', 'notes', 'syntax'):
      self.showNotes()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The field, and the notes under it."""
    super().__init__(parent)
    editor = LinesEditor()
    notes = QLabel()
    notes.setWordWrap(True)
    notes.setTextFormat(Qt.TextFormat.RichText)
    notes.setAlignment(Qt.AlignmentFlag.AlignTop
                       | Qt.AlignmentFlag.AlignLeft)
    rows = QVBoxLayout(self)
    rows.setContentsMargins(4, 4, 4, 4)
    rows.addWidget(editor, 1)
    rows.addWidget(notes)
    self.__panel_editor__, self.__notes_label__ = editor, notes

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _describe(self, entry: Entry) -> Optional[str]:
    """Gives the note of a line as rich text, or None where it has
    none."""
    text = entry.getText().strip()
    if not text or text.startswith('#'):
      return None
    error = entry.getError() or entry.getDrawError()
    plot = entry.getPlot()
    if error is None and plot is not None:
      try:
        return html.escape(plot.describe(self.getSheet().getValues()))
      except FormulaError as found:
        error = str(found)
    if error is None:
      return None
    return '<span style="color: %s;">%s</span>' % (
        Theme.getColor('red').name(), html.escape(error))

  def showNotes(self) -> None:
    """Writes the notes anew."""
    rows: List[str] = []
    muted = Theme.getColor('muted').name()
    for number, entry in enumerate(self.getSheet().getEntries(), 1):
      note = self._describe(entry)
      if note is not None:
        rows.append('<tr><td style="color: %s; padding-right: 6px;">'
                    '%d</td><td>%s</td></tr>' % (muted, number, note))
    label = self.__notes_label__
    label.setText('<table>%s</table>' % ''.join(rows) if rows else '')
    label.setVisible(bool(rows))
    label.setStyleSheet('color: %s;' % muted)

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
