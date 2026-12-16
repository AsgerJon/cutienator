"""
Qt's function 'qHypot', which belongs to no class.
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
  def qHypot(x: float, y: float) -> float:
    """
    Calls Qt's 'qreal qHypot(qreal x, qreal y)': the root of the sum of the
    squares, how long a way is.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmath.html#qHypot

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    Returns
    -------

    float
      What Qt gave back.
    """
    #  qreal qHypot(qreal x, qreal y)
    return Rituals.callFrom('QtCore', 'ritual_cute_q_hypot_1', x, y)

  @staticmethod
  @overload(float, float, float)
  def qHypot(x: float, y: float, z: float) -> float:
    """
    Calls Qt's 'qreal qHypot(qreal x, qreal y, qreal z)': the root of the sum
    of the squares, how long a way is.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmath.html#qHypot

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.

    Returns
    -------

    float
      What Qt gave back.
    """
    #  qreal qHypot(qreal x, qreal y, qreal z)
    return Rituals.callFrom('QtCore', 'ritual_cute_q_hypot_2', x, y, z)


qHypot = _Function.qHypot
