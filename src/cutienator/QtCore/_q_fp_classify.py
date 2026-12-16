"""
Qt's function 'qFpClassify', which belongs to no class.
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
  def qFpClassify(val: float) -> int:
    """
    Calls Qt's 'int qFpClassify(double val)': what sort of float a number is,
    as the word of C for it.

    Qt's own words:
    https://doc.qt.io/qt-6/qtnumeric.html#qFpClassify

    Parameters
    ----------

    val : float
      Passed on as it is.

    Returns
    -------

    int
      The number this system has for FP_NORMAL, FP_ZERO, FP_INFINITE, FP_NAN
      or FP_SUBNORMAL in its 'math.h'.
    """
    #  int qFpClassify(double val)
    return Rituals.callFrom('QtCore', 'ritual_cute_q_fp_classify', val)


qFpClassify = _Function.qFpClassify
