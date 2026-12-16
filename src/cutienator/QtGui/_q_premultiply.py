"""
Qt's function 'qPremultiply', which belongs to no class.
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
  @overload(int)
  def qPremultiply(rgb: int) -> int:
    """
    Calls Qt's 'QRgb qPremultiply(QRgb rgb)': a color with its red, green and
    blue multiplied by its alpha, as
    QImage.Format.Format_ARGB32_Premultiplied has its pixels.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolor.html#qPremultiply

    Parameters
    ----------

    rgb : int
      A color as one number, 0xAARRGGBB, as QImage has its pixels. Passed on
      as it is.

    Returns
    -------

    int
      The number.
    """
    #  QRgb qPremultiply(QRgb rgb)
    return Rituals.callFrom('QtGui', 'ritual_cute_q_premultiply', rgb)


qPremultiply = _Function.qPremultiply
