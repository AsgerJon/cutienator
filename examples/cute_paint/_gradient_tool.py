"""GradientTool is the gradient tool of Cute Paint: a blend from the
foreground color to the background color."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QRectF, Qt
from cutienator.QtGui import QBrush, QColor, QLinearGradient, QPainter

from ._icons import Icons
from ._shape_tool import ShapeTool

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

  from cutienator.QtCore import QPointF

  from ._canvas import Canvas
  from ._tool_settings import ToolSettings


class GradientTool(ShapeTool):
  """The gradient tool: fills the current layer with a blend from the
  foreground color, where the drag began, to the background color,
  where it ends."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  NAME = 'Gradient'
  KEY = 'G'
  HINT = ('Drag to blend the foreground into the background color; '
          'Shift turns it in steps of 15 degrees.')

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

  def drawShape(self, painter: QPainter, canvas: Canvas, start: QPointF,
                end: QPointF, keys: Any) -> None:
    """Fills the whole picture with the blend from start to end."""
    if self.isHeld(keys, Qt.KeyboardModifier.ShiftModifier):
      end = self.findTurnedEnd(start, end)
    settings, document = canvas.getSettings(), canvas.getDocument()
    gradient = QLinearGradient(start, end)
    gradient.setColorAt(0.0, settings.getForeground())
    gradient.setColorAt(1.0, settings.getBackground())
    painter.fillRect(QRectF(0, 0, document.getWidth(), document.getHeight()),
                     QBrush(gradient))

  def drawIcon(self, painter: QPainter, rect: QRectF,
               settings: ToolSettings) -> None:
    """Draws a square blending from the foreground into the background
    color."""
    box = QRectF(Icons.point(rect, 0.12, 0.12),
                 Icons.point(rect, 0.88, 0.88))
    gradient = QLinearGradient(box.topLeft(), box.bottomRight())
    gradient.setColorAt(0.0, settings.getForeground())
    gradient.setColorAt(1.0, settings.getBackground())
    painter.setPen(Icons.createPen(width=1.2))
    painter.setBrush(QBrush(gradient))
    painter.drawRect(box)
    painter.setBrush(Qt.BrushStyle.NoBrush)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def drawPreview(self, canvas: Canvas, painter: QPainter) -> None:
    """Draws the blend being dragged, and the line it follows."""
    super().drawPreview(canvas, painter)
    drag = self.getDrag()
    if drag is None:
      return
    start, end, keys = drag
    if self.isHeld(keys, Qt.KeyboardModifier.ShiftModifier):
      end = self.findTurnedEnd(start, end)
    zoom = canvas.getZoom()
    painter.save()
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    for color, width in ((QColor(0, 0, 0, 160), 3.0),
                         (QColor(255, 255, 255), 1.2)):
      painter.setPen(Icons.createPen(color, width / zoom))
      painter.setBrush(Qt.BrushStyle.NoBrush)
      painter.drawLine(start, end)
      for dot in (start, end):
        painter.drawEllipse(dot, 3.5 / zoom, 3.5 / zoom)
    painter.restore()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
