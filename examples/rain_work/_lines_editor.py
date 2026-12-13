"""LinesEditor is the field the lines of RainWork are typed in: one field
of many lines, each line of text one plot."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from cutienator.QtCore import QRect, QSize
from cutienator.QtGui import QFont
from cutienator.QtWidgets import QPlainTextEdit

from ._color_gutter import ColorGutter
from ._sheet import Sheet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional, Tuple

  from cutienator.QtGui import QResizeEvent
  from cutienator.QtWidgets import QWidget

  from ._entry import Entry

  EntryAction = Callable[[Optional['Entry']], None]


class LinesEditor(QPlainTextEdit):
  """
  The lines of a sheet as one field of text, a line of text a line of
  the sheet: an empty line draws nothing, and a line starting with '#'
  is a comment. Lines do not wrap, so each line of text is one row,
  beside its dot in the 'ColorGutter'.

  What reaches the sheet
  ----------------------

  Qt's signals carry it: 'textChanged' hands every line of the text to
  'Sheet.setLines', which keeps the color, look and seeds of each line
  whose text stayed; 'cursorPositionChanged' tells the function of
  'setCurrentAction' the line the cursor is on, whose direction field a
  click on the plane gives a seed, and whose look the panel 'Look'
  shows; 'updateRequest' draws the gutter again as the field scrolls.

  Where the sheet changes from elsewhere, as opening a file, the field
  shows its lines anew.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  HINT = ('One line a plot:\n'
          'y = sin(x)\n'
          'x**2 + y**2 = 4\n'
          'z = zeta(s)\n'
          '# a comment')

  #  Fallback Variables

  #  Private Variables
  __editor_sheet__ = None
  __editor_gutter__ = None
  __current_action__ = None
  #  Whether the text is being set from the sheet, so 'textChanged'
  #  hands nothing back.
  __editor_syncing__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSheet(self) -> Optional[Sheet]:
    """Gives the sheet shown, or None before 'setSheet'."""
    return self.__editor_sheet__

  def getCurrentIndex(self) -> int:
    """Gives the number of the line the cursor is on, from 0."""
    return self.textCursor().blockNumber()

  def getCurrentEntry(self) -> Optional[Entry]:
    """Gives the line of the sheet the cursor is on, or None."""
    entries = self.__editor_sheet__.getEntries()
    index = self.getCurrentIndex()
    return entries[index] if 0 <= index < len(entries) else None

  def getTexts(self) -> List[str]:
    """Gives the lines of the text."""
    return self.toPlainText().split('\n')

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
    self.__editor_sheet__ = sheet
    sheet.addListener(self._noteSheet)
    self._showSheet()

  def setCurrentAction(self, action: EntryAction) -> None:
    """Has a function told the line the cursor is on."""
    self.__current_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteSheet(self, change: str) -> None:
    """The sheet changed: the field shows its lines where they are
    others than typed, and the gutter follows."""
    if change in ('rows', 'syntax'):
      self._showSheet()
    self.__editor_gutter__.update()

  def _noteText(self) -> None:
    """The text changed: the sheet gets its lines."""
    if self.__editor_syncing__ or self.__editor_sheet__ is None:
      return
    self.__editor_sheet__.setLines(self.getTexts())
    self._noteCursor()

  def _noteCursor(self) -> None:
    """The cursor moved: the function of 'setCurrentAction' is told the
    line it is on."""
    if self.__current_action__ is not None and (
        self.__editor_sheet__ is not None):
      self.__current_action__(self.getCurrentEntry())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """An empty field, in a font of even width, with its gutter."""
    super().__init__(parent)
    font = QFont('monospace')
    font.setStyleHint(QFont.StyleHint.Monospace)
    self.setFont(font)
    self.setPlaceholderText(self.HINT)
    self.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
    gutter = ColorGutter(self)
    self.__editor_gutter__ = gutter
    self.setViewportMargins(ColorGutter.WIDTH, 0, 0, 0)
    self.textChanged.connect(self._noteText)
    self.cursorPositionChanged.connect(self._noteCursor)
    self.updateRequest.connect(lambda *_: gutter.update())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _showSheet(self) -> None:
    """Shows the lines of the sheet, where they are others than the
    text, keeping the line of the cursor where it can."""
    texts = [entry.getText() for entry in self.__editor_sheet__
             .getEntries()]
    if texts == self.getTexts():
      return
    line = self.getCurrentIndex()
    self.__editor_syncing__ = True
    try:
      self.setPlainText('\n'.join(texts))
    finally:
      self.__editor_syncing__ = False
    block = self.document().findBlockByNumber(min(line, len(texts) - 1))
    if block.isValid():
      cursor = self.textCursor()
      cursor.setPosition(block.position())
      self.setTextCursor(cursor)
    self._noteCursor()

  def findVisibleLines(self) -> List[Tuple[int, float, float]]:
    """Gives the lines seen, each its number from 0, and the top and
    the height of its row in the field."""
    found = []
    block = self.firstVisibleBlock()
    if not block.isValid():
      return found
    top = self.blockBoundingGeometry(block).translated(
        self.contentOffset()).top()
    bottom = float(self.viewport().height())
    while block.isValid() and top <= bottom:
      height = self.blockBoundingRect(block).height()
      found.append((block.blockNumber(), top, height))
      top += height
      block = block.next()
    return found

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
    """A field would like room for some eight lines."""
    return QSize(400, 180)

  def resizeEvent(self, event: QResizeEvent) -> None:
    """Keeps the gutter at the left of the field, as high as it."""
    super().resizeEvent(event)
    room = self.contentsRect()
    self.__editor_gutter__.setGeometry(QRect(
        room.left(), room.top(), ColorGutter.WIDTH, room.height()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
