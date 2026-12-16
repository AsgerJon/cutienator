"""
Qt's function 'qErrnoWarning', which belongs to no class.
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
  def qErrnoWarning(message: str) -> None:
    """
    Calls Qt's 'void qErrnoWarning(const char *message, ...)': writes a
    warning and, after it, what the system says of its last error.

    Parameters
    ----------

    message : str
      Passed on as the bytes of the text.
    """
    #  void qErrnoWarning(const char *message, ...)
    Rituals.callFrom(
        'QtCore', 'ritual_cute_q_errno_warning_1',
        CuteMixin._bytesOf(message),
    )

  @staticmethod
  @overload(int, str)
  def qErrnoWarning(code: int, message: str) -> None:
    """
    Calls Qt's 'void qErrnoWarning(int code, const char *message, ...)':
    writes a warning and, after it, what the system says of its last error.

    Parameters
    ----------

    code : int
      The number of an error, in the place of the last one. Passed on as it
      is.

    message : str
      Passed on as the bytes of the text.
    """
    #  void qErrnoWarning(int code, const char *message, ...)
    Rituals.callFrom(
        'QtCore', 'ritual_cute_q_errno_warning_2', code,
        CuteMixin._bytesOf(message),
    )


qErrnoWarning = _Function.qErrnoWarning
