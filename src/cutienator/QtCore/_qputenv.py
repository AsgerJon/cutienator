"""
Qt's function 'qputenv', which belongs to no class.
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
from . import QByteArray


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(str, QByteArray)
  def qputenv(varName: str, value: QByteArray) -> bool:
    """
    Calls Qt's 'bool qputenv(const char *varName, const QByteArray &value)':
    sets a variable of the environment, for this program and those it starts.

    Python reads the environment once, as it begins: 'os.environ' does not
    see the change.

    Qt's own words:
    https://doc.qt.io/qt-6/qtenvironmentvariables.html#qputenv

    Parameters
    ----------

    varName : str
      The name of the variable. Passed on as the bytes of the text.

    value : QByteArray
      The bytes it is to hold. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    Returns
    -------

    bool
      Whether it is set.
    """
    #  bool qputenv(const char *varName, const QByteArray &value)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_qputenv', CuteMixin._bytesOf(varName),
        CuteMixin._valueOf(value),
    )


qputenv = _Function.qputenv
