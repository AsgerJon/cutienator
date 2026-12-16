"""
Qt's function 'qAddPostRoutine', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..occult import Rituals
from ._post_routines import PostRoutines

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(object)
  def qAddPostRoutine(p: object) -> None:
    """
    Calls Qt's 'void qAddPostRoutine(QtCleanUpFunction p)': has a function
    run as the application goes.

    Where the program lets Qt remove the application itself the functions run
    then, the last one added first. Else they run as Python ends, while the
    application is still there.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#qAddPostRoutine

    Parameters
    ----------

    p : object
      Any function taking nothing.

    Raises
    ------

    TypeException
      'p' can not be called.
    """
    #  void qAddPostRoutine(QtCleanUpFunction p)
    PostRoutines.add(p)


qAddPostRoutine = _Function.qAddPostRoutine
