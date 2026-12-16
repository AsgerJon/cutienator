"""
Qt's function 'qFatal', which belongs to no class.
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
  def qFatal(message: str) -> None:
    """
    Calls Qt's 'void qFatal(const char *message, ...)': writes an error the
    program cannot go on after.

    The message goes to the error output of the program, in the form of
    'qSetMessagePattern', or to the function 'qInstallMessageHandler' was
    handed. A '%' in it stays as it is.

    THE PROGRAM ENDS: once the message is written Qt ends it at once, as C
    does by 'abort', and nothing of Python runs any more, no 'finally'
    either.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlogging.html#qFatal

    Parameters
    ----------

    message : str
      Passed on as the bytes of the text.
    """
    #  void qFatal(const char *message, ...)
    Rituals.callFrom(
        'QtCore', 'ritual_cute_q_fatal', CuteMixin._bytesOf(message),
    )


qFatal = _Function.qFatal
