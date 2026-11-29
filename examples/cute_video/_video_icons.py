"""VideoIcons draws the icons of Cute Video with QPainter, so the program
needs no image files."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QPointF, QRectF, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QIcon, QLinearGradient
from cutienator.QtGui import QPainter, QPainterPath, QPen, QPixmap

from ..cute_kit import Theme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class VideoIcons:
  """
  The icons of Cute Video, each drawn with QPainter into a square: those
  of the transport, of the media and of the timeline, and the icon of
  the window. 'point' finds a point of the square by fractions of its
  sides, so each icon is written once for any size.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def point(rect: QRectF, across: float, down: float) -> QPointF:
    """Gives the point of a square at fractions of its width and its
    height, from its top left corner."""
    return QPointF(rect.x() + across * rect.width(),
                   rect.y() + down * rect.height())

  @staticmethod
  def createPen(color: Optional[QColor] = None,
                width: float = 1.6) -> QPen:
    """Gives a round pen of a color, the color of icons when none is
    given."""
    if color is None:
      color = Theme.getColor('icon')
    return QPen(color, width, Qt.PenStyle.SolidLine,
                Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)

  @staticmethod
  def fillShape(painter: QPainter, rect: QRectF, *corners: float,
                color: Optional[QColor] = None) -> None:
    """Fills the shape through points of a square, each given as two
    fractions, as in 'point'."""
    path = QPainterPath()
    pairs = [corners[i:i + 2] for i in range(0, len(corners), 2)]
    path.moveTo(VideoIcons.point(rect, *pairs[0]))
    for across, down in pairs[1:]:
      path.lineTo(VideoIcons.point(rect, across, down))
    path.closeSubpath()
    painter.fillPath(path, QBrush(color or Theme.getColor('icon')))

  @staticmethod
  def drawPlay(painter: QPainter, rect: QRectF) -> None:
    """Draws a triangle pointing right."""
    VideoIcons.fillShape(painter, rect, 0.28, 0.16, 0.84, 0.5, 0.28, 0.84,
                         color=Theme.getColor('highlight'))

  @staticmethod
  def drawPause(painter: QPainter, rect: QRectF) -> None:
    """Draws two upright bars."""
    for left in (0.24, 0.58):
      VideoIcons.fillShape(painter, rect, left, 0.18, left + 0.18, 0.18,
                           left + 0.18, 0.82, left, 0.82,
                           color=Theme.getColor('highlight'))

  @staticmethod
  def drawToStart(painter: QPainter, rect: QRectF) -> None:
    """Draws a bar and a triangle pointing left."""
    VideoIcons.fillShape(painter, rect, 0.18, 0.2, 0.3, 0.2, 0.3, 0.8,
                         0.18, 0.8)
    VideoIcons.fillShape(painter, rect, 0.84, 0.2, 0.36, 0.5, 0.84, 0.8)

  @staticmethod
  def drawToEnd(painter: QPainter, rect: QRectF) -> None:
    """Draws a triangle pointing right and a bar."""
    VideoIcons.fillShape(painter, rect, 0.16, 0.2, 0.64, 0.5, 0.16, 0.8)
    VideoIcons.fillShape(painter, rect, 0.7, 0.2, 0.82, 0.2, 0.82, 0.8,
                         0.7, 0.8)

  @staticmethod
  def drawStepBack(painter: QPainter, rect: QRectF) -> None:
    """Draws a small triangle pointing left, and a bar."""
    VideoIcons.fillShape(painter, rect, 0.66, 0.24, 0.3, 0.5, 0.66, 0.76)
    VideoIcons.fillShape(painter, rect, 0.72, 0.24, 0.8, 0.24, 0.8, 0.76,
                         0.72, 0.76)

  @staticmethod
  def drawStepForward(painter: QPainter, rect: QRectF) -> None:
    """Draws a bar, and a small triangle pointing right."""
    VideoIcons.fillShape(painter, rect, 0.2, 0.24, 0.28, 0.24, 0.28, 0.76,
                         0.2, 0.76)
    VideoIcons.fillShape(painter, rect, 0.34, 0.24, 0.7, 0.5, 0.34, 0.76)

  @staticmethod
  def drawFilm(painter: QPainter, rect: QRectF) -> None:
    """Draws a strip of film."""
    painter.setPen(VideoIcons.createPen(width=1.3))
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawRoundedRect(QRectF(VideoIcons.point(rect, 0.12, 0.2),
                                   VideoIcons.point(rect, 0.88, 0.8)),
                            2.0, 2.0)
    for across in (0.24, 0.42, 0.6, 0.78):
      for down in (0.28, 0.72):
        painter.drawPoint(VideoIcons.point(rect, across, down))

  @staticmethod
  def drawImport(painter: QPainter, rect: QRectF) -> None:
    """Draws a strip of film with an arrow into it."""
    VideoIcons.drawFilm(painter, rect)
    painter.setPen(VideoIcons.createPen(Theme.getColor('highlight'), 2.0))
    painter.drawLine(VideoIcons.point(rect, 0.5, 0.36),
                     VideoIcons.point(rect, 0.5, 0.64))
    painter.drawLine(VideoIcons.point(rect, 0.5, 0.64),
                     VideoIcons.point(rect, 0.38, 0.52))
    painter.drawLine(VideoIcons.point(rect, 0.5, 0.64),
                     VideoIcons.point(rect, 0.62, 0.52))

  @staticmethod
  def drawAdd(painter: QPainter, rect: QRectF) -> None:
    """Draws a strip of film with a plus on it."""
    VideoIcons.drawFilm(painter, rect)
    painter.setPen(VideoIcons.createPen(Theme.getColor('highlight'), 2.0))
    painter.drawLine(VideoIcons.point(rect, 0.5, 0.36),
                     VideoIcons.point(rect, 0.5, 0.64))
    painter.drawLine(VideoIcons.point(rect, 0.36, 0.5),
                     VideoIcons.point(rect, 0.64, 0.5))

  @staticmethod
  def drawTitle(painter: QPainter, rect: QRectF) -> None:
    """Draws a large letter T."""
    font = QFont()
    font.setBold(True)
    font.setPixelSize(max(6, int(rect.height() * 0.9)))
    painter.setFont(font)
    painter.setPen(Theme.getColor('icon'))
    painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, 'T')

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

  @staticmethod
  def createAppIcon(size: int = 64) -> QIcon:
    """Gives the icon of the window: a play triangle, pink fading into
    blue, on a dark tile with the holes of film."""
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    tile = QRectF(2, 2, size - 4, size - 4)
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(44, 44, 52))
    painter.drawRoundedRect(tile, size * 0.2, size * 0.2)
    painter.setBrush(QColor(90, 90, 104))
    for across in (0.16, 0.36, 0.56, 0.76):
      for down in (0.1, 0.82):
        painter.drawRect(QRectF(VideoIcons.point(tile, across, down),
                                VideoIcons.point(tile, across + 0.1,
                                                 down + 0.08)))
    gradient = QLinearGradient(VideoIcons.point(tile, 0.3, 0.25),
                               VideoIcons.point(tile, 0.8, 0.75))
    gradient.setColorAt(0.0, Theme.getColor('highlight'))
    gradient.setColorAt(1.0, QColor(110, 190, 250))
    path = QPainterPath()
    path.moveTo(VideoIcons.point(tile, 0.34, 0.26))
    path.lineTo(VideoIcons.point(tile, 0.78, 0.5))
    path.lineTo(VideoIcons.point(tile, 0.34, 0.74))
    path.closeSubpath()
    painter.fillPath(path, QBrush(gradient))
    painter.end()
    return QIcon(pixmap)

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
