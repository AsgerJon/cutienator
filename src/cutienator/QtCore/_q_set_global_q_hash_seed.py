"""
Qt's function 'qSetGlobalQHashSeed', which belongs to no class.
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
  @overload(int)
  def qSetGlobalQHashSeed(newSeed: int) -> None:
    """
    Calls Qt's 'void qSetGlobalQHashSeed(int newSeed)': has every QHash and
    QSet made from now on lie in the same order in each run of the program,
    for a test.

    Qt goes by whether the number is 0: 0 takes the mixing away, -1 brings it
    back with a number Qt picks.

    Parameters
    ----------

    newSeed : int
      Passed on as it is.

    Raises
    ------

    ValueError
      Another number than 0 and -1, which Qt refuses with a warning.
    """
    #  void qSetGlobalQHashSeed(int newSeed)
    if newSeed not in (0, -1):
      raise ValueError("'qSetGlobalQHashSeed' takes 0 and -1 alone.")
    Rituals.callFrom(
        'QtCore', 'ritual_cute_q_set_global_q_hash_seed', newSeed)


qSetGlobalQHashSeed = _Function.qSetGlobalQHashSeed
