"""MoveTool is the move tool of Cute Paint: drags the current layer."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QPointF, Qt
from cutienator.QtGui import QPainter

from ._icons import Icons
from ._layer import Layer
from ._tool import Tool

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple

  from cutienator.QtCore import QRectF
  from cutienator.QtGui import QMouseEvent

  from ._canvas import Canvas
  from ._tool_settings import ToolSettings


class MoveTool(Tool):
  """The move tool: drags the current layer by whole pixels. While it is
  dragged, the layer is only drawn shifted, through 'Layer.setOffset';
  at the release it is drawn shifted into its own image, and what is
  dragged off the picture is gone."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  NAME = 'Move'
  KEY = 'M'
  HINT = 'Drag to move the current layer.'

  #  Fallback Variables

  #  Private Variables
  #  Where the drag began.
  __move_start__ = None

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

  def _findShift(self, point: QPointF) -> Tuple[int, int]:
    """Gives how far the layer is dragged, in whole pixels."""
    start = self.__move_start__
    return (int(round(point.x() - start.x())),
            int(round(point.y() - start.y())))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def drawIcon(self, painter: QPainter, rect: QRectF,
               settings: ToolSettings) -> None:
    """Draws a cross of four arrows."""
    painter.setPen(Icons.createPen(width=1.8))
    painter.drawLine(Icons.point(rect, 0.5, 0.08),
                     Icons.point(rect, 0.5, 0.92))
    painter.drawLine(Icons.point(rect, 0.08, 0.5),
                     Icons.point(rect, 0.92, 0.5))
    heads = (
        ((0.5, 0.08), (0.36, 0.22), (0.64, 0.22)),
        ((0.5, 0.92), (0.36, 0.78), (0.64, 0.78)),
        ((0.08, 0.5), (0.22, 0.36), (0.22, 0.64)),
        ((0.92, 0.5), (0.78, 0.36), (0.78, 0.64)),
    )
    for tip, one, two in heads:
      painter.drawLine(Icons.point(rect, *tip), Icons.point(rect, *one))
      painter.drawLine(Icons.point(rect, *tip), Icons.point(rect, *two))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getCursorShape(self) -> Qt.CursorShape:
    """The move tool shows the cursor of moving."""
    return Qt.CursorShape.SizeAllCursor

  def press(self, canvas: Canvas, point: QPointF,
            event: QMouseEvent) -> None:
    """Begins the drag of the current layer."""
    canvas.getDocument().beginChange(self.getName())
    self.__move_start__ = point

  def move(self, canvas: Canvas, point: QPointF,
           event: QMouseEvent) -> None:
    """Shows the layer shifted as far as it is dragged."""
    if self.__move_start__ is None:
      return
    document = canvas.getDocument()
    document.getCurrentLayer().setOffset(*self._findShift(point))
    document.notePixels()

  def release(self, canvas: Canvas, point: QPointF,
              event: QMouseEvent) -> None:
    """Draws the layer shifted into its own image."""
    if self.__move_start__ is None:
      return
    across, down = self._findShift(point)
    self.__move_start__ = None
    document = canvas.getDocument()
    layer = document.getCurrentLayer()
    layer.setOffset(0, 0)
    if across or down:
      image = layer.getImage()
      moved = Layer.createImage(image.width(), image.height())
      painter = QPainter(moved)
      painter.drawImage(QPointF(across, down), image)
      painter.end()
      layer.setImage(moved)
    document.endChange()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
