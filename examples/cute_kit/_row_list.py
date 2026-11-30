"""RowList is a list of rows that draws itself, for the panels and the
pickers of the examples."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QPointF, QRectF, QSize, Qt
from cutienator.QtGui import QFont, QFontMetricsF, QPainter, QPen
from cutienator.QtWidgets import QAbstractScrollArea, QFrame, QWidget

from ._theme import Theme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional

  from cutienator.QtGui import QKeyEvent, QMouseEvent, QPaintEvent
  from cutienator.QtGui import QResizeEvent

  from ._row import Row

  RowAction = Callable[[Row], None]


class RowList(QAbstractScrollArea):
  """
  A list of 'Row's, drawn by itself on the viewport of a scroll area,
  so a list of many thousands of rows costs only the rows seen. One row
  is current; a click makes it so, and the keys Up, Down, Page Up, Page
  Down, Home and End move it. A double click or Return chooses it: the
  function of choosing is given the row. With 'setSingleClick' a click
  chooses at once, as in a picker. A row with a check box: a click on
  the box, or Space, gives the row to the function of checking, which
  shows the rows anew as it decides; the list changes nothing itself.

  Nothing reaches Python by signals: the widget is told by its own
  functions Qt calls, 'paintEvent', 'mousePressEvent' and the others.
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
  __list_rows__ = None
  __current_index__ = -1
  __choose_action__ = None
  __current_action__ = None
  __empty_text__ = ''
  __single_click__ = False
  __check_action__ = None
  #  The size of a check box, and the room it takes before the text.
  __check_size__ = 14
  __check_room__ = 22

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getRows(self) -> List[Row]:
    """Gives the rows."""
    if self.__list_rows__ is None:
      self.__list_rows__ = []
    return self.__list_rows__

  def getCurrentIndex(self) -> int:
    """Gives the index of the current row, or -1."""
    return self.__current_index__

  def getCurrent(self) -> Optional[Row]:
    """Gives the current row, or None."""
    rows, index = self.getRows(), self.__current_index__
    return rows[index] if 0 <= index < len(rows) else None

  def getRowHeight(self) -> int:
    """Gives how high a row is, from the font."""
    return int(QFontMetricsF(self.font()).height()) + 8

  def _findIndex(self, down: float) -> int:
    """Gives the index of the row at a height of the viewport, or -1."""
    index = int((down + self.verticalScrollBar().value())
                // self.getRowHeight())
    return index if 0 <= index < len(self.getRows()) else -1

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setRows(self, rows: List[Row], keep: bool = False) -> None:
    """Shows rows: the first current, or the same index when kept."""
    self.__list_rows__ = list(rows)
    index = self.__current_index__ if keep else 0
    self.__current_index__ = min(index, len(rows) - 1) if rows else -1
    if not keep:
      self.verticalScrollBar().setValue(0)
    self._layoutBar()
    self.viewport().update()

  def setCurrentIndex(self, index: int, tell: bool = True) -> None:
    """Makes a row current, shows it, and tells the function of the
    current row unless told not to."""
    rows = self.getRows()
    if not rows:
      return
    index = max(0, min(len(rows) - 1, index))
    changed = index != self.__current_index__
    self.__current_index__ = index
    self.ensureVisible(index)
    self.viewport().update()
    if changed and tell and self.__current_action__ is not None:
      self.__current_action__(rows[index])

  def setChooseAction(self, action: RowAction) -> None:
    """Sets the function a row chosen is given."""
    self.__choose_action__ = action

  def setCurrentAction(self, action: RowAction) -> None:
    """Sets the function told the row that becomes current."""
    self.__current_action__ = action

  def setCheckAction(self, action: RowAction) -> None:
    """Sets the function a row is given when its check box is clicked
    or Space is pressed on it."""
    self.__check_action__ = action

  def setEmptyText(self, text: str) -> None:
    """Sets the text shown when there are no rows."""
    self.__empty_text__ = text
    self.viewport().update()

  def setSingleClick(self, single: bool) -> None:
    """Sets whether one click chooses a row."""
    self.__single_click__ = bool(single)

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
    """An empty list."""
    super().__init__(parent)
    self.setFrameShape(QFrame.Shape.NoFrame)
    self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _layoutBar(self) -> None:
    """Sets the range of the scroll bar from the rows and the height."""
    height, page = self.getRowHeight(), self.viewport().height()
    bar = self.verticalScrollBar()
    bar.setRange(0, max(0, len(self.getRows()) * height - page))
    bar.setPageStep(max(1, page))
    bar.setSingleStep(height)

  def _drawCheck(self, painter: QPainter, check: Any, left: float,
                 top: float, height: float) -> None:
    """Draws a check box: filled and checked, filled with a dash for
    'partial', or empty."""
    size = self.__check_size__
    box = QRectF(left, top + (height - size) / 2, size, size)
    painter.setPen(Theme.getColor('muted'))
    painter.setBrush(Theme.getColor('highlight') if check else
                     Theme.getColor('base'))
    painter.drawRoundedRect(box, 3, 3)
    if not check:
      return
    pen = QPen(Theme.getColor('bright'))
    pen.setWidthF(2.0)
    painter.setPen(pen)
    middle = box.center().y()
    if check == 'partial':
      painter.drawLine(QPointF(box.left() + 3, middle),
                       QPointF(box.right() - 3, middle))
      return
    painter.drawLine(QPointF(box.left() + 3, middle),
                     QPointF(box.left() + size * 0.42, box.bottom() - 3.5))
    painter.drawLine(QPointF(box.left() + size * 0.42, box.bottom() - 3.5),
                     QPointF(box.right() - 3, box.top() + 3.5))

  def _isOnCheck(self, row: Row, x: float) -> bool:
    """Tells whether a point of a row lies on its check box."""
    if row.getCheck() is None:
      return False
    left = 8.0 + 16.0 * row.getIndent()
    return left - 2 <= x <= left + self.__check_size__ + 4

  def _drawText(self, painter: QPainter, row: Row, left: float,
                base: float, room: float) -> float:
    """Draws the text of a row from a point, its matched letters bold,
    and gives where it ends."""
    plain = QFont(self.font())
    plain.setBold(row.isBold())
    strong = QFont(self.font())
    strong.setBold(True)
    metrics = (QFontMetricsF(plain), QFontMetricsF(strong))
    text, places = row.getText(), row.getPlaces()
    color = row.getColor() or 'text'
    if not places:
      painter.setFont(plain)
      painter.setPen(Theme.getColor(color))
      shown = metrics[0].elidedText(text, Qt.TextElideMode.ElideMiddle,
                                    room)
      painter.drawText(QPointF(left, base), shown)
      return left + metrics[0].horizontalAdvance(shown)
    start = 0
    while start < len(text):
      matched = start in places
      end = start + 1
      while end < len(text) and (end in places) == matched:
        end += 1
      piece = text[start:end]
      painter.setFont(strong if matched else plain)
      painter.setPen(Theme.getColor('highlight' if matched else color))
      painter.drawText(QPointF(left, base), piece)
      left += metrics[1 if matched else 0].horizontalAdvance(piece)
      start = end
    return left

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
    """A list of about ten rows."""
    return QSize(320, 10 * self.getRowHeight())

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws the rows seen, the current one lit."""
    viewport = self.viewport()
    painter = QPainter(viewport)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    width, page = viewport.width(), viewport.height()
    painter.fillRect(QRectF(0, 0, width, page), Theme.getColor('base'))
    rows = self.getRows()
    if not rows:
      painter.setPen(Theme.getColor('muted'))
      flags = Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap
      painter.drawText(QRectF(12, 0, width - 24, page), flags,
                       self.__empty_text__)
      painter.end()
      return
    height = self.getRowHeight()
    offset = self.verticalScrollBar().value()
    metrics = QFontMetricsF(self.font())
    small = QFont(self.font())
    small.setBold(True)
    small.setPointSizeF(max(6.0, self.font().pointSizeF() * 0.8))
    first = offset // height
    last = min(len(rows), first + page // height + 2)
    for index in range(first, last):
      row = rows[index]
      top = index * height - offset
      if index == self.__current_index__:
        painter.fillRect(QRectF(0, top, width, height),
                         Theme.getColor('highlight', 90))
      left = 8.0 + 16.0 * row.getIndent()
      base = top + (height + metrics.ascent() - metrics.descent()) / 2
      if row.getCheck() is not None:
        self._drawCheck(painter, row.getCheck(), left, top, height)
        left += self.__check_room__
      badge = row.getBadge()
      if badge is not None:
        letter, color = badge
        box = QRectF(left, top + (height - 16) / 2, 16, 16)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(Theme.getColor(color, 60))
        painter.drawRoundedRect(box, 4, 4)
        painter.setFont(small)
        painter.setPen(Theme.getColor(color))
        painter.drawText(box, Qt.AlignmentFlag.AlignCenter, letter)
        left += 24
      end = self._drawText(painter, row, left, base, width - left - 8)
      detail = row.getDetail()
      if detail and end + 24 < width:
        painter.setFont(self.font())
        painter.setPen(Theme.getColor('muted'))
        shown = metrics.elidedText(detail, Qt.TextElideMode.ElideLeft,
                                   width - end - 18)
        painter.drawText(QPointF(end + 10, base), shown)
    painter.end()

  def resizeEvent(self, event: QResizeEvent) -> None:
    """Sets the range of the scroll bar for the new height."""
    super().resizeEvent(event)
    self._layoutBar()

  def scrollContentsBy(self, dx: int, dy: int) -> None:
    """Draws the rows again where the scroll bar is."""
    self.viewport().update()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Makes the row clicked current, and chooses it in a picker."""
    index = self._findIndex(event.position().y())
    if index < 0:
      return
    self.setCurrentIndex(index)
    row = self.getRows()[index]
    if self.__check_action__ is not None and self._isOnCheck(
        row, event.position().x()):
      self.__check_action__(row)
      return
    if self.__single_click__:
      self.choose()

  def mouseDoubleClickEvent(self, event: QMouseEvent) -> None:
    """Chooses the row double clicked."""
    index = self._findIndex(event.position().y())
    if index >= 0:
      self.setCurrentIndex(index)
      self.choose()

  def keyPressEvent(self, event: QKeyEvent) -> None:
    """Moves the current row by the keys, and chooses it by Return."""
    key, Key = event.key(), Qt.Key
    page = max(1, self.viewport().height() // self.getRowHeight() - 1)
    steps = {Key.Key_Up.value: -1, Key.Key_Down.value: 1,
             Key.Key_PageUp.value: -page, Key.Key_PageDown.value: page}
    if key in steps:
      self.moveCurrent(steps[key])
    elif key == Key.Key_Home.value:
      self.setCurrentIndex(0)
    elif key == Key.Key_End.value:
      self.setCurrentIndex(len(self.getRows()) - 1)
    elif key in (Key.Key_Return.value, Key.Key_Enter.value):
      self.choose()
    elif key == Key.Key_Space.value and self.__check_action__ is not None:
      row = self.getCurrent()
      if row is not None and row.getCheck() is not None:
        self.__check_action__(row)
    else:
      super().keyPressEvent(event)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def moveCurrent(self, steps: int) -> None:
    """Moves the current row by a number of rows."""
    self.setCurrentIndex(max(0, self.__current_index__ + steps))

  def ensureVisible(self, index: int) -> None:
    """Scrolls so a row is seen."""
    height, page = self.getRowHeight(), self.viewport().height()
    bar = self.verticalScrollBar()
    top = index * height
    if top < bar.value():
      bar.setValue(top)
    elif top + height > bar.value() + page:
      bar.setValue(top + height - page)

  def choose(self) -> None:
    """Gives the current row to the function of choosing."""
    row = self.getCurrent()
    if row is not None and self.__choose_action__ is not None:
      self.__choose_action__(row)
