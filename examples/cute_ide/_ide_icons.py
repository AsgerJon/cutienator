"""IdeIcons draws the icons of Cute IDE."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QPointF, QRectF, Qt
from cutienator.QtGui import QBrush, QColor, QIcon, QLinearGradient
from cutienator.QtGui import QPainter, QPainterPath, QPen, QPixmap

from ..cute_kit import Theme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class IdeIcons:
  """
  The icons of Cute IDE, drawn by QPainter, so no files of pictures go
  with it: each 'draw' function draws one in a square, for 'IconStrip',
  and 'createAppIcon' gives the icon of the window.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def point(rect: QRectF, across: float, down: float) -> QPointF:
    """Gives a point of a square, as fractions of its width and
    height."""
    return QPointF(rect.left() + across * rect.width(),
                   rect.top() + down * rect.height())

  @staticmethod
  def createPen(color: Optional[QColor] = None, width: float = 1.6) -> QPen:
    """Gives a round pen of a color, the color of icons when none is
    given."""
    if color is None:
      color = Theme.getColor('icon')
    return QPen(color, width, Qt.PenStyle.SolidLine,
                Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)

  @staticmethod
  def fillShape(painter: QPainter, rect: QRectF, color: QColor,
                *corners: float) -> None:
    """Fills the shape through points of a square, each two
    fractions."""
    path = QPainterPath()
    pairs = [corners[i:i + 2] for i in range(0, len(corners), 2)]
    path.moveTo(IdeIcons.point(rect, *pairs[0]))
    for across, down in pairs[1:]:
      path.lineTo(IdeIcons.point(rect, across, down))
    path.closeSubpath()
    painter.fillPath(path, color)

  @staticmethod
  def drawRun(painter: QPainter, rect: QRectF) -> None:
    """Draws a green triangle pointing right."""
    IdeIcons.fillShape(painter, rect, Theme.getColor('green'),
                       0.28, 0.18, 0.82, 0.5, 0.28, 0.82)

  @staticmethod
  def drawStop(painter: QPainter, rect: QRectF) -> None:
    """Draws a red square."""
    IdeIcons.fillShape(painter, rect, Theme.getColor('red'),
                       0.26, 0.26, 0.74, 0.26, 0.74, 0.74, 0.26, 0.74)

  @staticmethod
  def drawRerun(painter: QPainter, rect: QRectF) -> None:
    """Draws an arrow going round."""
    painter.setPen(IdeIcons.createPen(Theme.getColor('green'), 2.0))
    painter.setBrush(Qt.BrushStyle.NoBrush)
    circle = QRectF(IdeIcons.point(rect, 0.24, 0.24),
                    IdeIcons.point(rect, 0.76, 0.76))
    painter.drawArc(circle, 60 * 16, 290 * 16)
    IdeIcons.fillShape(painter, rect, Theme.getColor('green'),
                       0.56, 0.08, 0.8, 0.26, 0.54, 0.38)

  @staticmethod
  def drawClear(painter: QPainter, rect: QRectF) -> None:
    """Draws a circle crossed out."""
    painter.setPen(IdeIcons.createPen())
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawEllipse(QRectF(IdeIcons.point(rect, 0.24, 0.24),
                               IdeIcons.point(rect, 0.76, 0.76)))
    painter.drawLine(IdeIcons.point(rect, 0.34, 0.66),
                     IdeIcons.point(rect, 0.66, 0.34))

  @staticmethod
  def drawFind(painter: QPainter, rect: QRectF) -> None:
    """Draws a magnifying glass."""
    painter.setPen(IdeIcons.createPen(None, 2.0))
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawEllipse(QRectF(IdeIcons.point(rect, 0.22, 0.22),
                               IdeIcons.point(rect, 0.62, 0.62)))
    painter.drawLine(IdeIcons.point(rect, 0.58, 0.58),
                     IdeIcons.point(rect, 0.8, 0.8))

  @staticmethod
  def drawCollapse(painter: QPainter, rect: QRectF) -> None:
    """Draws two arrows pointing at each other."""
    painter.setPen(IdeIcons.createPen())
    for top, bottom in ((0.18, 0.4), (0.82, 0.6)):
      painter.drawLine(IdeIcons.point(rect, 0.3, top),
                       IdeIcons.point(rect, 0.5, bottom))
      painter.drawLine(IdeIcons.point(rect, 0.7, top),
                       IdeIcons.point(rect, 0.5, bottom))

  @staticmethod
  def drawFollow(painter: QPainter, rect: QRectF) -> None:
    """Draws a target: the file shown, found in the tree."""
    painter.setPen(IdeIcons.createPen())
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawEllipse(QRectF(IdeIcons.point(rect, 0.22, 0.22),
                               IdeIcons.point(rect, 0.78, 0.78)))
    painter.setBrush(Theme.getColor('highlight'))
    painter.setPen(Qt.PenStyle.NoPen)
    painter.drawEllipse(QRectF(IdeIcons.point(rect, 0.42, 0.42),
                               IdeIcons.point(rect, 0.58, 0.58)))

  @staticmethod
  def drawDebug(painter: QPainter, rect: QRectF) -> None:
    """Draws a bug: a green body, its head and six legs."""
    green = Theme.getColor('green')
    painter.setPen(IdeIcons.createPen(green, 1.4))
    for down in (0.42, 0.56, 0.7):
      painter.drawLine(IdeIcons.point(rect, 0.18, down),
                       IdeIcons.point(rect, 0.82, down))
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QBrush(green))
    painter.drawEllipse(QRectF(IdeIcons.point(rect, 0.32, 0.32),
                               IdeIcons.point(rect, 0.68, 0.86)))
    painter.drawEllipse(QRectF(IdeIcons.point(rect, 0.39, 0.14),
                               IdeIcons.point(rect, 0.61, 0.36)))

  @staticmethod
  def drawResume(painter: QPainter, rect: QRectF) -> None:
    """Draws a bar and a green triangle: go on to the next breakpoint."""
    green = Theme.getColor('green')
    IdeIcons.fillShape(painter, rect, green, 0.2, 0.2, 0.32, 0.2, 0.32,
                       0.8, 0.2, 0.8)
    IdeIcons.fillShape(painter, rect, green, 0.42, 0.18, 0.84, 0.5, 0.42,
                       0.82)

  @staticmethod
  def drawPause(painter: QPainter, rect: QRectF) -> None:
    """Draws two bars."""
    color = Theme.getColor('yellow')
    for left in (0.26, 0.56):
      IdeIcons.fillShape(painter, rect, color, left, 0.2, left + 0.18, 0.2,
                         left + 0.18, 0.8, left, 0.8)

  @staticmethod
  def drawStepOver(painter: QPainter, rect: QRectF) -> None:
    """Draws an arrow arching over a line: the next line here."""
    blue = Theme.getColor('blue')
    painter.setPen(IdeIcons.createPen(blue, 1.8))
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawArc(QRectF(IdeIcons.point(rect, 0.18, 0.22),
                           IdeIcons.point(rect, 0.78, 0.82)), 0, 180 * 16)
    IdeIcons.fillShape(painter, rect, blue, 0.66, 0.5, 0.9, 0.5, 0.78, 0.66)
    painter.setPen(IdeIcons.createPen(None, 1.8))
    painter.drawLine(IdeIcons.point(rect, 0.18, 0.84),
                     IdeIcons.point(rect, 0.82, 0.84))

  @staticmethod
  def drawStepInto(painter: QPainter, rect: QRectF) -> None:
    """Draws an arrow going down onto a line: into the call."""
    blue = Theme.getColor('blue')
    painter.setPen(IdeIcons.createPen(blue, 1.8))
    painter.drawLine(IdeIcons.point(rect, 0.5, 0.14),
                     IdeIcons.point(rect, 0.5, 0.56))
    IdeIcons.fillShape(painter, rect, blue, 0.32, 0.5, 0.68, 0.5, 0.5, 0.72)
    painter.setPen(IdeIcons.createPen(None, 1.8))
    painter.drawLine(IdeIcons.point(rect, 0.18, 0.84),
                     IdeIcons.point(rect, 0.82, 0.84))

  @staticmethod
  def drawStepOut(painter: QPainter, rect: QRectF) -> None:
    """Draws an arrow going up from a line: out of the function."""
    blue = Theme.getColor('blue')
    painter.setPen(IdeIcons.createPen(blue, 1.8))
    painter.drawLine(IdeIcons.point(rect, 0.5, 0.78),
                     IdeIcons.point(rect, 0.5, 0.36))
    IdeIcons.fillShape(painter, rect, blue, 0.32, 0.4, 0.68, 0.4, 0.5, 0.16)
    painter.setPen(IdeIcons.createPen(None, 1.8))
    painter.drawLine(IdeIcons.point(rect, 0.18, 0.86),
                     IdeIcons.point(rect, 0.82, 0.86))

  @staticmethod
  def createAppIcon(size: int = 64) -> QIcon:
    """Gives the icon of the window: two angle brackets, pink fading
    into blue, round a bar of a cursor, on a dark tile."""
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    tile = QRectF(2, 2, size - 4, size - 4)
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(40, 40, 48))
    painter.drawRoundedRect(tile, size * 0.2, size * 0.2)
    gradient = QLinearGradient(IdeIcons.point(tile, 0.15, 0.2),
                               IdeIcons.point(tile, 0.85, 0.8))
    gradient.setColorAt(0.0, Theme.getColor('highlight'))
    gradient.setColorAt(1.0, Theme.getColor('blue'))
    pen = QPen(QBrush(gradient), size * 0.085, Qt.PenStyle.SolidLine,
               Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
    painter.setPen(pen)
    painter.drawLine(IdeIcons.point(tile, 0.36, 0.28),
                     IdeIcons.point(tile, 0.18, 0.5))
    painter.drawLine(IdeIcons.point(tile, 0.18, 0.5),
                     IdeIcons.point(tile, 0.36, 0.72))
    painter.drawLine(IdeIcons.point(tile, 0.64, 0.28),
                     IdeIcons.point(tile, 0.82, 0.5))
    painter.drawLine(IdeIcons.point(tile, 0.82, 0.5),
                     IdeIcons.point(tile, 0.64, 0.72))
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(236, 236, 240))
    painter.drawRect(QRectF(IdeIcons.point(tile, 0.47, 0.3),
                            IdeIcons.point(tile, 0.53, 0.7)))
    painter.end()
    return QIcon(pixmap)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
