"""
Qt's function 'qmlRegisterUncreatableType', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ._python_types import PythonTypes


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(type, str, int, int, str, str)
  def qmlRegisterUncreatableType(
      type_: type,
      uri: str,
      versionMajor: int,
      versionMinor: int,
      qmlName: str,
      reason: str,
  ) -> int:
    """
    Does what Qt's 'int qmlRegisterUncreatableType<T>(const char *uri, int
    versionMajor, int versionMinor, const char *qmlName, const QString
    &reason)' does for a class of C++: has a class of the program be a type
    of a module that QML knows and makes no object of. The program makes
    them, and QML takes them by the name: 'property Page current'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterUncreatableType

    Parameters
    ----------

    type_ : type
      The class, built on QObject. With properties it is built on one of the
      classes 'qmlRegisterType' names.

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

    reason : str
      What a QML text making one is told. Passed on as it is: a QString is
      made of it for the call.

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

    NotImplementedError
      The class has properties, and is built on another class of Qt than
      those 'qmlRegisterType' names.

    ValueError
      The name begins with no capital letter, so that no QML text could use
      it, a number of the version is not from 0 to 254, or Qt refuses them.
    """
    return PythonTypes.register(
        type_, uri, versionMajor, versionMinor, qmlName, reason)


qmlRegisterUncreatableType = _Function.qmlRegisterUncreatableType
