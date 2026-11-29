"""PickerTool is the color picker of Cute Paint: takes a color from the
picture."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtGui import QColor

from ._icons import Icons
from ._tool import Tool

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from cutienator.QtCore import QPointF, QRectF
  from cutienator.QtGui import QMouseEvent, QPainter

  from ._canvas import Canvas
  from ._tool_settings import ToolSettings


class PickerTool(Tool):
  """The color picker: takes the color of the picture, as it is shown,
  at the pixel clicked, and of every pixel dragged over, as the
  foreground color; with Ctrl held or the right button, as the
  background color."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  NAME = 'Color Picker'
  KEY = 'I'
  HINT = ('Click to take a color; Ctrl or the right button takes it as '
          'the background color.')

  #  Fallback Variables

  #  Private Variables
  #  The picture as it is shown, taken when the button went down.
  __picked_from__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _pick(self, canvas: Canvas, point: QPointF,
            event: QMouseEvent) -> None:
    """Takes the color at a point, unless it is outside the picture or
    fully transparent there."""
    image = self.__picked_from__
    x, y = int(math.floor(point.x())), int(math.floor(point.y()))
    if not (0 <= x < image.width() and 0 <= y < image.height()):
      return
    found = image.pixelColor(x, y)
    if found.alpha() == 0:
      return
    color = QColor(found.red(), found.green(), found.blue())
    settings = canvas.getSettings()
    toBack = bool(event.modifiers() & Qt.KeyboardModifier.ControlModifier)
    if toBack or event.buttons() & Qt.MouseButton.RightButton:
      settings.setBackground(color)
    else:
      settings.setForeground(color)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def drawIcon(self, painter: QPainter, rect: QRectF,
               settings: ToolSettings) -> None:
    """Draws a dropper with a drop of the foreground color."""
    painter.setPen(Icons.createPen(width=2.2))
    painter.drawLine(Icons.point(rect, 0.62, 0.38),
                     Icons.point(rect, 0.2, 0.8))
    painter.setPen(Icons.createPen(width=1.2))
    painter.setBrush(Icons.createPen().color())
    painter.drawEllipse(Icons.point(rect, 0.74, 0.26),
                        rect.width() * 0.13, rect.height() * 0.13)
    painter.drawLine(Icons.point(rect, 0.52, 0.3),
                     Icons.point(rect, 0.7, 0.48))
    painter.setBrush(settings.getForeground())
    painter.drawEllipse(Icons.point(rect, 0.14, 0.9),
                        rect.width() * 0.07, rect.height() * 0.07)
    painter.setBrush(Qt.BrushStyle.NoBrush)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def press(self, canvas: Canvas, point: QPointF,
            event: QMouseEvent) -> None:
    """Takes the picture as it is shown, and the color at the point."""
    self.__picked_from__ = canvas.getDocument().flatten()
    self._pick(canvas, point, event)

  def move(self, canvas: Canvas, point: QPointF,
           event: QMouseEvent) -> None:
    """Takes the color at the point dragged over."""
    if self.__picked_from__ is not None:
      self._pick(canvas, point, event)

  def release(self, canvas: Canvas, point: QPointF,
              event: QMouseEvent) -> None:
    """Lets the picture taken go."""
    self.__picked_from__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
