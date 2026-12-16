"""
Qt's function 'qmlRegisterModule', which belongs to no class.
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
  @overload(str, int, int)
  def qmlRegisterModule(
      uri: str,
      versionMajor: int,
      versionMinor: int,
  ) -> None:
    """
    Calls Qt's 'void qmlRegisterModule(const char *uri, int versionMajor, int
    versionMinor)': has a module be there in this version and the ones below
    it, with no type of its own.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterModule

    Parameters
    ----------

    uri : str
      The name of the module, as 'Own.Things'. Passed on as the bytes of the
      text.

    versionMajor : int
      The first number of its version. Passed on as it is.

    versionMinor : int
      The second number of its version. Passed on as it is.
    """
    #  void qmlRegisterModule(const char *uri, int versionMajor, int
    #      versionMinor)
    Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_register_module', CuteMixin._bytesOf(uri),
        versionMajor, versionMinor,
    )


qmlRegisterModule = _Function.qmlRegisterModule
