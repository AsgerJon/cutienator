"""
Qt's function 'qmlProtectModule', which belongs to no class.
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
  @overload(str, int)
  def qmlProtectModule(uri: str, majVersion: int) -> bool:
    """
    Calls Qt's 'bool qmlProtectModule(const char *uri, int majVersion)': lets
    nobody add another type to a module.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlProtectModule

    Parameters
    ----------

    uri : str
      The name of the module, as 'Own.Things'. Passed on as the bytes of the
      text.

    majVersion : int
      The first number of its version. Passed on as it is.

    Returns
    -------

    bool
      Whether there is such a module, which is closed now.
    """
    #  bool qmlProtectModule(const char *uri, int majVersion)
    return Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_protect_module', CuteMixin._bytesOf(uri),
        majVersion,
    )


qmlProtectModule = _Function.qmlProtectModule
