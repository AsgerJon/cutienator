"""
Qt's function 'qRound', which belongs to no class.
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
  def qRound(d: float) -> int:
    """
    Calls Qt's 'int qRound(double d)': the nearest whole number; a half goes
    away from 0.

    Python's 'round' takes a half to the even number beside it: 'round(2.5)'
    is 2, and 'qRound(2.5)' is 3.

    Qt's own words:
    https://doc.qt.io/qt-6/qtnumeric.html#qRound

    Parameters
    ----------

    d : float
      Passed on as it is.

    Returns
    -------

    int
      A whole number of 32 bits.

    Raises
    ------

    OverflowError
      The number has no room in 32 bits, or is the float that is no number.
    """
    #  int qRound(double d)
    if not -(1 << 31) - 0.5 < d < (1 << 31) - 0.5:
      infoSpec = """'qRound' gives an 'int' of C++, of 32 bits, and has no
      room for %r; see 'qRound64'."""
      raise OverflowError(' '.join((infoSpec % d).split()))
    return Rituals.callFrom('QtCore', 'ritual_cute_q_round', d)


qRound = _Function.qRound
