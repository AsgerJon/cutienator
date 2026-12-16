"""
Qt's function 'qRemovePostRoutine', which belongs to no class.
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
from ._post_routines import PostRoutines


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(object)
  def qRemovePostRoutine(p: object) -> None:
    """
    Calls Qt's 'void qRemovePostRoutine(QtCleanUpFunction p)': takes a
    function 'qAddPostRoutine' was handed away again.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#qRemovePostRoutine

    Parameters
    ----------

    p : object
      The function. One that is not there is let be, as in Qt.
    """
    #  void qRemovePostRoutine(QtCleanUpFunction p)
    PostRoutines.remove(p)


qRemovePostRoutine = _Function.qRemovePostRoutine
