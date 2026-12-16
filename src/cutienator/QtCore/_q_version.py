"""
Qt's function 'qVersion', which belongs to no class.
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
  def qVersion() -> str:
    """
    Calls Qt's 'const char *qVersion()': the version of Qt the program runs
    with, as '6.12.0'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtversion.html#qVersion

    Returns
    -------

    str
      The version.
    """
    #  const char *qVersion()
    return Rituals.callFrom('QtCore', 'ritual_cute_q_version')


qVersion = _Function.qVersion
