"""EntryRow is one line of the panel of lines of RainWork: its dot of
color, its field, a button removing it, and the note under it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from cutienator.QtWidgets import QHBoxLayout, QLabel, QPushButton
from cutienator.QtWidgets import QVBoxLayout, QWidget

from ..cute_kit import Theme

from ._entry import Entry
from ._formula_error import FormulaError
from ._formula_field import FormulaField
from ._sheet import Sheet
from ._swatch import Swatch

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from cutienator.QtGui import QColor

  RowAction = Callable[['EntryRow'], None]


class EntryRow(QWidget):
  """
  The row of a line. What the user types reaches the sheet through Qt's
  signals: 'textChanged' of the field sets the text of the line,
  'returnPressed' adds a line below, and 'clicked' of the button
  removes it.

  The note
  --------

  Under the field, the kind of plot the line is, as 'Curve y = f(x)',
  with what it found, as the value of an integral; or, in red, why the
  line cannot be read. 'showNote' writes it anew, as after the values
  changed.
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
  __row_sheet__ = None
  __row_entry__ = None
  __row_swatch__ = None
  __row_field__ = None
  __row_note__ = None
  __row_remove__ = None
  __focus_action__ = None
  __step_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getEntry(self) -> Entry:
    """Gives the line of the row."""
    return self.__row_entry__

  def getField(self) -> FormulaField:
    """Gives the field of the row."""
    return self.__row_field__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setFocusAction(self, action: RowAction) -> None:
    """Has a function told when the field of the row gets the
    keyboard."""
    self.__focus_action__ = action

  def setStepAction(self, action: Callable[[EntryRow, int], None]) -> None:
    """Has a function told of the arrow keys: the row and -1 for up, 1
    for down."""
    self.__step_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteText(self, text: str) -> None:
    """The text of the field changed: the line follows it."""
    self.__row_sheet__.setEntryText(self.__row_entry__, text)
    self.showNote()

  def _noteFocus(self) -> None:
    """The field got the keyboard."""
    if self.__focus_action__ is not None:
      self.__focus_action__(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, sheet: Sheet, entry: Entry,
               parent: Optional[QWidget] = None) -> None:
    """
    The row of a line of a sheet.

    Raises
    ------

    TypeException
      The sheet is not a 'Sheet', or the line not an 'Entry'.
    """
    if not isinstance(sheet, Sheet):
      raise TypeException('sheet', sheet, Sheet)
    if not isinstance(entry, Entry):
      raise TypeException('entry', entry, Entry)
    super().__init__(parent)
    self.__row_sheet__, self.__row_entry__ = sheet, entry
    swatch = Swatch()
    swatch.setToggleAction(
        lambda: sheet.setEntryShown(entry, not entry.isShown()))
    swatch.setColorAction(self._chooseColor)
    field = FormulaField()
    field.setText(entry.getText())
    field.setFocusAction(self._noteFocus)
    field.setStepActions(lambda: self._step(-1), lambda: self._step(1))
    field.textChanged.connect(self._noteText)
    field.returnPressed.connect(lambda: sheet.addEntry('', entry))
    remove = QPushButton('×')
    remove.setFixedWidth(26)
    remove.setToolTip('Remove the line')
    remove.clicked.connect(lambda *_: sheet.removeEntry(entry))
    note = QLabel()
    note.setWordWrap(True)
    top = QHBoxLayout()
    top.setContentsMargins(0, 0, 0, 0)
    top.addWidget(swatch)
    top.addWidget(field, 1)
    top.addWidget(remove)
    rows = QVBoxLayout(self)
    rows.setContentsMargins(4, 4, 4, 4)
    rows.setSpacing(2)
    rows.addLayout(top)
    rows.addWidget(note)
    self.__row_swatch__, self.__row_field__ = swatch, field
    self.__row_note__, self.__row_remove__ = note, remove
    self.showLook()
    self.showNote()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _chooseColor(self, color: QColor) -> None:
    """Gives the line a color."""
    self.__row_sheet__.setEntryColor(self.__row_entry__, color.red(),
                                     color.green(), color.blue())

  def _step(self, steps: int) -> None:
    """Tells the function of 'setStepAction' of an arrow key."""
    if self.__step_action__ is not None:
      self.__step_action__(self, steps)

  def showLook(self) -> None:
    """Shows the color of the line, and whether it is shown."""
    entry = self.__row_entry__
    self.__row_swatch__.setLook(entry.getColor(), entry.isShown())

  def showNote(self) -> None:
    """Writes the note under the field anew."""
    entry, note = self.__row_entry__, self.__row_note__
    error, plot = entry.getError(), entry.getPlot()
    if error is not None:
      text, color = error, Theme.getColor('red')
    elif plot is None:
      text, color = '', Theme.getColor('muted')
    else:
      try:
        text = plot.describe(self.__row_sheet__.getValues())
        color = Theme.getColor('muted')
      except FormulaError as found:
        text, color = str(found), Theme.getColor('red')
    note.setText(text)
    note.setVisible(bool(text))
    note.setStyleSheet('color: %s; padding-left: 28px;' % color.name())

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
