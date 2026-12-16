"""
Qt's function 'qEnvironmentVariableIntValue', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(str)
  def qEnvironmentVariableIntValue(varName: str) -> Tuple[int, bool]:
    """
    Calls Qt's 'int qEnvironmentVariableIntValue(const char *varName, bool
    *ok)': the number a variable of the environment holds.

    Qt's own words:
    https://doc.qt.io/qt-6/qtenvironmentvariables.html

    Parameters
    ----------

    varName : str
      The name of the variable. Passed on as the bytes of the text.

    Returns
    -------

    Tuple[int, bool]
      The number, 0 where there is none, then what Qt left in 'ok': whether
      the variable is there and holds one.
    """
    #  int qEnvironmentVariableIntValue(const char *varName, bool *ok)
    ok = ctypes.c_bool()
    given = Rituals.callFrom(
        'QtCore', 'ritual_cute_q_environment_variable_int_value',
        CuteMixin._bytesOf(varName), ctypes.addressof(ok))
    return given, ok.value


qEnvironmentVariableIntValue = _Function.qEnvironmentVariableIntValue
