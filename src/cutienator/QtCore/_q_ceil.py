"""
Qt's function 'qCeil', which belongs to no class.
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
  def qCeil(v: float) -> int:
    """
    Calls Qt's 'int qCeil(qreal v)': the least whole number not below one.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmath.html#qCeil

    Parameters
    ----------

    v : float
      Passed on as it is.

    Returns
    -------

    int
      A whole number of 32 bits.

    Raises
    ------

    OverflowError
      The number has no room in 32 bits.

    ValueError
      'v' is the float that is no number.
    """
    #  int qCeil(qreal v)
    number = math.ceil(v)
    if not -(1 << 31) <= number < 1 << 31:
      infoSpec = """'qCeil' gives an 'int' of C++, of 32 bits, and has no
      room for %d."""
      raise OverflowError(' '.join((infoSpec % number).split()))
    return Rituals.callFrom('QtCore', 'ritual_cute_q_ceil', v)


qCeil = _Function.qCeil
