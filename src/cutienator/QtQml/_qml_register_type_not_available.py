"""
Qt's function 'qmlRegisterTypeNotAvailable', which belongs to no class.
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
  @overload(str, int, int, str, str)
  def qmlRegisterTypeNotAvailable(
      uri: str,
      versionMajor: int,
      versionMinor: int,
      qmlName: str,
      message: str,
  ) -> int:
    """
    Calls Qt's 'int qmlRegisterTypeNotAvailable(const char *uri, int
    versionMajor, int versionMinor, const char *qmlName, const QString
    &message)': has a type of a module say why it is not there.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterTypeNotAvailable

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

    message : str
      What a QML text using the type is told. Passed on as it is: a QString
      is made of it for the call.

    Returns
    -------

    int
      The number of the type.
    """
    #  int qmlRegisterTypeNotAvailable(const char *uri, int versionMajor, int
    #      versionMinor, const char *qmlName, const QString &message)
    return Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_register_type_not_available',
        CuteMixin._bytesOf(uri), versionMajor, versionMinor,
        CuteMixin._bytesOf(qmlName), message,
    )


qmlRegisterTypeNotAvailable = _Function.qmlRegisterTypeNotAvailable
