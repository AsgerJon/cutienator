"""
Qt's function 'qNextPowerOfTwo', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import math

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(int)
  def qNextPowerOfTwo(v: int) -> int:
    """
    Calls Qt's 'quint64 qNextPowerOfTwo(quint64 v)': the first power of two
    above a number.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmath.html#qNextPowerOfTwo

    Parameters
    ----------

    v : int
      From 0 to 2 ** 64 - 1. Passed on as it is.

    Returns
    -------

    int
      The power; 0 where it has no room in 64 bits.
    """
    #  quint64 qNextPowerOfTwo(quint64 v)
    return Rituals.callFrom('QtCore', 'ritual_cute_q_next_power_of_two', v)


qNextPowerOfTwo = _Function.qNextPowerOfTwo
