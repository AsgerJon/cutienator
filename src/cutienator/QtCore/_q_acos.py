"""
Qt's function 'qAcos', which belongs to no class.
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
  @overload(float)
  def qAcos(v: float) -> float:
    """
    Calls Qt's 'qreal qAcos(qreal)': the angle of a cosine, in radians.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmath.html#qAcos

    Parameters
    ----------

    v : float
      Passed on as it is.

    Returns
    -------

    float
      What Qt gave back; where there is no answer, as for 'qSqrt(-1.0)', the
      float that is no number.
    """
    #  qreal qAcos(qreal)
    return Rituals.callFrom('QtCore', 'ritual_cute_q_acos', v)


qAcos = _Function.qAcos
