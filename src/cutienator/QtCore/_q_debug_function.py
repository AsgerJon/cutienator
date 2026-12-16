"""
Qt's function 'qDebug', which belongs to no class.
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
  def qDebug(message: str) -> None:
    """
    Calls Qt's 'void qDebug(const char *message, ...)': writes a message for
    the one who writes the program.

    The message goes to the error output of the program, in the form of
    'qSetMessagePattern', or to the function 'qInstallMessageHandler' was
    handed. A '%' in it stays as it is.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlogging.html#qDebug

    Parameters
    ----------

    message : str
      Passed on as the bytes of the text.
    """
    #  void qDebug(const char *message, ...)
    Rituals.callFrom(
        'QtCore', 'ritual_cute_q_debug', CuteMixin._bytesOf(message),
    )


qDebug = _Function.qDebug
