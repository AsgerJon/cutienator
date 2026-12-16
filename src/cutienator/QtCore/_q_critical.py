"""
Qt's function 'qCritical', which belongs to no class.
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
  def qCritical(message: str) -> None:
    """
    Calls Qt's 'void qCritical(const char *message, ...)': writes an error
    the program goes on after.

    The message goes to the error output of the program, in the form of
    'qSetMessagePattern', or to the function 'qInstallMessageHandler' was
    handed. A '%' in it stays as it is.

    With 'QT_FATAL_CRITICALS=1' in the environment the program ends there.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlogging.html#qCritical

    Parameters
    ----------

    message : str
      Passed on as the bytes of the text.
    """
    #  void qCritical(const char *message, ...)
    Rituals.callFrom(
        'QtCore', 'ritual_cute_q_critical', CuteMixin._bytesOf(message),
    )


qCritical = _Function.qCritical
