"""
Qt's function 'qAlpha', which belongs to no class.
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
  def qAlpha(rgb: int) -> int:
    """
    Calls Qt's 'int qAlpha(QRgb rgb)': the alpha of a color.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolor.html#qAlpha

    Parameters
    ----------

    rgb : int
      A color as one number, 0xAARRGGBB, as QImage has its pixels. Passed on
      as it is.

    Returns
    -------

    int
      From 0 to 255.
    """
    #  int qAlpha(QRgb rgb)
    return Rituals.callFrom('QtGui', 'ritual_cute_q_alpha', rgb)


qAlpha = _Function.qAlpha
