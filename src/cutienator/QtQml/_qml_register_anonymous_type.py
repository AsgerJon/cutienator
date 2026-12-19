"""
Qt's function 'qmlRegisterAnonymousType', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-19, whole (the ledger's P130), and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ._python_types import PythonTypes


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(type, str, int)
  def qmlRegisterAnonymousType(
      type_: type,
      uri: str,
      versionMajor: int,
  ) -> int:
    """
    Does what Qt's 'int qmlRegisterAnonymousType<T>(const char *uri, int
    versionMajor)' does for a class of C++: has a class of the program be a
    type of a module that QML knows by no name. QML takes its objects as
    the values of properties and reads them, as of 'property QtObject
    current', and a QML text can neither name the type nor make one.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterAnonymousType

    Parameters
    ----------

    type_ : type
      The class, built on QObject or any other class of Qt that is.

    uri : str
      The name of the module, as 'Own.Things'. Passed on as the bytes of the
      text.

    versionMajor : int
      The first number of its version; the second is 0, as in Qt.

    Returns
    -------

    int
      The number of the type.

    Raises
    ------

    TypeException
      'type_' is not built on QObject.

    TypeError
      'type_' is Qt's own class.

    ValueError
      The number of the version is not from 0 to 254, or Qt refuses it.
    """
    return PythonTypes.register(type_, uri, versionMajor, 0, None, '')


qmlRegisterAnonymousType = _Function.qmlRegisterAnonymousType
