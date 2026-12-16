"""
Qt's function 'qDrawPlainRect', which belongs to no class.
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
from ..QtCore import QRect
from ..QtGui import QBrush, QColor, QPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QPainter, int, int, int, int, QColor)
  @overload(QPainter, int, int, int, int, QColor, int)
  @overload(QPainter, int, int, int, int, QColor, int, QBrush)
  @overload(QPainter, int, int, int, int, QColor, int, type(None))
  def qDrawPlainRect(
      p: QPainter,
      x: int,
      y: int,
      w: int,
      h: int,
      color: QColor,
      lineWidth: int = 1,
      fill: Optional[QBrush] = None,
  ) -> None:
    """
    Calls Qt's 'void qDrawPlainRect(QPainter *p, int x, int y, int w, int h,
    const QColor &color, int lineWidth, const QBrush *fill)': draws a
    rectangle of one color.

    Qt's own words:
    https://doc.qt.io/qt-6/qdrawutil-h.html#qDrawPlainRect

    Parameters
    ----------

    p : QPainter
      Passed on as the address of its C++ object, which Qt uses for the call
      alone.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    color : QColor
      Of the line. Passed on as a value: Qt reads the C++ QColor, which stays
      Python's own.

    lineWidth : int
      How wide each line is, in pixels. Passed on as it is. May be left out,
      as in Qt: it is then 1.

    fill : Optional[QBrush]
      What the inside is filled with; None for nothing. Passed on as the
      address of its C++ object, which Qt uses for the call alone. None is
      passed on as no object. May be left out, as in Qt: it is then None.
    """
    #  void qDrawPlainRect(QPainter *p, int x, int y, int w, int h, const
    #      QColor &color, int lineWidth, const QBrush *fill)
    Rituals.callFrom(
        'QtWidgets', 'ritual_cute_q_draw_plain_rect_1',
        CuteMixin._lentAddressOf(p), x, y, w, h, CuteMixin._valueOf(color),
        lineWidth, CuteMixin._lentAddressOf(fill),
    )

  @staticmethod
  @overload(QPainter, QRect, QColor)
  @overload(QPainter, QRect, QColor, int)
  @overload(QPainter, QRect, QColor, int, QBrush)
  @overload(QPainter, QRect, QColor, int, type(None))
  def qDrawPlainRect(
      p: QPainter,
      r: QRect,
      color: QColor,
      lineWidth: int = 1,
      fill: Optional[QBrush] = None,
  ) -> None:
    """
    Calls Qt's 'void qDrawPlainRect(QPainter *p, const QRect &r, const QColor
    &color, int lineWidth, const QBrush *fill)': draws a rectangle of one
    color.

    Qt's own words:
    https://doc.qt.io/qt-6/qdrawutil-h.html#qDrawPlainRect

    Parameters
    ----------

    p : QPainter
      Passed on as the address of its C++ object, which Qt uses for the call
      alone.

    r : QRect
      Where, with the lines inside of it. Passed on as a value: Qt reads the
      C++ QRect, which stays Python's own.

    color : QColor
      Of the line. Passed on as a value: Qt reads the C++ QColor, which stays
      Python's own.

    lineWidth : int
      How wide each line is, in pixels. Passed on as it is. May be left out,
      as in Qt: it is then 1.

    fill : Optional[QBrush]
      What the inside is filled with; None for nothing. Passed on as the
      address of its C++ object, which Qt uses for the call alone. None is
      passed on as no object. May be left out, as in Qt: it is then None.
    """
    #  void qDrawPlainRect(QPainter *p, const QRect &r, const QColor &color,
    #      int lineWidth, const QBrush *fill)
    Rituals.callFrom(
        'QtWidgets', 'ritual_cute_q_draw_plain_rect_2',
        CuteMixin._lentAddressOf(p), CuteMixin._valueOf(r),
        CuteMixin._valueOf(color), lineWidth, CuteMixin._lentAddressOf(fill),
    )


qDrawPlainRect = _Function.qDrawPlainRect
