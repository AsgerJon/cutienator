"""Swatch is the dot of color beside a line of RainWork, which shows or
hides its plot, and sets its color."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QRectF, QSize, Qt
from cutienator.QtGui import QPainter, QPen
from cutienator.QtWidgets import QColorDialog, QWidget

from ..cute_kit import Theme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from cutienator.QtGui import QColor, QMouseEvent, QPaintEvent

  ColorAction = Callable[[QColor], None]
  Action = Callable[[], None]


class Swatch(QWidget):
  """
  A dot of the color of a line: filled where the plot is shown, a ring
  where it is hidden. A click shows or hides it; a click of the right
  button asks for another color with Qt's 'QColorDialog.getColor'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SIDE = 22

  #  Fallback Variables

  #  Private Variables
  __swatch_color__ = None
  __swatch_filled__ = True
  __toggle_action__ = None
  __color_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setLook(self, color: QColor, filled: bool) -> None:
    """Shows a color, filled or as a ring."""
    self.__swatch_color__ = color
    self.__swatch_filled__ = bool(filled)
    self.update()

  def setToggleAction(self, action: Action) -> None:
    """Has a function run by a click."""
    self.__toggle_action__ = action

  def setColorAction(self, action: ColorAction) -> None:
    """Has a function told the color chosen."""
    self.__color_action__ = action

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
    """A dot of 'SIDE' pixels."""
    super().__init__(parent)
    self.setFixedSize(self.SIDE, self.SIDE)
    self.setCursor(Qt.CursorShape.PointingHandCursor)
    self.setToolTip('Click: show or hide.  Right-click: color.')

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
    """A dot is 'SIDE' pixels wide and high."""
    return QSize(self.SIDE, self.SIDE)

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws the dot, or the ring."""
    color = self.__swatch_color__ or Theme.getColor('muted')
    painter = QPainter(self)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    room = QRectF(4.0, 4.0, self.SIDE - 8.0, self.SIDE - 8.0)
    painter.setPen(QPen(color, 2.0))
    if self.__swatch_filled__:
      painter.setBrush(color)
    else:
      painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawEllipse(room)
    painter.end()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Shows or hides the plot, or asks for a color."""
    button = event.button()
    if button == Qt.MouseButton.LeftButton:
      if self.__toggle_action__ is not None:
        self.__toggle_action__()
      return
    if button == Qt.MouseButton.RightButton:
      chosen = QColorDialog.getColor(self.__swatch_color__, self,
                                     'Color of the line')
      if chosen.isValid() and self.__color_action__ is not None:
        self.__color_action__(chosen)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
