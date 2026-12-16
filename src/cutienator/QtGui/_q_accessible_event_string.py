"""
Qt's function 'qAccessibleEventString', which belongs to no class.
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
from . import QAccessible


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QAccessible.Event)
  def qAccessibleEventString(event: QAccessible.Event) -> str:
    """
    Calls Qt's 'const char *qAccessibleEventString(QAccessible::Event
    event)': the name of what a screen reader is told of.

    Parameters
    ----------

    event : QAccessible.Event
      Passed on as its number.

    Returns
    -------

    str
      As 'Focus'.
    """
    #  const char *qAccessibleEventString(QAccessible::Event event)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_q_accessible_event_string', event.value,
    )


qAccessibleEventString = _Function.qAccessibleEventString
