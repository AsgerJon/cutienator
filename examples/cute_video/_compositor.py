"""Compositor draws the picture of a project of Cute Video at a time: the
clip shown, faded, and the titles over it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QPointF, QRectF, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QFontMetrics, QPainter
from cutienator.QtGui import QPainterPath, QPen

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Optional

  from cutienator.QtGui import QImage

  from ._clip import Clip
  from ._project import Project


class Compositor:
  """
  Draws the picture of a project at a time into a rectangle: black, the
  clip of the video track shown then, kept whole and in the middle, as
  faded as its fades say, and each title over it, outlined so it reads
  on any picture. The preview and the export draw with it alike, so the
  file looks as the preview did.

  It is handed the frames of video clips, as the 'Transport' or the
  'Exporter' has them; a still image it takes from its file.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def fit(width: int, height: int, rect: QRectF) -> QRectF:
    """Gives the largest rectangle of the shape of a picture that fits in
    another, in its middle."""
    scale = min(rect.width() / max(1, width), rect.height() / max(1, height))
    shown = QRectF(0, 0, width * scale, height * scale)
    shown.moveCenter(rect.center())
    return shown

  @staticmethod
  def _drawTitle(painter: QPainter, rect: QRectF, clip: Clip,
                 at: float) -> None:
    """Draws a title: its text in the middle across, at its height, with
    a dark outline, as faded as its fades say."""
    font = QFont()
    font.setBold(True)
    font.setPixelSize(max(4, int(rect.height() * clip.getTextSize() / 100)))
    metrics = QFontMetrics(font)
    text = clip.getText()
    across = rect.x() + (rect.width() - metrics.horizontalAdvance(text)) / 2
    down = rect.y() + rect.height() * clip.getTextHeight() / 100.0
    path = QPainterPath()
    path.addText(QPointF(across, down), font, text)
    painter.save()
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setOpacity(clip.getOpacity(at))
    outline = QPen(QBrush(QColor(0, 0, 0, 200)), font.pixelSize() / 8.0,
                   Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap,
                   Qt.PenJoinStyle.RoundJoin)
    painter.strokePath(path, outline)
    painter.fillPath(path, QBrush(QColor.fromRgba(clip.getTextColor())))
    painter.restore()

  @classmethod
  def paint(cls, painter: QPainter, rect: QRectF, project: Project,
            at: float, frames: Dict[Clip, QImage]) -> None:
    """Draws the picture of a project at a time into a rectangle, with
    the frames of video clips handed."""
    painter.fillRect(rect, QColor(0, 0, 0))
    clip = project.getPictureAt(at)
    image = None  # type: Optional[QImage]
    if clip is not None:
      if clip.getKind() == 'image':
        image = clip.getMedia().getImage()
      else:
        image = frames.get(clip)
    if image is not None and not image.isNull():
      painter.save()
      painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
      painter.setOpacity(clip.getOpacity(at))
      painter.drawImage(cls.fit(image.width(), image.height(), rect), image)
      painter.restore()
    for title in project.getTitlesAt(at):
      cls._drawTitle(painter, rect, title, at)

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
