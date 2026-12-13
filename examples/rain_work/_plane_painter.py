"""PlanePainter draws what lies around the plots of RainWork: the paper,
the grid, the axes with their numbers and names, the title and the
legend, as the look of the plane tells."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QLineF, QPointF, QRectF, Qt
from cutienator.QtGui import QColor, QPainter, QPainterPath, QPen

from ._plane_look import PlaneLook

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

  from ._view import View

  Look = Dict[str, Any]
  LegendRow = Tuple[str, QColor, str]


class PlanePainter:
  """
  Draws the parts of the plane that are no plot, each as 'PlaneLook'
  tells: 'fillPaper' first, 'drawGrid' after the pictures of colors,
  and 'drawAxes', 'drawTitle' and 'drawLegend' after the lines, so the
  numbers and the legend are never hidden.

  Where the axes go
  -----------------

  - 'Through 0': each axis where the other variable is 0. Where an axis
    is out of view, its numbers stay at the nearest edge.
  - 'Frame at the edges': a frame round the plane, the numbers inside
    its bottom and its left edge, as a figure in a paper; the numbers
    and the names on small boxes of the color of the paper, so they
    read on a picture of colors.
  - 'None': no lines, the numbers placed as 'Through 0' places them.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def setTextSize(painter: QPainter, size: float,
                  bold: bool = False) -> None:
    """Sets the size of the font of a painter, in points, and whether
    it is bold."""
    font = painter.font()
    font.setPointSizeF(size)
    font.setBold(bold)
    painter.setFont(font)

  @staticmethod
  def fillPaper(painter: QPainter, view: View, look: Look) -> None:
    """Fills the plane with the color of the paper."""
    painter.fillRect(QRectF(0.0, 0.0, float(view.getWidth()),
                            float(view.getHeight())),
                     PlaneLook.getColor(look, 'paper'))

  @staticmethod
  def _drawArrow(painter: QPainter, tip: QPointF, across: float,
                 down: float, size: float) -> None:
    """Draws a filled arrow head with its tip at a point, pointing along
    a direction of length one, in the color of the pen."""
    sideX, sideY = -down, across
    back = QPointF(tip.x() - across * size, tip.y() - down * size)
    head = QPainterPath()
    head.moveTo(tip)
    head.lineTo(back.x() + sideX * size * 0.4,
                back.y() + sideY * size * 0.4)
    head.lineTo(back.x() - sideX * size * 0.4,
                back.y() - sideY * size * 0.4)
    head.closeSubpath()
    painter.save()
    painter.setBrush(painter.pen().color())
    painter.drawPath(head)
    painter.restore()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  How many lines of the fine grid each line of the grid holds.
  MINOR = 5
  #  Half the length of a tick of an axis, the size of an arrow head,
  #  and the room kept round the legend, in pixels.
  TICK = 4.0
  ARROW = 10.0
  MARGIN = 10.0
  #  How much larger the title is than the rest of the text.
  TITLE_SCALE = 1.35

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

  @classmethod
  def drawGrid(cls, painter: QPainter, view: View, look: Look,
               step: float) -> None:
    """Draws the fine grid and the grid, as the option 'Grid' tells."""
    if look['grid'] == 'None':
      return
    width, height = float(view.getWidth()), float(view.getHeight())
    gaps = [(step, 'grid')]
    if look['grid'] == 'Grid and fine grid':
      gaps.insert(0, (step / cls.MINOR, 'fine'))
    for gap, role in gaps:
      across, down = view.findGridLines(gap)
      if len(across) + len(down) > 4000:
        continue
      painter.setPen(QPen(PlaneLook.getColor(look, role), 1.0))
      for x in across:
        left = round(float(view.toScreenX(x))) + 0.5
        painter.drawLine(QLineF(left, 0.0, left, height))
      for y in down:
        top = round(float(view.toScreenY(y))) + 0.5
        painter.drawLine(QLineF(0.0, top, width, top))

  @classmethod
  def drawAxes(cls, painter: QPainter, view: View, look: Look,
               step: float) -> None:
    """Draws the axes, their ticks, arrows and names, and the numbers
    of the lines of the grid, as the options tell."""
    cls.setTextSize(painter, look['textSize'])
    width, height = float(view.getWidth()), float(view.getHeight())
    framed = look['axes'] == 'Frame at the edges'
    if framed:
      axisX, axisY = 0.5, height - 0.5
    else:
      axisX = round(float(view.toScreenX(0.0))) + 0.5
      axisY = round(float(view.toScreenY(0.0))) + 0.5
    insideX, insideY = 0.0 <= axisX <= width, 0.0 <= axisY <= height
    across, upward = view.findGridLines(step)
    pen = QPen(PlaneLook.getColor(look, 'axis'), 1.2)
    painter.setPen(pen)
    if look['axes'] != 'None':
      if framed:
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawRect(QRectF(0.5, 0.5, width - 1.0, height - 1.0))
      if insideX:
        painter.drawLine(QLineF(axisX, 0.0, axisX, height))
      if insideY:
        painter.drawLine(QLineF(0.0, axisY, width, axisY))
      cls._drawTicks(painter, view, across, upward, axisX, axisY,
                     framed)
      if look['arrows']:
        if insideY:
          cls._drawArrow(painter, QPointF(width - 1.0, axisY), 1.0, 0.0,
                         cls.ARROW)
        if insideX:
          cls._drawArrow(painter, QPointF(axisX, 1.0), 0.0, -1.0,
                         cls.ARROW)
      cls._drawNames(painter, view, look, axisX, axisY, framed)
    if look['numbers'] != 'None':
      cls._drawNumbers(painter, view, look, step, axisX, axisY, framed)

  @classmethod
  def _drawTicks(cls, painter: QPainter, view: View, across: List[float],
                 upward: List[float], axisX: float, axisY: float,
                 framed: bool) -> None:
    """Draws a tick on each axis at each line of the grid; inwards only,
    on a frame."""
    tick = cls.TICK
    outward = 0.0 if framed else tick
    for x in across:
      left = round(float(view.toScreenX(x))) + 0.5
      painter.drawLine(QLineF(left, axisY - tick, left, axisY + outward))
    for y in upward:
      top = round(float(view.toScreenY(y))) + 0.5
      painter.drawLine(QLineF(axisX - outward, top, axisX + tick, top))

  @staticmethod
  def _writeText(painter: QPainter, look: Look, point: QPointF,
                 text: str, backed: bool) -> None:
    """Writes a text at a point of its base line, in the color of the
    text; where 'backed', on a small box of the color of the paper, so
    it reads on a picture of any colors, as along a frame."""
    if backed:
      metrics = painter.fontMetrics()
      box = QRectF(point.x() - 3.0, point.y() - metrics.ascent() - 1.0,
                   metrics.horizontalAdvance(text) + 6.0,
                   metrics.height() + 2.0)
      painter.fillRect(box, PlaneLook.getColor(look, 'box'))
    painter.setPen(PlaneLook.getColor(look, 'text'))
    painter.drawText(point, text)

  @classmethod
  def _drawNames(cls, painter: QPainter, view: View, look: Look,
                 axisX: float, axisY: float, framed: bool) -> None:
    """Writes the names of the axes at their ends: 'x' at the right end
    above its axis, 'y' at the top beside its axis; on a frame, the name
    of 'x' above the row of numbers."""
    width, height = float(view.getWidth()), float(view.getHeight())
    metrics = painter.fontMetrics()
    rise = metrics.ascent()
    painter.setPen(PlaneLook.getColor(look, 'text'))
    xName, yName = look['xName'], look['yName']
    if xName:
      wide = metrics.horizontalAdvance(xName)
      down = min(height - 4.0, max(rise + 2.0, axisY - 8.0))
      if framed:
        down = height - 10.0 - metrics.height()
      cls._writeText(painter, look, QPointF(
          width - wide - cls.ARROW - 4.0, down), xName, framed)
    if yName:
      left = min(width - metrics.horizontalAdvance(yName) - 4.0,
                 max(4.0, axisX + 10.0))
      cls._writeText(painter, look, QPointF(left, rise + cls.ARROW),
                     yName, framed)

  @classmethod
  def _drawNumbers(cls, painter: QPainter, view: View, look: Look,
                   step: float, axisX: float, axisY: float,
                   framed: bool) -> None:
    """Writes the numbers of the lines of the grid beside the axes, or
    at the nearest edge where an axis is out of view; inside the bottom
    and the left edge of a frame. A number where the name of its axis
    is written is left out."""
    width, height = float(view.getWidth()), float(view.getHeight())
    metrics = painter.fontMetrics()
    rise = metrics.ascent()
    painter.setPen(PlaneLook.getColor(look, 'text'))
    numbers = look['numbers']
    if framed:
      down = height - 6.0
    else:
      down = min(height - 4.0, max(rise + 2.0, axisY + rise + 3.0))
    across, upward = view.findGridLines(step)
    named = look['axes'] != 'None'
    xRoom = width - metrics.horizontalAdvance(look['xName']) - (
        cls.ARROW + 10.0) if named and look['xName'] else width
    yRoom = rise + cls.ARROW + 6.0 if named and look['yName'] else 0.0
    for x in across:
      if not framed and abs(x) < step * 1.0e-9:
        continue
      text = PlaneLook.formatNumber(x, step, numbers)
      left = float(view.toScreenX(x)) + 3.0
      if left + metrics.horizontalAdvance(text) > xRoom:
        continue
      cls._writeText(painter, look, QPointF(left, down), text, framed)
    for y in upward:
      if abs(y) < step * 1.0e-9:
        continue
      if float(view.toScreenY(y)) - 3.0 - rise < yRoom:
        continue
      text = PlaneLook.formatNumber(y, step, numbers)
      wide = metrics.horizontalAdvance(text)
      if framed:
        left = 6.0
      else:
        left = min(width - wide - 4.0, max(4.0, axisX + 4.0))
      cls._writeText(painter, look, QPointF(
          left, float(view.toScreenY(y)) - 3.0), text, framed)
    if not framed and 0.0 <= axisX <= width and 0.0 <= axisY <= height:
      painter.drawText(QPointF(axisX + 4.0, axisY + rise + 3.0), '0')

  @classmethod
  def drawTitle(cls, painter: QPainter, view: View, look: Look) -> None:
    """Writes the title over the middle of the top of the plane; on a
    small box of the color of the paper where the axes are a frame, as
    the numbers are."""
    title = look['title']
    if not title:
      return
    cls.setTextSize(painter, look['textSize'] * cls.TITLE_SCALE, True)
    metrics = painter.fontMetrics()
    wide = metrics.horizontalAdvance(title)
    cls._writeText(painter, look, QPointF((view.getWidth() - wide) / 2.0,
                                          metrics.ascent() + 8.0), title,
                   look['axes'] == 'Frame at the edges')
    cls.setTextSize(painter, look['textSize'])

  @classmethod
  def drawLegend(cls, painter: QPainter, view: View, look: Look,
                 rows: List[LegendRow]) -> None:
    """Draws the legend in its corner: a row for each plot shown, its
    mark ('line', 'area' or 'colors') in its color, and its text."""
    corner = look['legend']
    if corner == 'None' or not rows:
      return
    cls.setTextSize(painter, look['textSize'])
    metrics = painter.fontMetrics()
    line = metrics.height() + 4.0
    mark = 26.0
    wide = max(metrics.horizontalAdvance(text) for _, _, text in rows)
    boxWidth = mark + 8.0 + wide + 16.0
    boxHeight = line * len(rows) + 12.0
    width, height = float(view.getWidth()), float(view.getHeight())
    left = cls.MARGIN if 'left' in corner else (
        width - boxWidth - cls.MARGIN)
    top = cls.MARGIN if corner.startswith('Top') else (
        height - boxHeight - cls.MARGIN)
    if corner.startswith('Top') and look['title']:
      top += metrics.height() * cls.TITLE_SCALE + 8.0
    painter.save()
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setPen(QPen(PlaneLook.getColor(look, 'axis'), 1.0))
    painter.setBrush(PlaneLook.getColor(look, 'box'))
    painter.drawRoundedRect(QRectF(left, top, boxWidth, boxHeight), 6.0,
                            6.0)
    for index, (kind, color, text) in enumerate(rows):
      middle = top + 6.0 + line * index + line / 2.0
      cls._drawMark(painter, kind, color,
                    QRectF(left + 8.0, middle - 6.0, mark, 12.0))
      painter.setPen(PlaneLook.getColor(look, 'text'))
      painter.drawText(QPointF(left + 16.0 + mark,
                               middle + metrics.ascent() / 2.0 - 1.0),
                       text)
    painter.restore()

  @staticmethod
  def _drawMark(painter: QPainter, kind: str, color: QColor,
                room: QRectF) -> None:
    """Draws the mark of a row of the legend into a room: a line, a
    filled box, or a strip of colors for a picture of colors."""
    if kind == 'area':
      faded = QColor(color.red(), color.green(), color.blue(), 110)
      painter.setPen(QPen(color, 1.5))
      painter.setBrush(faded)
      painter.drawRect(room.adjusted(2.0, 0.0, -2.0, 0.0))
      return
    if kind == 'colors':
      painter.setPen(Qt.PenStyle.NoPen)
      parts = 6
      side = room.width() / parts
      for index in range(parts):
        painter.setBrush(QColor.fromHsvF(index / parts, 0.8, 0.95))
        painter.drawRect(QRectF(room.left() + index * side, room.top(),
                                side + 0.5, room.height()))
      return
    pen = QPen(color, 2.5)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    painter.setPen(pen)
    middle = room.center().y()
    painter.drawLine(QLineF(room.left() + 2.0, middle,
                            room.right() - 2.0, middle))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
