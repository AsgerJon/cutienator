"""
Qt's function 'qunsetenv', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(str)
  def qunsetenv(varName: str) -> bool:
    """
    Calls Qt's 'bool qunsetenv(const char *varName)': takes a variable out of
    the environment.

    Python reads the environment once, as it begins: 'os.environ' does not
    see the change.

    Qt's own words:
    https://doc.qt.io/qt-6/qtenvironmentvariables.html#qunsetenv

    Parameters
    ----------

    varName : str
      The name of the variable. Passed on as the bytes of the text.

    Returns
    -------

    bool
      Whether it is gone.
    """
    #  bool qunsetenv(const char *varName)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_qunsetenv', CuteMixin._bytesOf(varName),
    )


qunsetenv = _Function.qunsetenv
