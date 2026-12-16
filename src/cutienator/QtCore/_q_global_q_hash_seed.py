"""
Qt's function 'qGlobalQHashSeed', which belongs to no class.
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
  def qGlobalQHashSeed() -> int:
    """
    Calls Qt's 'int qGlobalQHashSeed()': the number Qt mixes into the order
    of every QHash and QSet; another in each program.

    Returns
    -------

    int
      The number, without its sign.
    """
    #  int qGlobalQHashSeed()
    return Rituals.callFrom('QtCore', 'ritual_cute_q_global_q_hash_seed')


qGlobalQHashSeed = _Function.qGlobalQHashSeed
