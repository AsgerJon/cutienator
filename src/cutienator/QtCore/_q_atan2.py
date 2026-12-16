"""
Qt's function 'qAtan2', which belongs to no class.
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
  @overload(float, float)
  def qAtan2(y: float, x: float) -> float:
    """
    Calls Qt's 'qreal qAtan2(qreal, qreal)': the angle of the point (x, y),
    in radians.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmath.html#qAtan2

    Parameters
    ----------

    y : float
      Passed on as it is.

    x : float
      Passed on as it is.

    Returns
    -------

    float
      What Qt gave back.
    """
    #  qreal qAtan2(qreal, qreal)
    return Rituals.callFrom('QtCore', 'ritual_cute_q_atan2', y, x)


qAtan2 = _Function.qAtan2
