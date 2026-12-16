"""
Qt's function 'qFuzzyCompare', which belongs to no class.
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
  @overload(float, float)
  def qFuzzyCompare(p1: float, p2: float) -> bool:
    """
    Calls Qt's 'bool qFuzzyCompare(double p1, double p2)': whether two
    numbers are the same but for what calculating loses.

    It looks at the numbers beside their size, so nothing but 0 is near 0:
    'qFuzzyIsNull' asks that. 'qFuzzyCompare' of QtGui compares matrices and
    vectors.

    Qt's own words:
    https://doc.qt.io/qt-6/qtnumeric.html#qFuzzyCompare

    Parameters
    ----------

    p1 : float
      Passed on as it is.

    p2 : float
      Passed on as it is.

    Returns
    -------

    bool
      True or False.
    """
    #  bool qFuzzyCompare(double p1, double p2)
    return Rituals.callFrom('QtCore', 'ritual_cute_q_fuzzy_compare', p1, p2)


qFuzzyCompare = _Function.qFuzzyCompare
