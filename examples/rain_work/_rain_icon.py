"""RainIcon draws the icon of RainWork: drops of rain falling along a
curve."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

from cutienator.QtCore import QPointF, QRectF, Qt
from cutienator.QtGui import QColor, QIcon, QPainter, QPainterPath, QPen
from cutienator.QtGui import QPixmap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  pass


class RainIcon:
  """
  The icon of RainWork, drawn once by QPainter: a dark rounded square,
  the axes, and drops of rain on a sine curve; 'regn' in Danish is both
  rain and reckoning.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def createAppIcon(side: int = 64) -> QIcon:
    """Gives the icon, drawn on a square of a side in pixels."""
    pixmap = QPixmap(side, side)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    unit = side / 64.0
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(38, 38, 42))
    painter.drawRoundedRect(QRectF(2 * unit, 2 * unit, 60 * unit,
                                   60 * unit), 12 * unit, 12 * unit)
    painter.setPen(QPen(QColor(138, 138, 146), 1.5 * unit))
    painter.drawLine(QPointF(8 * unit, 34 * unit),
                     QPointF(56 * unit, 34 * unit))
    painter.drawLine(QPointF(14 * unit, 8 * unit),
                     QPointF(14 * unit, 56 * unit))
    curve = QPainterPath()
    for step in range(49):
      x = 8.0 + step
      y = 34.0 - 14.0 * math.sin((x - 14.0) / 7.0)
      if step:
        curve.lineTo(x * unit, y * unit)
      else:
        curve.moveTo(x * unit, y * unit)
    painter.setPen(QPen(QColor(226, 108, 154), 3.0 * unit))
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawPath(curve)
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(112, 162, 240))
    for x in (20.0, 31.0, 42.0, 52.0):
      y = 34.0 - 14.0 * math.sin((x - 14.0) / 7.0) - 9.0
      RainIcon._drawDrop(painter, x * unit, y * unit, 3.2 * unit)
    painter.end()
    return QIcon(pixmap)

  @staticmethod
  def _drawDrop(painter: QPainter, x: float, y: float,
                radius: float) -> None:
    """Draws a drop of rain, its round end at a point."""
    drop = QPainterPath()
    drop.moveTo(x, y - 2.6 * radius)
    drop.quadTo(x + radius, y - radius, x + radius, y)
    drop.quadTo(x + radius, y + radius, x, y + radius)
    drop.quadTo(x - radius, y + radius, x - radius, y)
    drop.quadTo(x - radius, y - radius, x, y - 2.6 * radius)
    painter.drawPath(drop)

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
