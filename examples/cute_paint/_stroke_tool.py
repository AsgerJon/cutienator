"""StrokeTool is what the tools painting strokes with the brush are built
on: the paintbrush, the pencil and the eraser."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

from cutienator.QtCore import QRectF, Qt
from cutienator.QtGui import QPainter, QPen

from ._layer import Layer
from ._tool import Tool

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from cutienator.QtCore import QPointF
  from cutienator.QtGui import QMouseEvent

  from ._canvas import Canvas


class StrokeTool(Tool):
  """
  A tool that paints a stroke along the mouse, as wide as the brush.

  How a stroke is painted
  -----------------------

  The stroke is painted fully opaque into an image of its own, and that
  image is drawn over a copy of the layer as it was before the stroke,
  with the opacity of the settings. So a stroke at half opacity is even
  where it crosses itself, as paint programs do it, and not darker
  there. Only the part of the layer the last piece of the stroke
  touched is drawn again at each move of the mouse.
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
  #  The layer as it was before the stroke, and the stroke alone.
  __stroke_original__ = None
  __stroke_alone__ = None
  #  Where the stroke has reached.
  __stroke_point__ = None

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

  def _paintTo(self, canvas: Canvas, point: QPointF) -> None:
    """Paints the stroke on from where it has reached to a point, and
    draws the part of the layer it touched again."""
    settings = canvas.getSettings()
    size = settings.getSize()
    start = self.__stroke_point__
    color = settings.getForeground()
    color.setAlpha(255)
    painter = QPainter(self.__stroke_alone__)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, self.isSmooth())
    if start.x() == point.x() and start.y() == point.y():
      painter.setPen(Qt.PenStyle.NoPen)
      painter.setBrush(color)
      painter.drawEllipse(point, size / 2.0, size / 2.0)
    else:
      painter.setPen(QPen(color, size, Qt.PenStyle.SolidLine,
                          Qt.PenCapStyle.RoundCap,
                          Qt.PenJoinStyle.RoundJoin))
      painter.drawLine(start, point)
    painter.end()
    self.__stroke_point__ = point
    self._drawLayer(canvas, self._findTouched(canvas, start, point, size))
    canvas.getDocument().notePixels()

  @staticmethod
  def _findTouched(canvas: Canvas, start: QPointF, end: QPointF,
                   size: float) -> QRectF:
    """Gives the part of the picture a piece of a stroke touched, in
    whole pixels, within the picture."""
    document = canvas.getDocument()
    reach = size / 2.0 + 2.0
    left = max(0, int(math.floor(min(start.x(), end.x()) - reach)))
    top = max(0, int(math.floor(min(start.y(), end.y()) - reach)))
    right = min(document.getWidth(),
                int(math.ceil(max(start.x(), end.x()) + reach)))
    bottom = min(document.getHeight(),
                 int(math.ceil(max(start.y(), end.y()) + reach)))
    return QRectF(left, top, max(0, right - left), max(0, bottom - top))

  def _drawLayer(self, canvas: Canvas, rect: QRectF) -> None:
    """Draws a part of the layer again: as it was before the stroke, and
    the stroke over it, with the opacity of the settings."""
    if rect.width() <= 0 or rect.height() <= 0:
      return
    Mode = QPainter.CompositionMode
    image = canvas.getDocument().getCurrentLayer().getImage()
    painter = QPainter(image)
    painter.setCompositionMode(Mode.CompositionMode_Source)
    painter.drawImage(rect, self.__stroke_original__, rect)
    if self.isErasing():
      painter.setCompositionMode(Mode.CompositionMode_DestinationOut)
    else:
      painter.setCompositionMode(Mode.CompositionMode_SourceOver)
    painter.setOpacity(canvas.getSettings().getOpacity())
    painter.drawImage(rect, self.__stroke_alone__, rect)
    painter.end()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isSmooth(self) -> bool:
    """Says whether the edge of the stroke is smoothed; the pencil's is
    not."""
    return True

  def isErasing(self) -> bool:
    """Says whether the stroke takes paint away; the eraser's does."""
    return False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def showsBrush(self) -> bool:
    """The canvas draws the outline of the brush for a stroke tool."""
    return True

  def press(self, canvas: Canvas, point: QPointF,
            event: QMouseEvent) -> None:
    """Begins a stroke at a point: a dot as wide as the brush."""
    document = canvas.getDocument()
    document.beginChange(self.getName())
    image = document.getCurrentLayer().getImage()
    self.__stroke_original__ = image.copy()
    self.__stroke_alone__ = Layer.createImage(image.width(), image.height())
    self.__stroke_point__ = point
    self._paintTo(canvas, point)

  def move(self, canvas: Canvas, point: QPointF,
           event: QMouseEvent) -> None:
    """Paints the stroke on to a point."""
    if self.__stroke_alone__ is not None:
      self._paintTo(canvas, point)

  def release(self, canvas: Canvas, point: QPointF,
              event: QMouseEvent) -> None:
    """Ends the stroke."""
    if self.__stroke_alone__ is None:
      return
    self.__stroke_original__ = None
    self.__stroke_alone__ = None
    self.__stroke_point__ = None
    canvas.getDocument().endChange()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
