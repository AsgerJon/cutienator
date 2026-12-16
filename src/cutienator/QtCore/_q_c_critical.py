"""
Qt's function 'qCCritical', which belongs to no class.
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
from . import QLoggingCategory


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QLoggingCategory, str)
  def qCCritical(category: QLoggingCategory, message: str) -> None:
    """
    Calls Qt's 'qCCritical(category, const char *message, ...)': writes a
    message of a category, as 'qCritical' does, where that level of the
    category is on.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingcategory.html#qCCritical

    Parameters
    ----------

    category : QLoggingCategory
      Passed on as a value: Qt reads the C++ QLoggingCategory, which stays
      Python's own.

    message : str
      Passed on as the bytes of the text.
    """
    #  qCCritical(category, const char *message, ...)
    Rituals.callFrom(
        'QtCore', 'ritual_cute_q_c_critical', CuteMixin._valueOf(category),
        CuteMixin._bytesOf(message),
    )


qCCritical = _Function.qCCritical
