"""ColorGutter is the column of dots beside the field of the lines of
RainWork: the color of each line, whether it is shown, and whether it
can be read."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QRectF, Qt
from cutienator.QtGui import QPainter, QPen
from cutienator.QtWidgets import QColorDialog, QWidget

from ..cute_kit import Theme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from cutienator.QtGui import QMouseEvent, QPaintEvent

  from ._entry import Entry
  from ._lines_editor import LinesEditor


class ColorGutter(QWidget):
  """
  A dot beside each line of the field that draws a plot: filled in its
  color where it is shown, a ring where it is hidden, and a red '!'
  where the line cannot be read. A click on a dot shows or hides the
  plot; a click of the right button asks for another color with Qt's
  'QColorDialog.getColor'. Empty lines and comments have no dot.

  The field draws the gutter again when it scrolls or changes, through
  its signal 'updateRequest'; see 'LinesEditor'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The width of the gutter, and the side of a dot, in pixels.
  WIDTH = 24
  SIDE = 12.0

  #  Fallback Variables

  #  Private Variables
  __gutter_editor__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findEntry(self, down: float) -> Optional[Entry]:
    """Gives the line beside a pixel down the gutter, or None."""
    editor = self.__gutter_editor__
    for number, top, height in editor.findVisibleLines():
      if top <= down < top + height:
        entries = editor.getSheet().getEntries()
        return entries[number] if number < len(entries) else None
    return None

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

  def __init__(self, editor: LinesEditor) -> None:
    """The gutter of a field, a child of it."""
    super().__init__(editor)
    self.__gutter_editor__ = editor
    self.setCursor(Qt.CursorShape.PointingHandCursor)
    self.setToolTip('Click: show or hide.  Right-click: color.')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def hasDot(entry: Entry) -> bool:
    """Tells whether a line has a dot: where it draws a plot, or cannot
    be read."""
    return entry.getPlot() is not None or entry.getError() is not None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws a dot beside each line that has one."""
    editor = self.__gutter_editor__
    painter = QPainter(self)
    painter.fillRect(QRectF(0.0, 0.0, float(self.width()),
                            float(self.height())),
                     Theme.getColor('alternate'))
    if editor.getSheet() is None:
      painter.end()
      return
    entries = editor.getSheet().getEntries()
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    side = self.SIDE
    for number, top, height in editor.findVisibleLines():
      if number >= len(entries) or not self.hasDot(entries[number]):
        continue
      entry = entries[number]
      room = QRectF((self.WIDTH - side) / 2.0,
                    top + (height - side) / 2.0, side, side)
      if entry.getError() is not None:
        red = Theme.getColor('red')
        painter.setPen(QPen(red, 1.6))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawEllipse(room)
        painter.drawText(room, Qt.AlignmentFlag.AlignCenter, '!')
        continue
      color = entry.getColor()
      painter.setPen(QPen(color, 2.0))
      painter.setBrush(color if entry.isShown() else (
          Qt.BrushStyle.NoBrush))
      painter.drawEllipse(room)
    painter.end()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Shows or hides the plot of the line clicked, or asks for its
    color."""
    entry = self._findEntry(event.position().y())
    if entry is None or entry.getPlot() is None:
      return
    sheet = self.__gutter_editor__.getSheet()
    button = event.button()
    if button == Qt.MouseButton.LeftButton:
      sheet.setEntryShown(entry, not entry.isShown())
    elif button == Qt.MouseButton.RightButton:
      chosen = QColorDialog.getColor(entry.getColor(), self,
                                     'Color of the line')
      if chosen.isValid():
        sheet.setEntryColor(entry, chosen.red(), chosen.green(),
                            chosen.blue())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
