"""
Qt's function 'qmlTypeId', which belongs to no class.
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
  @overload(str, int, int, str)
  def qmlTypeId(
      uri: str,
      versionMajor: int,
      versionMinor: int,
      qmlName: str,
  ) -> int:
    """
    Calls Qt's 'int qmlTypeId(const char *uri, int versionMajor, int
    versionMinor, const char *qmlName)': the number of a type of a module,
    for 'QQmlEngine.singletonInstance'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlTypeId

    Parameters
    ----------

    uri : str
      The name of the module, as 'Own.Things'. Passed on as the bytes of the
      text.

    versionMajor : int
      The first number of its version. Passed on as it is.

    versionMinor : int
      The second number of its version. Passed on as it is.

    qmlName : str
      The name in QML, with a capital letter first. Passed on as the bytes of
      the text.

    Returns
    -------

    int
      The number, or -1 where there is no such type.
    """
    #  int qmlTypeId(const char *uri, int versionMajor, int versionMinor,
    #      const char *qmlName)
    return Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_type_id', CuteMixin._bytesOf(uri),
        versionMajor, versionMinor, CuteMixin._bytesOf(qmlName),
    )


qmlTypeId = _Function.qmlTypeId
