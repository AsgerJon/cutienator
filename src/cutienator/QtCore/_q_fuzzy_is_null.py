"""
Qt's function 'qFuzzyIsNull', which belongs to no class.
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
  @overload(float)
  def qFuzzyIsNull(d: float) -> bool:
    """
    Calls Qt's 'bool qFuzzyIsNull(double d)': whether a number is 0 but for
    what calculating loses: no further from it than 0.000000000001.

    Qt's own words:
    https://doc.qt.io/qt-6/qtnumeric.html#qFuzzyIsNull

    Parameters
    ----------

    d : float
      Passed on as it is.

    Returns
    -------

    bool
      True or False.
    """
    #  bool qFuzzyIsNull(double d)
    return Rituals.callFrom('QtCore', 'ritual_cute_q_fuzzy_is_null', d)


qFuzzyIsNull = _Function.qFuzzyIsNull
