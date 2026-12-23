"""
Qt's function 'qmlClearTypeRegistrations', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CheckedProperties, MetaCute
from ..occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload()
  def qmlClearTypeRegistrations() -> None:
    """
    Calls Qt's 'void qmlClearTypeRegistrations()': forgets every type and
    module registered so far.

    For a program with no engine left: one that is there goes on with types
    that are gone.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlClearTypeRegistrations
    """
    #  void qmlClearTypeRegistrations()
    Rituals.callFrom('QtQml', 'ritual_cute_qml_clear_type_registrations')
    #  What QML was told of the classes that look first is gone too.
    CheckedProperties.tellQml(True)


qmlClearTypeRegistrations = _Function.qmlClearTypeRegistrations
