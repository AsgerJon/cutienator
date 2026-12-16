"""
Qt's function 'qEnvironmentVariableIsSet', which belongs to no class.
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
  def qEnvironmentVariableIsSet(varName: str) -> bool:
    """
    Calls Qt's 'bool qEnvironmentVariableIsSet(const char *varName)': whether
    a variable of the environment is there, empty or not.

    Qt's own words:
    https://doc.qt.io/qt-6/qtenvironmentvariables.html

    Parameters
    ----------

    varName : str
      The name of the variable. Passed on as the bytes of the text.

    Returns
    -------

    bool
      True or False.
    """
    #  bool qEnvironmentVariableIsSet(const char *varName)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_q_environment_variable_is_set',
        CuteMixin._bytesOf(varName),
    )


qEnvironmentVariableIsSet = _Function.qEnvironmentVariableIsSet
