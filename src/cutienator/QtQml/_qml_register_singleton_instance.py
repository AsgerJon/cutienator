"""
Qt's function 'qmlRegisterSingletonInstance', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..QtCore import QObject
from ._python_types import PythonTypes


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(type, str, int, int, str, QObject)
  def qmlRegisterSingletonInstance(
      type_: type,
      uri: str,
      versionMajor: int,
      versionMinor: int,
      typeName: str,
      cppObject: QObject,
  ) -> int:
    """
    Does what Qt's 'int qmlRegisterSingletonInstance<T>(const char *uri, int
    versionMajor, int versionMinor, const char *typeName, T *cppObject)' does
    for a class of C++: has an object the program made be a singleton of a
    module.

        backend = Backend()
        qmlRegisterSingletonInstance(
            Backend, 'Own', 1, 0, 'Backend', backend)

    and in QML:

        import Own 1.0
        Text { text: Backend.title }

    The object stays the program's, and is kept for as long as the program
    runs, or until Qt removes it. One engine alone can use it: another one
    says so, and finds nothing there.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterSingletonInstance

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

    typeName : str
      The name in QML, with a capital letter first. Passed on as the bytes of
      the text.

    cppObject : QObject
      The object, of that class.

    Returns
    -------

    int
      The number of the type.

    Raises
    ------

    TypeException
      'type_' is not built on QObject, or the object is none of it.

    TypeError
      'type_' is Qt's own class.

    NotImplementedError
      The class has properties, and is built on another class of Qt than
      those 'qmlRegisterType' names.

    ValueError
      The name begins with no capital letter, so that no QML text could use
      it, a number of the version is not from 0 to 254, or Qt refuses them.
    """
    return PythonTypes.registerSingleton(
        type_, uri, versionMajor, versionMinor, typeName,
        instance=cppObject)


qmlRegisterSingletonInstance = _Function.qmlRegisterSingletonInstance
