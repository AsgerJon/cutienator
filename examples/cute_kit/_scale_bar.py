"""ScaleBar is the bar the examples of cutienator set a number with: a
name and a value on a bar filled as far as the value goes."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QRectF, QSize, Qt
from cutienator.QtGui import QPainter
from cutienator.QtWidgets import QWidget

from ._theme import Theme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from cutienator.QtGui import QMouseEvent, QPaintEvent, QWheelEvent

  Action = Callable[[float], None]
  Begin = Callable[[], None]


class ScaleBar(QWidget):
  """
  A bar that sets a number: its name at the left, its value at the
  right, and the bar filled from the left as far as the value goes
  between the smallest and the largest. Pressing or dragging on it sets
  the value where the mouse is; each step of the wheel moves it by a
  hundredth of the range, or by one where it counts whole numbers.

  It calls the function of 'setAction' with each new value, as a signal
  would, and the one of 'setBeginAction' when a drag begins, so a step
  of the history can be noted once for the whole drag.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  HEIGHT = 24

  #  Fallback Variables

  #  Private Variables
  __bar_name__ = ''
  __bar_low__ = 0.0
  __bar_high__ = 100.0
  __bar_value__ = 0.0
  #  How many digits after the point the value shows; 0 counts whole
  #  numbers.
  __bar_digits__ = 0
  __bar_unit__ = ''
  __bar_action__ = None
  __bar_begin__ = None
  __bar_held__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getValue(self) -> float:
    """Gives the value set."""
    return self.__bar_value__

  def _getText(self) -> str:
    """Gives the value as the bar shows it, with its unit."""
    if self.__bar_digits__:
      shown = '%.*f' % (self.__bar_digits__, self.__bar_value__)
    else:
      shown = '%d' % round(self.__bar_value__)
    return '%s%s' % (shown, self.__bar_unit__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setName(self, name: str) -> None:
    """Sets the name shown at the left of the bar."""
    self.__bar_name__ = name
    self.update()

  def setRange(self, low: float, high: float, digits: int = 0,
               unit: str = '') -> None:
    """Sets the smallest and the largest value, how many digits after
    the point are shown, and the unit shown after the value."""
    if not low < high:
      infoSpec = """The smallest value %r is not below the largest %r."""
      raise ValueError(infoSpec % (low, high))
    self.__bar_low__, self.__bar_high__ = float(low), float(high)
    self.__bar_digits__ = digits
    self.__bar_unit__ = unit
    self.setValue(self.getValue())

  def setValue(self, value: float) -> None:
    """Shows a value, kept within the range, without calling the
    action: for what sets it from outside, as a key changing the size
    of the brush."""
    low, high = self.__bar_low__, self.__bar_high__
    value = min(high, max(low, float(value)))
    if not self.__bar_digits__:
      value = float(round(value))
    self.__bar_value__ = value
    self.update()

  def setAction(self, action: Action) -> None:
    """Has a function called with each value the user sets."""
    self.__bar_action__ = action

  def setBeginAction(self, action: Optional[Begin]) -> None:
    """Has a function called when the user begins to set a value."""
    self.__bar_begin__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _choose(self, value: float) -> None:
    """Shows a value the user set, and calls the action with it."""
    before = self.getValue()
    self.setValue(value)
    if self.__bar_action__ is not None and self.getValue() != before:
      self.__bar_action__(self.getValue())

  def _begin(self) -> None:
    """Calls the action of a beginning, when there is one."""
    if self.__bar_begin__ is not None:
      self.__bar_begin__()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """A bar as high as 'HEIGHT'."""
    super().__init__(parent)
    self.setFixedHeight(self.HEIGHT)
    self.setCursor(Qt.CursorShape.SizeHorCursor)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findValue(self, across: float) -> float:
    """Gives the value at a point across the bar."""
    share = (across - 1.0) / max(1.0, self.width() - 2.0)
    share = min(1.0, max(0.0, share))
    low, high = self.__bar_low__, self.__bar_high__
    return low + share * (high - low)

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
    """A bar would like to be 180 pixels wide."""
    return QSize(180, self.HEIGHT)

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws the bar, filled as far as the value goes, with the name and
    the value over it."""
    low, high = self.__bar_low__, self.__bar_high__
    share = (self.__bar_value__ - low) / (high - low)
    whole = QRectF(0.5, 0.5, self.width() - 1.0, self.height() - 1.0)
    filled = QRectF(1.0, 1.0, (self.width() - 2.0) * share,
                    self.height() - 2.0)
    painter = QPainter(self)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setPen(Theme.getColor('frame'))
    painter.setBrush(Theme.getColor('base'))
    painter.drawRoundedRect(whole, 4.0, 4.0)
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(Theme.getColor('highlight', 150))
    painter.drawRoundedRect(filled, 3.0, 3.0)
    painter.setPen(Theme.getColor('text'))
    text = whole.adjusted(8.0, 0.0, -8.0, 0.0)
    painter.drawText(text, Qt.AlignmentFlag.AlignLeft
                     | Qt.AlignmentFlag.AlignVCenter, self.__bar_name__)
    painter.drawText(text, Qt.AlignmentFlag.AlignRight
                     | Qt.AlignmentFlag.AlignVCenter, self._getText())
    painter.end()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Begins to set the value, where the mouse is."""
    if event.button() != Qt.MouseButton.LeftButton:
      return
    self.__bar_held__ = True
    self._begin()
    self._choose(self._findValue(event.position().x()))

  def mouseMoveEvent(self, event: QMouseEvent) -> None:
    """Sets the value where the mouse is dragged."""
    if self.__bar_held__:
      self._choose(self._findValue(event.position().x()))

  def mouseReleaseEvent(self, event: QMouseEvent) -> None:
    """Ends setting the value."""
    self.__bar_held__ = False

  def wheelEvent(self, event: QWheelEvent) -> None:
    """Moves the value by a step for each step of the wheel."""
    steps = event.angleDelta().y() / 120.0
    if not steps:
      return
    low, high = self.__bar_low__, self.__bar_high__
    step = (high - low) / 100.0 if self.__bar_digits__ else 1.0
    self._begin()
    self._choose(self.getValue() + steps * step)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
