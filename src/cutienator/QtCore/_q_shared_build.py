"""
Qt's function 'qSharedBuild', which belongs to no class.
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
  def qSharedBuild() -> bool:
    """
    Calls Qt's 'bool qSharedBuild()': whether Qt is in shared libraries
    beside the program.

    Deprecated by Qt since 6.9: 'QLibraryInfo.isSharedBuild()' says it.

    Returns
    -------

    bool
      True for every Qt cutienator is used with.
    """
    #  bool qSharedBuild()
    return Rituals.callFrom('QtCore', 'ritual_cute_q_shared_build')


qSharedBuild = _Function.qSharedBuild
