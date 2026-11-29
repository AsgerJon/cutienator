"""Icons draws the icons of Cute Paint with QPainter, so the program needs
no image files."""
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


class Icons:
  """
  The icons of Cute Paint that are not of a tool, drawn with QPainter
  into a square, and what drawing them takes: 'point' finds a point of
  the square by fractions of its sides, so each icon is written once
  for any size, and 'createPen' gives the round pen they are drawn
  with. Each tool draws its own icon; see 'Tool.drawIcon'.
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
  def createPath(rect: QRectF, *corners: float) -> QPainterPath:
    """Gives a closed path through points of a square, each given as two
    fractions, as in 'point'."""
    path = QPainterPath()
    pairs = [corners[i:i + 2] for i in range(0, len(corners), 2)]
    path.moveTo(Icons.point(rect, *pairs[0]))
    for across, down in pairs[1:]:
      path.lineTo(Icons.point(rect, across, down))
    path.closeSubpath()
    return path

  @staticmethod
  def drawSheet(painter: QPainter, rect: QRectF) -> None:
    """Draws a sheet with a folded corner, the sign of a layer."""
    painter.setPen(Icons.createPen())
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawPath(Icons.createPath(
        rect, 0.22, 0.12, 0.62, 0.12, 0.8, 0.3, 0.8, 0.88, 0.22, 0.88))

  @staticmethod
  def drawPlus(painter: QPainter, rect: QRectF) -> None:
    """Draws a small plus at the lower right of a square."""
    painter.setPen(Icons.createPen(Theme.getColor('highlight'), 2.0))
    painter.drawLine(Icons.point(rect, 0.72, 0.56),
                     Icons.point(rect, 0.72, 0.96))
    painter.drawLine(Icons.point(rect, 0.52, 0.76),
                     Icons.point(rect, 0.92, 0.76))

  @staticmethod
  def drawNewLayer(painter: QPainter, rect: QRectF) -> None:
    """Draws the icon of a new layer: a sheet and a plus."""
    Icons.drawSheet(painter, rect)
    Icons.drawPlus(painter, rect)

  @staticmethod
  def drawDuplicate(painter: QPainter, rect: QRectF) -> None:
    """Draws the icon of a copied layer: two sheets."""
    back = QRectF(rect.x() + rect.width() * 0.14, rect.y(),
                  rect.width() * 0.86, rect.height() * 0.86)
    front = QRectF(rect.x(), rect.y() + rect.height() * 0.14,
                   rect.width() * 0.86, rect.height() * 0.86)
    painter.setPen(Icons.createPen(Theme.getColor('muted')))
    painter.drawRoundedRect(back.adjusted(3, 3, -3, -3), 2.0, 2.0)
    painter.setPen(Icons.createPen())
    painter.setBrush(Theme.getColor('base'))
    painter.drawRoundedRect(front.adjusted(3, 3, -3, -3), 2.0, 2.0)

  @staticmethod
  def drawArrow(painter: QPainter, rect: QRectF, upwards: bool) -> None:
    """Draws an arrow up or down, the icons of raising and lowering a
    layer."""
    top, bottom = (0.18, 0.84) if upwards else (0.84, 0.18)
    tip = 0.42 if upwards else 0.6
    painter.setPen(Icons.createPen(width=2.0))
    painter.drawLine(Icons.point(rect, 0.5, top),
                     Icons.point(rect, 0.5, bottom))
    painter.drawLine(Icons.point(rect, 0.5, top),
                     Icons.point(rect, 0.26, tip))
    painter.drawLine(Icons.point(rect, 0.5, top),
                     Icons.point(rect, 0.74, tip))

  @staticmethod
  def drawRaise(painter: QPainter, rect: QRectF) -> None:
    """Draws the icon of raising a layer: an arrow up."""
    Icons.drawArrow(painter, rect, True)

  @staticmethod
  def drawLower(painter: QPainter, rect: QRectF) -> None:
    """Draws the icon of lowering a layer: an arrow down."""
    Icons.drawArrow(painter, rect, False)

  @staticmethod
  def drawMerge(painter: QPainter, rect: QRectF) -> None:
    """Draws the icon of merging a layer down: an arrow onto a bar."""
    painter.setPen(Icons.createPen(width=2.0))
    painter.drawLine(Icons.point(rect, 0.5, 0.14),
                     Icons.point(rect, 0.5, 0.62))
    painter.drawLine(Icons.point(rect, 0.5, 0.62),
                     Icons.point(rect, 0.3, 0.42))
    painter.drawLine(Icons.point(rect, 0.5, 0.62),
                     Icons.point(rect, 0.7, 0.42))
    painter.setPen(Icons.createPen(Theme.getColor('highlight'), 2.4))
    painter.drawLine(Icons.point(rect, 0.18, 0.84),
                     Icons.point(rect, 0.82, 0.84))

  @staticmethod
  def drawDelete(painter: QPainter, rect: QRectF) -> None:
    """Draws the icon of deleting a layer: a bin."""
    painter.setPen(Icons.createPen())
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawPath(Icons.createPath(
        rect, 0.28, 0.3, 0.72, 0.3, 0.66, 0.88, 0.34, 0.88))
    painter.drawLine(Icons.point(rect, 0.18, 0.22),
                     Icons.point(rect, 0.82, 0.22))
    painter.drawLine(Icons.point(rect, 0.42, 0.12),
                     Icons.point(rect, 0.58, 0.12))
    for across in (0.43, 0.57):
      painter.drawLine(Icons.point(rect, across, 0.42),
                       Icons.point(rect, across, 0.76))

  @staticmethod
  def drawEye(painter: QPainter, rect: QRectF, isOpen: bool) -> None:
    """Draws an eye, open for a layer that is shown, and shut for one
    that is hidden."""
    if not isOpen:
      painter.setPen(Icons.createPen(Theme.getColor('muted')))
      painter.drawLine(Icons.point(rect, 0.2, 0.55),
                       Icons.point(rect, 0.8, 0.55))
      return
    path = QPainterPath()
    path.moveTo(Icons.point(rect, 0.1, 0.5))
    path.quadTo(Icons.point(rect, 0.5, 0.1), Icons.point(rect, 0.9, 0.5))
    path.quadTo(Icons.point(rect, 0.5, 0.9), Icons.point(rect, 0.1, 0.5))
    painter.setPen(Icons.createPen())
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawPath(path)
    painter.setBrush(Theme.getColor('icon'))
    painter.drawEllipse(Icons.point(rect, 0.5, 0.5),
                        rect.width() * 0.12, rect.height() * 0.12)

  @staticmethod
  def drawSwap(painter: QPainter, rect: QRectF) -> None:
    """Draws the icon of swapping the two colors: a bent arrow with a
    head at each end."""
    path = QPainterPath()
    path.moveTo(Icons.point(rect, 0.2, 0.3))
    path.quadTo(Icons.point(rect, 0.75, 0.25), Icons.point(rect, 0.7, 0.8))
    painter.setPen(Icons.createPen(width=1.3))
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawPath(path)
    for tip, one, two in (((0.2, 0.3), (0.38, 0.14), (0.38, 0.44)),
                          ((0.7, 0.8), (0.54, 0.62), (0.86, 0.62))):
      painter.drawLine(Icons.point(rect, *tip), Icons.point(rect, *one))
      painter.drawLine(Icons.point(rect, *tip), Icons.point(rect, *two))

  @staticmethod
  def drawReset(painter: QPainter, rect: QRectF) -> None:
    """Draws the icon of black on white again: two small squares."""
    painter.setPen(Icons.createPen(Theme.getColor('muted'), 1.0))
    painter.setBrush(QColor(255, 255, 255))
    painter.drawRect(QRectF(Icons.point(rect, 0.38, 0.38),
                            Icons.point(rect, 0.92, 0.92)))
    painter.setBrush(QColor(0, 0, 0))
    painter.drawRect(QRectF(Icons.point(rect, 0.08, 0.08),
                            Icons.point(rect, 0.62, 0.62)))

  @staticmethod
  def createAppIcon(size: int = 64) -> QIcon:
    """Gives the icon of the window: a stroke of paint, pink fading into
    blue, on a dark tile."""
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    tile = QRectF(2, 2, size - 4, size - 4)
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(44, 44, 52))
    painter.drawRoundedRect(tile, size * 0.2, size * 0.2)
    gradient = QLinearGradient(Icons.point(tile, 0.15, 0.8),
                               Icons.point(tile, 0.85, 0.2))
    gradient.setColorAt(0.0, Theme.getColor('highlight'))
    gradient.setColorAt(1.0, QColor(110, 190, 250))
    stroke = QPainterPath()
    stroke.moveTo(Icons.point(tile, 0.18, 0.74))
    stroke.cubicTo(Icons.point(tile, 0.35, 0.2),
                   Icons.point(tile, 0.6, 0.95),
                   Icons.point(tile, 0.82, 0.28))
    painter.setPen(QPen(QBrush(gradient), size * 0.13,
                        Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap,
                        Qt.PenJoinStyle.RoundJoin))
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawPath(stroke)
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(255, 255, 255))
    painter.drawEllipse(Icons.point(tile, 0.8, 0.72), size * 0.05,
                        size * 0.05)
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
