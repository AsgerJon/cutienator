"""
Qt's function 'qSetMessagePattern', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(str)
  def qSetMessagePattern(messagePattern: str) -> None:
    """
    Calls Qt's 'void qSetMessagePattern(const QString &messagePattern)': sets
    the form Qt writes each message in.

    '%{message}' in it is the message, '%{type}' its level, '%{time}' when it
    came: 'qSetMessagePattern("%{time} %{type}: %{message}")'. The variable
    QT_MESSAGE_PATTERN of the environment goes before it.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlogging.html#qSetMessagePattern

    Parameters
    ----------

    messagePattern : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qSetMessagePattern(const QString &messagePattern)
    Rituals.callFrom(
        'QtCore', 'ritual_cute_q_set_message_pattern', messagePattern,
    )


qSetMessagePattern = _Function.qSetMessagePattern
