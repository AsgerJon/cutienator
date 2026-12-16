"""
Qt's function 'qRound64', which belongs to no class.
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
  def qRound64(d: float) -> int:
    """
    Calls Qt's 'qint64 qRound64(double d)': the nearest whole number, up to
    64 bits; a half goes away from 0.

    Qt's own words:
    https://doc.qt.io/qt-6/qtnumeric.html#qRound64

    Parameters
    ----------

    d : float
      Passed on as it is.

    Returns
    -------

    int
      A whole number of 64 bits.

    Raises
    ------

    OverflowError
      The number has no room in 64 bits, or is the float that is no number.
    """
    #  qint64 qRound64(double d)
    if not -float(1 << 63) <= d < float(1 << 63):
      infoSpec = """'qRound64' gives a whole number of 64 bits, and has no
      room for %r."""
      raise OverflowError(' '.join((infoSpec % d).split()))
    return Rituals.callFrom('QtCore', 'ritual_cute_q_round64', d)


qRound64 = _Function.qRound64
