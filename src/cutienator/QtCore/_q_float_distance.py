"""
Qt's function 'qFloatDistance', which belongs to no class.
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
  def qFloatDistance(a: float, b: float) -> int:
    """
    Calls Qt's 'quint64 qFloatDistance(double a, double b)': how many floats
    lie between two.

    Qt's own words:
    https://doc.qt.io/qt-6/qtnumeric.html#qFloatDistance

    Parameters
    ----------

    a : float
      Passed on as it is.

    b : float
      Passed on as it is.

    Returns
    -------

    int
      0 for two that are the same, 1 for two that are neighbors.

    Raises
    ------

    ValueError
      One of them is endless or no number, which Qt does not look at.
    """
    #  quint64 qFloatDistance(double a, double b)
    if not (math.isfinite(a) and math.isfinite(b)):
      raise ValueError('qFloatDistance takes two numbers that have an end.')
    return Rituals.callFrom('QtCore', 'ritual_cute_q_float_distance', a, b)


qFloatDistance = _Function.qFloatDistance
