"""
Qt's function 'Qt::endPropertyUpdateGroup', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ...cute import MetaCute
from ...occult import Rituals
from ._begin_property_update_group import _Function as _Begin


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload()
  def endPropertyUpdateGroup() -> None:
    """
    Calls Qt's 'void Qt::endPropertyUpdateGroup()': has the bindings held
    back since 'beginPropertyUpdateGroup' calculate, each once.

    Qt's own words:
    https://doc.qt.io/qt-6/qproperty.html#endPropertyUpdateGroup

    Raises
    ------

    RuntimeError
      No 'beginPropertyUpdateGroup' of this thread is left to end. Qt would
      read a group that is not there, which ended the program (2026-12-22,
      the ledger's P192).
    """
    count = getattr(_Begin.BEGUN, 'count', 0)
    if not count:
      raise RuntimeError(
          "'endPropertyUpdateGroup' ends what 'beginPropertyUpdateGroup' "
          "began in the same thread, and there is nothing left to end.")
    _Begin.BEGUN.count = count - 1
    #  void Qt::endPropertyUpdateGroup()
    Rituals.callFrom('QtCore', 'ritual_cute_end_property_update_group')


endPropertyUpdateGroup = _Function.endPropertyUpdateGroup
