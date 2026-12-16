"""
Qt's function 'qRgba', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(int, int, int, int)
  def qRgba(r: int, g: int, b: int, a: int) -> int:
    """
    Calls Qt's 'QRgb qRgba(int r, int g, int b, int a)': a color as one
    number, 0xAARRGGBB.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolor.html#qRgba

    Parameters
    ----------

    r : int
      From 0 to 255; of another number Qt takes the last 8 bits. Passed on as
      it is.

    g : int
      From 0 to 255; of another number Qt takes the last 8 bits. Passed on as
      it is.

    b : int
      From 0 to 255; of another number Qt takes the last 8 bits. Passed on as
      it is.

    a : int
      From 0 to 255; of another number Qt takes the last 8 bits. Passed on as
      it is.

    Returns
    -------

    int
      The number.
    """
    #  QRgb qRgba(int r, int g, int b, int a)
    return Rituals.callFrom('QtGui', 'ritual_cute_q_rgba', r, g, b, a)


qRgba = _Function.qRgba
