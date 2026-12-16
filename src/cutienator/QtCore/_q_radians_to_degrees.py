"""
Qt's function 'qRadiansToDegrees', which belongs to no class.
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
  def qRadiansToDegrees(radians: float) -> float:
    """
    Calls Qt's 'qreal qRadiansToDegrees(qreal)': an angle in degrees.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmath.html#qRadiansToDegrees

    Parameters
    ----------

    radians : float
      Passed on as it is.

    Returns
    -------

    float
      What Qt gave back.
    """
    #  qreal qRadiansToDegrees(qreal)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_q_radians_to_degrees', radians,
    )


qRadiansToDegrees = _Function.qRadiansToDegrees
