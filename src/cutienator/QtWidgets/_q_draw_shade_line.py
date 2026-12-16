"""
Qt's function 'qDrawShadeLine', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QPoint
from ..QtGui import QPainter, QPalette


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QPainter, int, int, int, int, QPalette)
  @overload(QPainter, int, int, int, int, QPalette, bool)
  @overload(QPainter, int, int, int, int, QPalette, bool, int)
  @overload(QPainter, int, int, int, int, QPalette, bool, int, int)
  def qDrawShadeLine(
      p: QPainter,
      x1: int,
      y1: int,
      x2: int,
      y2: int,
      pal: QPalette,
      sunken: bool = True,
      lineWidth: int = 1,
      midLineWidth: int = 0,
  ) -> None:
    """
    Calls Qt's 'void qDrawShadeLine(QPainter *p, int x1, int y1, int x2, int
    y2, const QPalette &pal, bool sunken, int lineWidth, int midLineWidth)':
    draws a shaded line, across or down.

    A line that is neither across nor down is not drawn.

    Qt's own words:
    https://doc.qt.io/qt-6/qdrawutil-h.html#qDrawShadeLine

    Parameters
    ----------

    p : QPainter
      Passed on as the address of its C++ object, which Qt uses for the call
      alone.

    x1 : int
      Passed on as it is.

    y1 : int
      Passed on as it is.

    x2 : int
      Passed on as it is.

    y2 : int
      Passed on as it is.

    pal : QPalette
      Gives the light, the middle and the dark color. Passed on as a value:
      Qt reads the C++ QPalette, which stays Python's own.

    sunken : bool
      Whether it looks pressed in, and not raised. Passed on as it is. May be
      left out, as in Qt: it is then True.

    lineWidth : int
      How wide each line is, in pixels. Passed on as it is. May be left out,
      as in Qt: it is then 1.

    midLineWidth : int
      How wide the line between the two is. Passed on as it is. May be left
      out, as in Qt: it is then 0.
    """
    #  void qDrawShadeLine(QPainter *p, int x1, int y1, int x2, int y2, const
    #      QPalette &pal, bool sunken, int lineWidth, int midLineWidth)
    Rituals.callFrom(
        'QtWidgets', 'ritual_cute_q_draw_shade_line_1',
        CuteMixin._lentAddressOf(p), x1, y1, x2, y2, CuteMixin._valueOf(pal),
        sunken, lineWidth, midLineWidth,
    )

  @staticmethod
  @overload(QPainter, QPoint, QPoint, QPalette)
  @overload(QPainter, QPoint, QPoint, QPalette, bool)
  @overload(QPainter, QPoint, QPoint, QPalette, bool, int)
  @overload(QPainter, QPoint, QPoint, QPalette, bool, int, int)
  def qDrawShadeLine(
      p: QPainter,
      p1: QPoint,
      p2: QPoint,
      pal: QPalette,
      sunken: bool = True,
      lineWidth: int = 1,
      midLineWidth: int = 0,
  ) -> None:
    """
    Calls Qt's 'void qDrawShadeLine(QPainter *p, const QPoint &p1, const
    QPoint &p2, const QPalette &pal, bool sunken, int lineWidth, int
    midLineWidth)': draws a shaded line, across or down.

    A line that is neither across nor down is not drawn.

    Qt's own words:
    https://doc.qt.io/qt-6/qdrawutil-h.html#qDrawShadeLine

    Parameters
    ----------

    p : QPainter
      Passed on as the address of its C++ object, which Qt uses for the call
      alone.

    p1 : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    p2 : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    pal : QPalette
      Gives the light, the middle and the dark color. Passed on as a value:
      Qt reads the C++ QPalette, which stays Python's own.

    sunken : bool
      Whether it looks pressed in, and not raised. Passed on as it is. May be
      left out, as in Qt: it is then True.

    lineWidth : int
      How wide each line is, in pixels. Passed on as it is. May be left out,
      as in Qt: it is then 1.

    midLineWidth : int
      How wide the line between the two is. Passed on as it is. May be left
      out, as in Qt: it is then 0.
    """
    #  void qDrawShadeLine(QPainter *p, const QPoint &p1, const QPoint &p2,
    #      const QPalette &pal, bool sunken, int lineWidth, int midLineWidth)
    Rituals.callFrom(
        'QtWidgets', 'ritual_cute_q_draw_shade_line_2',
        CuteMixin._lentAddressOf(p), CuteMixin._valueOf(p1),
        CuteMixin._valueOf(p2), CuteMixin._valueOf(pal), sunken, lineWidth,
        midLineWidth,
    )


qDrawShadeLine = _Function.qDrawShadeLine
