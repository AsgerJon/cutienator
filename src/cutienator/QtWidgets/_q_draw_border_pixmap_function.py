"""
Qt's function 'qDrawBorderPixmap', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QMargins, QRect
from ..QtGui import QPainter, QPixmap
from . import QTileRules

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QPainter, QRect, QMargins, QPixmap)
  def qDrawBorderPixmap(
      painter: QPainter,
      target: QRect,
      margins: QMargins,
      pixmap: QPixmap,
  ) -> None:
    """
    Calls Qt's 'void qDrawBorderPixmap(QPainter *painter, const QRect
    &target, const QMargins &margins, const QPixmap &pixmap)': draws a
    picture as a frame: its corners as they are, its sides and its middle
    made to fit.

    Qt's own words:
    https://doc.qt.io/qt-6/qdrawutil-h.html#qDrawBorderPixmap

    Parameters
    ----------

    painter : QPainter
      Passed on as the address of its C++ object, which Qt uses for the call
      alone.

    target : QRect
      Where the frame is drawn. Passed on as a value: Qt reads the C++ QRect,
      which stays Python's own.

    margins : QMargins
      How wide its sides are, in the picture as well. Passed on as a value:
      Qt reads the C++ QMargins, which stays Python's own.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.
    """
    #  void qDrawBorderPixmap(QPainter *painter, const QRect &target, const
    #      QMargins &margins, const QPixmap &pixmap)
    Rituals.callFrom(
        'QtWidgets', 'ritual_cute_q_draw_border_pixmap_1',
        CuteMixin._lentAddressOf(painter), CuteMixin._valueOf(target),
        CuteMixin._valueOf(margins), CuteMixin._valueOf(pixmap),
    )

  @staticmethod
  @overload(QPainter, QRect, QMargins, QPixmap, QRect, QMargins)
  @overload(QPainter, QRect, QMargins, QPixmap, QRect, QMargins, QTileRules)
  @overload(QPainter, QRect, QMargins, QPixmap, QRect, QMargins, type(None))
  def qDrawBorderPixmap(
      painter: QPainter,
      targetRect: QRect,
      targetMargins: QMargins,
      pixmap: QPixmap,
      sourceRect: QRect,
      sourceMargins: QMargins,
      rules: Optional[QTileRules] = None,
  ) -> None:
    """
    Calls Qt's 'void qDrawBorderPixmap(QPainter *painter, const QRect
    &targetRect, const QMargins &targetMargins, const QPixmap &pixmap, const
    QRect &sourceRect, const QMargins &sourceMargins, const QTileRules
    &rules)': draws a picture as a frame: its corners as they are, its sides
    and its middle made to fit.

    Qt's own words:
    https://doc.qt.io/qt-6/qdrawutil-h.html#qDrawBorderPixmap

    Parameters
    ----------

    painter : QPainter
      Passed on as the address of its C++ object, which Qt uses for the call
      alone.

    targetRect : QRect
      Where the frame is drawn. Passed on as a value: Qt reads the C++ QRect,
      which stays Python's own.

    targetMargins : QMargins
      How wide its sides are. Passed on as a value: Qt reads the C++
      QMargins, which stays Python's own.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    sourceRect : QRect
      The part of the picture taken. Passed on as a value: Qt reads the C++
      QRect, which stays Python's own.

    sourceMargins : QMargins
      How wide the sides are in the picture. Passed on as a value: Qt reads
      the C++ QMargins, which stays Python's own.

    rules : Optional[QTileRules]
      Whether a side is stretched or repeated; None for stretched. Passed on
      as the address of its C++ object, which Qt uses for the call alone.
      None is passed on as no object. May be left out, as in Qt: it is then
      None.
    """
    #  void qDrawBorderPixmap(QPainter *painter, const QRect &targetRect,
    #      const QMargins &targetMargins, const QPixmap &pixmap, const QRect
    #      &sourceRect, const QMargins &sourceMargins, const QTileRules
    #      &rules)
    Rituals.callFrom(
        'QtWidgets', 'ritual_cute_q_draw_border_pixmap_2',
        CuteMixin._lentAddressOf(painter), CuteMixin._valueOf(targetRect),
        CuteMixin._valueOf(targetMargins), CuteMixin._valueOf(pixmap),
        CuteMixin._valueOf(sourceRect), CuteMixin._valueOf(sourceMargins),
        CuteMixin._lentAddressOf(rules),
    )


qDrawBorderPixmap = _Function.qDrawBorderPixmap
