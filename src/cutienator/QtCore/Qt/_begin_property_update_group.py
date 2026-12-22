"""
Qt's function 'Qt::beginPropertyUpdateGroup', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import threading

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ...cute import MetaCute
from ...occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  #  How many groups the program began in each thread and has not ended yet:
  #  Qt keeps the groups of each thread apart, and looks at none of this
  #  itself; see 'endPropertyUpdateGroup'.
  BEGUN = threading.local()

  @staticmethod
  @overload()
  def beginPropertyUpdateGroup() -> None:
    """
    Calls Qt's 'void Qt::beginPropertyUpdateGroup()': holds back what the
    bindings of Qt's bindable properties calculate, until
    'endPropertyUpdateGroup'.

    Every begin needs its end, in the same thread: 'try' and 'finally' see
    to it, or 'with QScopedPropertyUpdateGroup():' in its place.

    Qt's own words:
    https://doc.qt.io/qt-6/qproperty.html#beginPropertyUpdateGroup
    """
    #  void Qt::beginPropertyUpdateGroup()
    Rituals.callFrom('QtCore', 'ritual_cute_begin_property_update_group')
    begun = _Function.BEGUN
    begun.count = getattr(begun, 'count', 0) + 1


beginPropertyUpdateGroup = _Function.beginPropertyUpdateGroup
