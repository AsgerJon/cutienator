"""
Qt's function 'qIsGray', which belongs to no class.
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
  def qIsGray(rgb: int) -> bool:
    """
    Calls Qt's 'bool qIsGray(QRgb rgb)': whether red, green and blue of a
    color are the same.

    Parameters
    ----------

    rgb : int
      A color as one number, 0xAARRGGBB, as QImage has its pixels. Passed on
      as it is.

    Returns
    -------

    bool
      True or False.
    """
    #  bool qIsGray(QRgb rgb)
    return Rituals.callFrom('QtGui', 'ritual_cute_q_is_gray', rgb)


qIsGray = _Function.qIsGray
