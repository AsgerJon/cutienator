"""
Qt's function 'qAccessibleRoleString', which belongs to no class.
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
  @overload(QAccessible.Role)
  def qAccessibleRoleString(role: QAccessible.Role) -> str:
    """
    Calls Qt's 'const char *qAccessibleRoleString(QAccessible::Role role)':
    the name of what a thing on the screen is to a screen reader.

    Parameters
    ----------

    role : QAccessible.Role
      Passed on as its number.

    Returns
    -------

    str
      As 'Button'.
    """
    #  const char *qAccessibleRoleString(QAccessible::Role role)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_q_accessible_role_string', role.value,
    )


qAccessibleRoleString = _Function.qAccessibleRoleString
