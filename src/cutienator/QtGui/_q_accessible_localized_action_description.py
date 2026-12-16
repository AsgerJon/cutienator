"""
Qt's function 'qAccessibleLocalizedActionDescription', which belongs to no
class.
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
  def qAccessibleLocalizedActionDescription(actionName: str) -> str:
    """
    Calls Qt's 'QString qAccessibleLocalizedActionDescription(const QString
    &actionName)': what an action does, for a screen reader, in the language
    of the program.

    Parameters
    ----------

    actionName : str
      As 'QAccessibleActionInterface.pressAction()' gives it. Passed on as it
      is: a QString is made of it for the call.

    Returns
    -------

    str
      The words; empty for a name Qt does not know.
    """
    #  QString qAccessibleLocalizedActionDescription(const QString
    #      &actionName)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_q_accessible_localized_action_description',
        actionName,
    )


qAccessibleLocalizedActionDescription = (
    _Function.qAccessibleLocalizedActionDescription)
