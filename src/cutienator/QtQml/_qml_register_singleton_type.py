"""
Qt's function 'qmlRegisterSingletonType', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QUrl
from ._python_types import PythonTypes

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from collections.abc import Callable


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QUrl, str, int, int, str)
  def qmlRegisterSingletonType(
      url: QUrl,
      uri: str,
      versionMajor: int,
      versionMinor: int,
      qmlName: str,
  ) -> int:
    """
    Calls Qt's 'int qmlRegisterSingletonType(const QUrl &url, const char
    *uri, int versionMajor, int versionMinor, const char *qmlName)': has a
    file of QML be a type of a module that has one object, made as it is
    first asked for.

    The module is there for every engine from then on: 'import Own.Things
    1.0' in QML.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterSingletonType

    Parameters
    ----------

    url : QUrl
      Where the file is, whole: 'QUrl.fromLocalFile(path)'. Passed on as a
      value: Qt reads the C++ QUrl, which stays Python's own.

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
      The number of the type.

    Raises
    ------

    ValueError
      The address of the file is not whole, the name begins with no capital
      letter, so that no QML text could use it, or Qt refuses the two.
    """
    #  int qmlRegisterSingletonType(const QUrl &url, const char *uri, int
    #      versionMajor, int versionMinor, const char *qmlName)
    if url.isRelative():
      raise ValueError(
          "'qmlRegisterSingletonType' takes a whole address, as "
          "'QUrl.fromLocalFile(path)' gives it.")
    PythonTypes.checkName(versionMajor, versionMinor, qmlName)
    number = Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_register_singleton_type',
        CuteMixin._valueOf(url), CuteMixin._bytesOf(uri), versionMajor,
        versionMinor, CuteMixin._bytesOf(qmlName))
    if number < 0:
      raise ValueError('Qt takes no type %r of %r.' % (qmlName, uri))
    return number

  @staticmethod
  @overload(type, str, int, int, str)
  def qmlRegisterSingletonType(
      type_: type,
      uri: str,
      versionMajor: int,
      versionMinor: int,
      qmlName: str,
  ) -> int:
    """
    Does what Qt's 'int qmlRegisterSingletonType<T>(...)' does for a class of
    C++: has a class of the program be a type of a module that has one
    object, made by calling the class with nothing as a QML text first asks
    for it.

        qmlRegisterSingletonType(Backend, 'Own', 1, 0, 'Backend')

    and in QML:

        import Own 1.0
        Text { text: Backend.title }

    Each engine has an object of its own, and removes it as it goes. For an
    object the program makes itself see 'qmlRegisterSingletonInstance'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterSingletonType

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

    MissingImplementation
      An abstract method of the class is not written.

    ValueError
      The name begins with no capital letter, so that no QML text could use
      it, a number of the version is not from 0 to 254, or Qt refuses them.
    """
    return PythonTypes.registerSingleton(
        type_, uri, versionMajor, versionMinor, qmlName)

  @staticmethod
  @overload(type, str, int, int, str, object)
  def qmlRegisterSingletonType(
      type_: type,
      uri: str,
      versionMajor: int,
      versionMinor: int,
      qmlName: str,
      callback: Callable,
  ) -> int:
    """
    The same, with the function making the one object: it is called with the
    QQmlEngine asking for it, and gives an object of the class, which is the
    engine's from then on.

        qmlRegisterSingletonType(
            Backend, 'Own', 1, 0, 'Backend',
            lambda engine: Backend('by hand'))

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

    callback : Callable
      The function, kept for as long as the program runs. What it raises is
      raised where Python was, and QML says that there is no object.

    Returns
    -------

    int
      The number of the type.

    Raises
    ------

    TypeException
      'type_' is not built on QObject, or 'callback' can not be called.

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
        type_, uri, versionMajor, versionMinor, qmlName, callback)

  @staticmethod
  @overload(str, int, int, str, object)
  def qmlRegisterSingletonType(
      uri: str,
      versionMajor: int,
      versionMinor: int,
      typeName: str,
      callback: Callable,
  ) -> int:
    """
    Calls Qt's 'int qmlRegisterSingletonType(const char *uri, int
    versionMajor, int versionMinor, const char *typeName,
    std::function<QJSValue(QQmlEngine *, QJSEngine *)> callback)': has a
    value of JavaScript be a singleton of a module.

        def numbers(engine: QQmlEngine) -> QJSValue:
          value = engine.newObject()
          value.setProperty('answer', 42)
          return value

        qmlRegisterSingletonType('Own', 1, 0, 'Numbers', numbers)

    and in QML, 'Numbers.answer'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterSingletonType-1

    Parameters
    ----------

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

    callback : Callable
      Called with the QQmlEngine asking for the value, and gives a QJSValue;
      kept for as long as the program runs. What it raises is raised where
      Python was, and the value is 'undefined'.

    Returns
    -------

    int
      The number of the type.

    Raises
    ------

    TypeException
      'callback' can not be called.

    ValueError
      The name begins with no capital letter, so that no QML text could use
      it, a number of the version is not from 0 to 254, or Qt refuses them.
    """
    #  int qmlRegisterSingletonType(const char *uri, int versionMajor, int
    #      versionMinor, const char *typeName,
    #      std::function<QJSValue(QQmlEngine *, QJSEngine *)> callback)
    return PythonTypes.registerValue(
        uri, versionMajor, versionMinor, typeName, callback)


qmlRegisterSingletonType = _Function.qmlRegisterSingletonType
