"""IconStrip is a row of small buttons of the examples of cutienator,
each an icon that calls a Python function when clicked."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QRectF, QSize, Qt
from cutienator.QtGui import QPainter
from cutienator.QtWidgets import QWidget

from ._theme import Theme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional, Tuple

  from cutienator.QtCore import QEvent, QPointF
  from cutienator.QtGui import QMouseEvent, QPaintEvent

  Draw = Callable[[QPainter, QRectF], None]
  Action = Callable[[], None]
  Button = Tuple[Draw, str, Action]


class IconStrip(QWidget):
  """
  A row of small buttons, each drawn by a function into its square, as
  the functions of 'Icons' draw. A click calls the function of the
  button, through 'mousePressEvent', which Qt calls itself; the strip
  needs no signal. The button the mouse is over is lit and named in its
  tool tip.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SIDE = 28

  #  Fallback Variables

  #  Private Variables
  __strip_buttons__ = None
  __hovered_button__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getButtons(self) -> List[Button]:
    """Gives the buttons: how each is drawn, its tip and its action."""
    if self.__strip_buttons__ is None:
      self.__strip_buttons__ = []
    return self.__strip_buttons__

  def _findButton(self, point: QPointF) -> Optional[int]:
    """Gives the index of the button at a point, or None."""
    index = int(point.x() // self.SIDE)
    if 0 <= index < len(self._getButtons()) and 0 <= point.y() < self.SIDE:
      return index
    return None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def addButton(self, draw: Draw, tip: str, action: Action) -> None:
    """Puts a button at the right end of the row: a function that draws
    it, its tip, and the function a click calls."""
    self._getButtons().append((draw, tip, action))
    self.setFixedHeight(self.SIDE)
    self.setMinimumWidth(len(self._getButtons()) * self.SIDE)
    self.update()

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
    """A strip that follows the mouse, to light the button it is over."""
    super().__init__(parent)
    self.setMouseTracking(True)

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

  def sizeHint(self) -> QSize:
    """The buttons side by side."""
    return QSize(len(self._getButtons()) * self.SIDE, self.SIDE)

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws each button, the one the mouse is over lit."""
    painter = QPainter(self)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    for index, (draw, tip, action) in enumerate(self._getButtons()):
      square = QRectF(index * self.SIDE, 0, self.SIDE, self.SIDE)
      if index == self.__hovered_button__:
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(Theme.getColor('button'))
        painter.drawRoundedRect(square.adjusted(1, 1, -1, -1), 4.0, 4.0)
      draw(painter, square.adjusted(5, 5, -5, -5))
    painter.end()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Calls the action of the button clicked."""
    if event.button() != Qt.MouseButton.LeftButton:
      return
    index = self._findButton(event.position())
    if index is not None:
      self._getButtons()[index][2]()

  def mouseMoveEvent(self, event: QMouseEvent) -> None:
    """Lights the button the mouse is over, and names it."""
    index = self._findButton(event.position())
    self.setToolTip('' if index is None else self._getButtons()[index][1])
    if index != self.__hovered_button__:
      self.__hovered_button__ = index
      self.update()

  def leaveEvent(self, event: QEvent) -> None:
    """The mouse left: no button is lit."""
    self.__hovered_button__ = None
    self.update()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
