"""
Qt's function 'qmlRegisterUncreatableMetaObject', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole (the ledger's P210), and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QMetaObject
from ._python_types import PythonTypes


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QMetaObject, str, int, int, str, str)
  def qmlRegisterUncreatableMetaObject(
      staticMetaObject: QMetaObject,
      uri: str,
      versionMajor: int,
      versionMinor: int,
      qmlName: str,
      reason: str,
  ) -> int:
    """
    Calls Qt's 'int qmlRegisterUncreatableMetaObject(const QMetaObject
    &staticMetaObject, const char *uri, int versionMajor, int versionMinor,
    const char *qmlName, const QString &reason)': has a meta-object be a type
    of a module that QML makes no object of, for the members of its
    enumerating classes:

        class Kinds(QObject):

          class Kind(CuteNum):
            One = Kee[int](1)
            Two = Kee[int](2)

        qmlRegisterUncreatableMetaObject(
            QMetaObject.staticMetaObject(Kinds), 'Own', 1, 0, 'Kinds',
            'It has names alone.')

    and in QML: 'property int kind: Kinds.Two'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterUncreatableMetaObject

    Parameters
    ----------

    staticMetaObject : QMetaObject
      What 'QMetaObject.staticMetaObject' gives for a class, or for a
      namespace of Qt with one, as 'Qt'. Passed on as the address of the C++
      one, which QML keeps.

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

    ValueError
      The meta-object is one an object gave, or a copy, which QML would go on
      reading after it is gone. Or the name begins with no capital letter, so
      that no QML text could use it, a number of the version is not from 0 to
      254, or Qt refuses them.
    """
    #  int qmlRegisterUncreatableMetaObject(const QMetaObject
    #      &staticMetaObject, const char *uri, int versionMajor, int
    #      versionMinor, const char *qmlName, const QString &reason)
    if not staticMetaObject.__kept_for_good__:
      raise ValueError(
          "QML keeps the meta-object for as long as the program runs: hand "
          "it one 'QMetaObject.staticMetaObject' gives for a class.")
    PythonTypes.checkName(versionMajor, versionMinor, qmlName)
    number = Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_register_uncreatable_meta_object',
        staticMetaObject.uglySide.getAddress(), CuteMixin._bytesOf(uri),
        versionMajor, versionMinor, CuteMixin._bytesOf(qmlName), reason)
    return PythonTypes.checkNumber(number, uri, qmlName)


qmlRegisterUncreatableMetaObject = _Function.qmlRegisterUncreatableMetaObject
