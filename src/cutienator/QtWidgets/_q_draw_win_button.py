"""
Qt's function 'qDrawWinButton', which belongs to no class.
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
from ..QtGui import QBrush, QPainter, QPalette

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QPainter, int, int, int, int, QPalette)
  @overload(QPainter, int, int, int, int, QPalette, bool)
  @overload(QPainter, int, int, int, int, QPalette, bool, QBrush)
  @overload(QPainter, int, int, int, int, QPalette, bool, type(None))
  def qDrawWinButton(
      p: QPainter,
      x: int,
      y: int,
      w: int,
      h: int,
      pal: QPalette,
      sunken: bool = False,
      fill: Optional[QBrush] = None,
  ) -> None:
    """
    Calls Qt's 'void qDrawWinButton(QPainter *p, int x, int y, int w, int h,
    const QPalette &pal, bool sunken, const QBrush *fill)': draws a button as
    the older Windows had it.

    Qt's own words:
    https://doc.qt.io/qt-6/qdrawutil-h.html#qDrawWinButton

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

    pal : QPalette
      Gives the light, the middle and the dark color. Passed on as a value:
      Qt reads the C++ QPalette, which stays Python's own.

    sunken : bool
      Whether it looks pressed in, and not raised. Passed on as it is. May be
      left out, as in Qt: it is then False.

    fill : Optional[QBrush]
      What the inside is filled with; None for nothing. Passed on as the
      address of its C++ object, which Qt uses for the call alone. None is
      passed on as no object. May be left out, as in Qt: it is then None.
    """
    #  void qDrawWinButton(QPainter *p, int x, int y, int w, int h, const
    #      QPalette &pal, bool sunken, const QBrush *fill)
    Rituals.callFrom(
        'QtWidgets', 'ritual_cute_q_draw_win_button_1',
        CuteMixin._lentAddressOf(p), x, y, w, h, CuteMixin._valueOf(pal),
        sunken, CuteMixin._lentAddressOf(fill),
    )

  @staticmethod
  @overload(QPainter, QRect, QPalette)
  @overload(QPainter, QRect, QPalette, bool)
  @overload(QPainter, QRect, QPalette, bool, QBrush)
  @overload(QPainter, QRect, QPalette, bool, type(None))
  def qDrawWinButton(
      p: QPainter,
      r: QRect,
      pal: QPalette,
      sunken: bool = False,
      fill: Optional[QBrush] = None,
  ) -> None:
    """
    Calls Qt's 'void qDrawWinButton(QPainter *p, const QRect &r, const
    QPalette &pal, bool sunken, const QBrush *fill)': draws a button as the
    older Windows had it.

    Qt's own words:
    https://doc.qt.io/qt-6/qdrawutil-h.html#qDrawWinButton

    Parameters
    ----------

    p : QPainter
      Passed on as the address of its C++ object, which Qt uses for the call
      alone.

    r : QRect
      Where, with the lines inside of it. Passed on as a value: Qt reads the
      C++ QRect, which stays Python's own.

    pal : QPalette
      Gives the light, the middle and the dark color. Passed on as a value:
      Qt reads the C++ QPalette, which stays Python's own.

    sunken : bool
      Whether it looks pressed in, and not raised. Passed on as it is. May be
      left out, as in Qt: it is then False.

    fill : Optional[QBrush]
      What the inside is filled with; None for nothing. Passed on as the
      address of its C++ object, which Qt uses for the call alone. None is
      passed on as no object. May be left out, as in Qt: it is then None.
    """
    #  void qDrawWinButton(QPainter *p, const QRect &r, const QPalette &pal,
    #      bool sunken, const QBrush *fill)
    Rituals.callFrom(
        'QtWidgets', 'ritual_cute_q_draw_win_button_2',
        CuteMixin._lentAddressOf(p), CuteMixin._valueOf(r),
        CuteMixin._valueOf(pal), sunken, CuteMixin._lentAddressOf(fill),
    )


qDrawWinButton = _Function.qDrawWinButton
