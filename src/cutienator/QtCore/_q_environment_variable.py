"""
Qt's function 'qEnvironmentVariable', which belongs to no class.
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
  def qEnvironmentVariable(varName: str) -> str:
    """
    Calls Qt's 'QString qEnvironmentVariable(const char *varName)': the value
    of a variable of the environment, as text.

    Qt's own words:
    https://doc.qt.io/qt-6/qtenvironmentvariables.html#qEnvironmentVariable

    Parameters
    ----------

    varName : str
      The name of the variable. Passed on as the bytes of the text.

    Returns
    -------

    str
      The value. Where there is no such variable, the 'defaultValue', or an
      empty text.
    """
    #  QString qEnvironmentVariable(const char *varName)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_q_environment_variable_1',
        CuteMixin._bytesOf(varName),
    )

  @staticmethod
  @overload(str, str)
  def qEnvironmentVariable(varName: str, defaultValue: str) -> str:
    """
    Calls Qt's 'QString qEnvironmentVariable(const char *varName, const
    QString &defaultValue)': the value of a variable of the environment, as
    text.

    Qt's own words:
    https://doc.qt.io/qt-6/qtenvironmentvariables.html#qEnvironmentVariable

    Parameters
    ----------

    varName : str
      The name of the variable. Passed on as the bytes of the text.

    defaultValue : str
      What is given where there is none. Passed on as it is: a QString is
      made of it for the call.

    Returns
    -------

    str
      The value. Where there is no such variable, the 'defaultValue', or an
      empty text.
    """
    #  QString qEnvironmentVariable(const char *varName, const QString
    #      &defaultValue)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_q_environment_variable_2',
        CuteMixin._bytesOf(varName), defaultValue,
    )


qEnvironmentVariable = _Function.qEnvironmentVariable
