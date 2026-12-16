"""
Qt's function 'qInf', which belongs to no class.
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
  @overload()
  def qInf() -> float:
    """
    Calls Qt's 'double qInf()': the endless number.

    Qt's own words:
    https://doc.qt.io/qt-6/qtnumeric.html#qInf

    Returns
    -------

    float
      What Qt gave back.
    """
    #  double qInf()
    return Rituals.callFrom('QtCore', 'ritual_cute_q_inf')


qInf = _Function.qInf
