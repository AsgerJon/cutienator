"""FillTool is the bucket of Cute Paint: fills the pixels around the one
clicked that are of a color near enough to it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

from cutienator.QtCore import QPointF, Qt
from cutienator.QtGui import QPainter

from ..cute_kit import Theme

from ._flood_fill import FloodFill
from ._icons import Icons
from ._layer import Layer
from ._tool import Tool

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from cutienator.QtCore import QRectF
  from cutienator.QtGui import QMouseEvent

  from ._canvas import Canvas
  from ._tool_settings import ToolSettings


class FillTool(Tool):
  """The bucket: fills the pixel clicked, and the pixels reached from it
  of a color within the threshold of its color, with the foreground
  color; see 'FloodFill'."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  NAME = 'Bucket Fill'
  KEY = 'F'
  HINT = 'Click to fill an area of like color; the threshold says how alike.'

  #  Fallback Variables

  #  Private Variables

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def drawIcon(self, painter: QPainter, rect: QRectF,
               settings: ToolSettings) -> None:
    """Draws a tipped bucket, pouring the foreground color."""
    painter.setPen(Icons.createPen(width=1.4))
    painter.setBrush(Theme.getColor('base'))
    painter.drawPath(Icons.createPath(
        rect, 0.18, 0.42, 0.5, 0.12, 0.84, 0.46, 0.52, 0.78))
    painter.drawLine(Icons.point(rect, 0.34, 0.27),
                     Icons.point(rect, 0.62, 0.0))
    painter.setPen(Icons.createPen(width=1.0))
    painter.setBrush(settings.getForeground())
    painter.drawPath(Icons.createPath(
        rect, 0.84, 0.46, 0.92, 0.7, 0.88, 0.86, 0.78, 0.8, 0.8, 0.6))
    painter.setBrush(Qt.BrushStyle.NoBrush)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getCursorShape(self) -> Qt.CursorShape:
    """The bucket points with the hand."""
    return Qt.CursorShape.PointingHandCursor

  def press(self, canvas: Canvas, point: QPointF,
            event: QMouseEvent) -> None:
    """Fills from the pixel clicked, when it is within the picture."""
    document, settings = canvas.getDocument(), canvas.getSettings()
    x, y = int(math.floor(point.x())), int(math.floor(point.y()))
    if not (0 <= x < document.getWidth() and 0 <= y < document.getHeight()):
      return
    document.beginChange(self.getName())
    image = document.getCurrentLayer().getImage()
    mask = FloodFill.findMask(image, x, y, settings.getThreshold())
    paint = Layer.createImage(image.width(), image.height(),
                              settings.getForeground())
    paint.setAlphaChannel(mask)
    painter = QPainter(image)
    painter.setOpacity(settings.getOpacity())
    painter.drawImage(QPointF(0, 0), paint)
    painter.end()
    document.endChange()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
