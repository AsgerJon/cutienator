"""ShapeTool is what the tools dragging out a shape are built on: the line,
the rectangle, the ellipse and the gradient."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

from cutienator.QtCore import QPointF, Qt
from cutienator.QtGui import QBrush, QPainter, QPen

from ._tool import Tool

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple

  from cutienator.QtGui import QMouseEvent

  from ._canvas import Canvas
  from ._tool_settings import ToolSettings


class ShapeTool(Tool):
  """
  A tool that drags out a shape from the point pressed to the point
  released. While it is dragged, the canvas shows the shape over the
  picture, through 'drawPreview'; at the release it is painted into the
  current layer, in one step of the history.

  The keys held change the shape: Shift makes a square of a rectangle,
  a circle of an ellipse, and turns a line in steps of 15 degrees; Ctrl
  fills a rectangle or an ellipse instead of drawing its outline.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isHeld(keys: Any, key: Qt.KeyboardModifier) -> bool:
    """Says whether a key was held, among the keys of an event."""
    return bool(keys & key)

  @staticmethod
  def findSquareEnd(start: QPointF, end: QPointF) -> QPointF:
    """Gives the end that makes a square of the corners start and end,
    as far out as the longer side."""
    across, down = end.x() - start.x(), end.y() - start.y()
    side = max(abs(across), abs(down))
    return QPointF(start.x() + math.copysign(side, across),
                   start.y() + math.copysign(side, down))

  @staticmethod
  def findTurnedEnd(start: QPointF, end: QPointF) -> QPointF:
    """Gives the end that turns the line from start to end to the
    nearest step of 15 degrees, as long as it was."""
    across, down = end.x() - start.x(), end.y() - start.y()
    length = math.hypot(across, down)
    step = math.radians(15.0)
    angle = round(math.atan2(down, across) / step) * step
    return QPointF(start.x() + length * math.cos(angle),
                   start.y() + length * math.sin(angle))

  @staticmethod
  def createPen(settings: ToolSettings) -> QPen:
    """Gives the round pen of the foreground color, as wide as the
    brush, that outlines are drawn with."""
    return QPen(QBrush(settings.getForeground()), settings.getSize(),
                Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap,
                Qt.PenJoinStyle.RoundJoin)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  #  Where the drag began and has reached, and the keys held.
  __shape_start__ = None
  __shape_end__ = None
  __shape_keys__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getDrag(self) -> Optional[Tuple[QPointF, QPointF, Any]]:
    """Gives where the drag began, where it has reached and the keys
    held, or None when nothing is dragged."""
    if self.__shape_start__ is None:
      return None
    return self.__shape_start__, self.__shape_end__, self.__shape_keys__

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

  def _note(self, point: QPointF, event: QMouseEvent) -> None:
    """Notes where the drag has reached, and the keys held."""
    self.__shape_end__ = point
    self.__shape_keys__ = event.modifiers()

  def _paint(self, canvas: Canvas, painter: QPainter) -> None:
    """Has the shape drawn by a painter, smoothly and with the opacity
    of the settings."""
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setOpacity(canvas.getSettings().getOpacity())
    self.drawShape(painter, canvas, self.__shape_start__,
                   self.__shape_end__, self.__shape_keys__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def drawShape(self, painter: QPainter, canvas: Canvas, start: QPointF,
                end: QPointF, keys: Any) -> None:
    """
    Draws the shape from start to end, with the keys held, in points of
    the picture.

    Raises
    ------

    NotImplementedError
      The class of the tool draws no shape.
    """
    infoSpec = """The tool class '%s' draws no shape."""
    raise NotImplementedError(infoSpec % type(self).__name__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def press(self, canvas: Canvas, point: QPointF,
            event: QMouseEvent) -> None:
    """Begins the drag at a point."""
    self.__shape_start__ = point
    self._note(point, event)
    canvas.update()

  def move(self, canvas: Canvas, point: QPointF,
           event: QMouseEvent) -> None:
    """Drags the shape on to a point, and shows it."""
    if self.__shape_start__ is not None:
      self._note(point, event)
      canvas.update()

  def release(self, canvas: Canvas, point: QPointF,
              event: QMouseEvent) -> None:
    """Paints the shape into the current layer, unless the mouse did
    not move at all."""
    start = self.__shape_start__
    if start is None:
      return
    self._note(point, event)
    self.__shape_start__ = None
    if start.x() == point.x() and start.y() == point.y():
      canvas.update()
      return
    document = canvas.getDocument()
    document.beginChange(self.getName())
    self.__shape_start__ = start
    painter = QPainter(document.getCurrentLayer().getImage())
    self._paint(canvas, painter)
    painter.end()
    self.__shape_start__ = None
    document.endChange()

  def drawPreview(self, canvas: Canvas, painter: QPainter) -> None:
    """Draws the shape being dragged."""
    if self.__shape_start__ is None:
      return
    painter.save()
    self._paint(canvas, painter)
    painter.restore()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
