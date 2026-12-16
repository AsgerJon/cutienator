"""
Qt's function 'qgetenv', which belongs to no class.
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
  @overload(str)
  def qgetenv(varName: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray qgetenv(const char *varName)': the value of a
    variable of the environment, as its bytes.

    Qt's own words:
    https://doc.qt.io/qt-6/qtenvironmentvariables.html#qgetenv

    Parameters
    ----------

    varName : str
      The name of the variable. Passed on as the bytes of the text.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back, which Python owns.
      'isNull()' says that there is no such variable.
    """
    #  QByteArray qgetenv(const char *varName)
    return QByteArray._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_qgetenv', CuteMixin._bytesOf(varName),
    ))


qgetenv = _Function.qgetenv
