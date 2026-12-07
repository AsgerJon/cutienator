"""
QObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobject.h, Qt 6.12.0. Changes made here are lost, save
#  '_matchesChild', '_checkFind', 'findChild', 'findChildren',
#  'moveToThread', written by hand on 2026-12-01 and kept by hand (the last
#  on 2026-12-03), and 'bindableObjectName', written by hand on 2026-12-04
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt, QHash, QList, QMap, QMetaObject, QSet, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QBindingStorage, QByteArray, QChildEvent, QEvent, QMetaMethod
  from . import QBindable, QObjectPrivate, QThread, QTimerEvent, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChildEvent = WAIT['QChildEvent']
  QEvent = WAIT['QEvent']
  QMetaMethod = WAIT['QMetaMethod']
  QObjectPrivate = WAIT['QObjectPrivate']
  QThread = WAIT['QThread']
  QTimerEvent = WAIT['QTimerEvent']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QObject(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QObject: a plain Python object standing in front of
  one C++ QObject.

  What exists
  -----------

  Every function of Qt's QObject that has a ritual and that Python can call
  so far, 48 names in all: 'metaObject', 'tr', 'd_func', 'event',
  'eventFilter', 'objectName', 'setObjectName', 'isWidgetType',
  'isWindowType', 'isQuickItemType', 'isQmlExposed', 'signalsBlocked',
  'blockSignals', 'thread', 'moveToThread', 'startTimer', 'killTimer',
  'children', 'setParent', 'installEventFilter', 'removeEventFilter',
  'connect', 'disconnect', 'dumpObjectTree', 'dumpObjectInfo', 'setProperty',
  'property', 'dynamicPropertyNames', 'bindingStorage', 'destroyed',
  'objectNameChanged', 'parent', 'inherits', 'deleteLater', 'sender',
  'senderSignalIndex', 'receivers', 'isSignalConnected', 'timerEvent',
  'childEvent', 'customEvent', 'connectNotify', 'disconnectNotify',
  'doSetObjectName', 'doSetProperty', 'connectImpl', 'disconnectImpl',
  'bindableObjectName'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QObject::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QObject::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'const QObjectPrivate *QObject::d_func() const': takes in Python
    what 'QObjectPrivate *QObject::d_func()' takes.
  - Qt's 'QObject::~QObject()': the destructor: Python never removes a C++
    QObject.
  - Qt's 'int QObject::startTimer(std::chrono::nanoseconds time,
    Qt::TimerType timerType)': takes in Python what 'int
    QObject::startTimer(int interval, Qt::TimerType timerType)' takes.
  - Qt's 'bool QObject::disconnect(QMetaObject::Connection &a0)': takes in
    Python what 'bool QObject::disconnect(const QMetaObject::Connection &a0)'
    takes.
  - Qt's 'bool QObject::disconnect(QMetaObject::Connection &&conn)': takes a
    type Python has no way to hand over yet.
  - Qt's 'bool QObject::setProperty(const char *name, QVariant &&value)':
    takes a type Python has no way to hand over yet.
  - Qt's 'const QBindingStorage *QObject::bindingStorage() const': takes in
    Python what 'QBindingStorage *QObject::bindingStorage()' takes.

  What has no ritual
  ------------------

  14 of the 80 functions Qt declares: 10 a template; 2 not a gap; 2
  forbidden.

  What to expect
  --------------

  - The C++ QObject is created at the first use, not by 'QObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QObject.
  - Qt tells when it has removed the C++ QObject. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's QObject that has no cute function yet,
    'bindableObjectName', 'findChild', 'findChildren', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QObject::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QObject::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QObject2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(THIS, str, THIS, str)
  @overload(THIS, str, THIS, NoneType)
  @overload(THIS, str, NoneType, str)
  @overload(THIS, str, NoneType, NoneType)
  @overload(THIS, NoneType, THIS, str)
  @overload(THIS, NoneType, THIS, NoneType)
  @overload(THIS, NoneType, NoneType, str)
  @overload(THIS, NoneType, NoneType, NoneType)
  @overload(NoneType, str, THIS, str)
  @overload(NoneType, str, THIS, NoneType)
  @overload(NoneType, str, NoneType, str)
  @overload(NoneType, str, NoneType, NoneType)
  @overload(NoneType, NoneType, THIS, str)
  @overload(NoneType, NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, NoneType, str)
  @overload(NoneType, NoneType, NoneType, NoneType)
  @overload(THIS, str, THIS, str, Qt.ConnectionType)
  @overload(THIS, str, THIS, NoneType, Qt.ConnectionType)
  @overload(THIS, str, NoneType, str, Qt.ConnectionType)
  @overload(THIS, str, NoneType, NoneType, Qt.ConnectionType)
  @overload(THIS, NoneType, THIS, str, Qt.ConnectionType)
  @overload(THIS, NoneType, THIS, NoneType, Qt.ConnectionType)
  @overload(THIS, NoneType, NoneType, str, Qt.ConnectionType)
  @overload(THIS, NoneType, NoneType, NoneType, Qt.ConnectionType)
  @overload(NoneType, str, THIS, str, Qt.ConnectionType)
  @overload(NoneType, str, THIS, NoneType, Qt.ConnectionType)
  @overload(NoneType, str, NoneType, str, Qt.ConnectionType)
  @overload(NoneType, str, NoneType, NoneType, Qt.ConnectionType)
  @overload(NoneType, NoneType, THIS, str, Qt.ConnectionType)
  @overload(NoneType, NoneType, THIS, NoneType, Qt.ConnectionType)
  @overload(NoneType, NoneType, NoneType, str, Qt.ConnectionType)
  @overload(NoneType, NoneType, NoneType, NoneType, Qt.ConnectionType)
  def connect(
      sender: Optional[QObject],
      signal: Optional[str],
      receiver: Optional[QObject],
      member: Optional[str],
      type: Qt.ConnectionType = Qt.ConnectionType.AutoConnection,
  ) -> QMetaObject.Connection:
    """
    Calls Qt's 'QMetaObject::Connection QObject::connect(const QObject
    *sender, const char *signal, const QObject *receiver, const char *member,
    Qt::ConnectionType a4)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#connect

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    type : Qt.ConnectionType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ConnectionType.AutoConnection.

    Returns
    -------

    QMetaObject.Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QObject::connect(const QObject *sender, const
    #      char *signal, const QObject *receiver, const char *member,
    #      Qt::ConnectionType a4)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN7QObject7connectEPKS_PKcS1_S3_N2Qt14ConnectionTypeE',
        CuteMixin._addressOf(sender, 'QObject'), CuteMixin._bytesOf(signal),
        CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._bytesOf(member), type.value,
    )
    return QMetaObject.Connection._cuteOwning(address)

  @staticmethod
  @overload(THIS, QMetaMethod, THIS, QMetaMethod)
  @overload(THIS, QMetaMethod, NoneType, QMetaMethod)
  @overload(NoneType, QMetaMethod, THIS, QMetaMethod)
  @overload(NoneType, QMetaMethod, NoneType, QMetaMethod)
  @overload(THIS, QMetaMethod, THIS, QMetaMethod, Qt.ConnectionType)
  @overload(THIS, QMetaMethod, NoneType, QMetaMethod, Qt.ConnectionType)
  @overload(NoneType, QMetaMethod, THIS, QMetaMethod, Qt.ConnectionType)
  @overload(NoneType, QMetaMethod, NoneType, QMetaMethod, Qt.ConnectionType)
  def connect(
      sender: Optional[QObject],
      signal: QMetaMethod,
      receiver: Optional[QObject],
      method: QMetaMethod,
      type: Qt.ConnectionType = Qt.ConnectionType.AutoConnection,
  ) -> QMetaObject.Connection:
    """
    Calls Qt's 'QMetaObject::Connection QObject::connect(const QObject
    *sender, const QMetaMethod &signal, const QObject *receiver, const
    QMetaMethod &method, Qt::ConnectionType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#connect

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    method : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.

    type : Qt.ConnectionType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ConnectionType.AutoConnection.

    Returns
    -------

    QMetaObject.Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QObject::connect(const QObject *sender, const
    #      QMetaMethod &signal, const QObject *receiver, const QMetaMethod
    #      &method, Qt::ConnectionType type)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN7QObject7connectEPKS_RK11QMetaMethodS1_S4_N2Qt14Connectio'
        'nTypeE',
        CuteMixin._addressOf(sender, 'QObject'), CuteMixin._valueOf(signal),
        CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._valueOf(method), type.value,
    )
    return QMetaObject.Connection._cuteOwning(address)

  @overload(THIS, str, str)
  @overload(THIS, str, NoneType)
  @overload(THIS, NoneType, str)
  @overload(THIS, NoneType, NoneType)
  @overload(NoneType, str, str)
  @overload(NoneType, str, NoneType)
  @overload(NoneType, NoneType, str)
  @overload(NoneType, NoneType, NoneType)
  @overload(THIS, str, str, Qt.ConnectionType)
  @overload(THIS, str, NoneType, Qt.ConnectionType)
  @overload(THIS, NoneType, str, Qt.ConnectionType)
  @overload(THIS, NoneType, NoneType, Qt.ConnectionType)
  @overload(NoneType, str, str, Qt.ConnectionType)
  @overload(NoneType, str, NoneType, Qt.ConnectionType)
  @overload(NoneType, NoneType, str, Qt.ConnectionType)
  @overload(NoneType, NoneType, NoneType, Qt.ConnectionType)
  def connect(
      self,
      sender: Optional[QObject],
      signal: Optional[str],
      member: Optional[str],
      type: Qt.ConnectionType = Qt.ConnectionType.AutoConnection,
  ) -> QMetaObject.Connection:
    """
    Calls Qt's 'QMetaObject::Connection QObject::connect(const QObject
    *sender, const char *signal, const char *member, Qt::ConnectionType type)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#connect

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    type : Qt.ConnectionType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ConnectionType.AutoConnection.

    Returns
    -------

    QMetaObject.Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QObject::connect(const QObject *sender, const
    #      char *signal, const char *member, Qt::ConnectionType type) const
    address = self._callAs(
        'QObject',
        'ritual_ZNK7QObject7connectEPKS_PKcS3_N2Qt14ConnectionTypeE',
        self._addressOf(sender, 'QObject'), self._bytesOf(signal),
        self._bytesOf(member), type.value,
    )
    return QMetaObject.Connection._cuteOwning(address)

  @overload(THIS, str, THIS, str)
  @overload(THIS, str, THIS, NoneType)
  @overload(THIS, str, NoneType, str)
  @overload(THIS, str, NoneType, NoneType)
  @overload(THIS, NoneType, THIS, str)
  @overload(THIS, NoneType, THIS, NoneType)
  @overload(THIS, NoneType, NoneType, str)
  @overload(THIS, NoneType, NoneType, NoneType)
  @overload(NoneType, str, THIS, str)
  @overload(NoneType, str, THIS, NoneType)
  @overload(NoneType, str, NoneType, str)
  @overload(NoneType, str, NoneType, NoneType)
  @overload(NoneType, NoneType, THIS, str)
  @overload(NoneType, NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, NoneType, str)
  @overload(NoneType, NoneType, NoneType, NoneType)
  @overload(THIS, str, THIS, str, Qt.ConnectionType)
  @overload(THIS, str, THIS, NoneType, Qt.ConnectionType)
  @overload(THIS, str, NoneType, str, Qt.ConnectionType)
  @overload(THIS, str, NoneType, NoneType, Qt.ConnectionType)
  @overload(THIS, NoneType, THIS, str, Qt.ConnectionType)
  @overload(THIS, NoneType, THIS, NoneType, Qt.ConnectionType)
  @overload(THIS, NoneType, NoneType, str, Qt.ConnectionType)
  @overload(THIS, NoneType, NoneType, NoneType, Qt.ConnectionType)
  @overload(NoneType, str, THIS, str, Qt.ConnectionType)
  @overload(NoneType, str, THIS, NoneType, Qt.ConnectionType)
  @overload(NoneType, str, NoneType, str, Qt.ConnectionType)
  @overload(NoneType, str, NoneType, NoneType, Qt.ConnectionType)
  @overload(NoneType, NoneType, THIS, str, Qt.ConnectionType)
  @overload(NoneType, NoneType, THIS, NoneType, Qt.ConnectionType)
  @overload(NoneType, NoneType, NoneType, str, Qt.ConnectionType)
  @overload(NoneType, NoneType, NoneType, NoneType, Qt.ConnectionType)
  @overload(THIS, QMetaMethod, THIS, QMetaMethod)
  @overload(THIS, QMetaMethod, NoneType, QMetaMethod)
  @overload(NoneType, QMetaMethod, THIS, QMetaMethod)
  @overload(NoneType, QMetaMethod, NoneType, QMetaMethod)
  @overload(THIS, QMetaMethod, THIS, QMetaMethod, Qt.ConnectionType)
  @overload(THIS, QMetaMethod, NoneType, QMetaMethod, Qt.ConnectionType)
  @overload(NoneType, QMetaMethod, THIS, QMetaMethod, Qt.ConnectionType)
  @overload(NoneType, QMetaMethod, NoneType, QMetaMethod, Qt.ConnectionType)
  def connect(
      self,
      *args: object,
      **kwargs: object,
  ) -> QMetaObject.Connection:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QObject.connect(...)', which calls
    one of:
    - Qt's 'static QMetaObject::Connection QObject::connect(const QObject
      *sender, const char *signal, const QObject *receiver, const char
      *member, Qt::ConnectionType a4)'
    - Qt's 'static QMetaObject::Connection QObject::connect(const QObject
      *sender, const QMetaMethod &signal, const QObject *receiver, const
      QMetaMethod &method, Qt::ConnectionType type)'
    """
    return QObject.connect(*args, **kwargs)

  @staticmethod
  @overload(THIS, str, THIS, str)
  @overload(THIS, str, THIS, NoneType)
  @overload(THIS, str, NoneType, str)
  @overload(THIS, str, NoneType, NoneType)
  @overload(THIS, NoneType, THIS, str)
  @overload(THIS, NoneType, THIS, NoneType)
  @overload(THIS, NoneType, NoneType, str)
  @overload(THIS, NoneType, NoneType, NoneType)
  @overload(NoneType, str, THIS, str)
  @overload(NoneType, str, THIS, NoneType)
  @overload(NoneType, str, NoneType, str)
  @overload(NoneType, str, NoneType, NoneType)
  @overload(NoneType, NoneType, THIS, str)
  @overload(NoneType, NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, NoneType, str)
  @overload(NoneType, NoneType, NoneType, NoneType)
  def disconnect(
      sender: Optional[QObject],
      signal: Optional[str],
      receiver: Optional[QObject],
      member: Optional[str],
  ) -> bool:
    """
    Calls Qt's 'bool QObject::disconnect(const QObject *sender, const char
    *signal, const QObject *receiver, const char *member)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#disconnect

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  bool QObject::disconnect(const QObject *sender, const char *signal,
    #      const QObject *receiver, const char *member)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QObject10disconnectEPKS_PKcS1_S3_',
        CuteMixin._addressOf(sender, 'QObject'), CuteMixin._bytesOf(signal),
        CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._bytesOf(member),
    )

  @staticmethod
  @overload(THIS, QMetaMethod, THIS, QMetaMethod)
  @overload(THIS, QMetaMethod, NoneType, QMetaMethod)
  @overload(NoneType, QMetaMethod, THIS, QMetaMethod)
  @overload(NoneType, QMetaMethod, NoneType, QMetaMethod)
  def disconnect(
      sender: Optional[QObject],
      signal: QMetaMethod,
      receiver: Optional[QObject],
      member: QMetaMethod,
  ) -> bool:
    """
    Calls Qt's 'bool QObject::disconnect(const QObject *sender, const
    QMetaMethod &signal, const QObject *receiver, const QMetaMethod
    &member)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#disconnect

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  bool QObject::disconnect(const QObject *sender, const QMetaMethod
    #      &signal, const QObject *receiver, const QMetaMethod &member)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QObject10disconnectEPKS_RK11QMetaMethodS1_S4_',
        CuteMixin._addressOf(sender, 'QObject'), CuteMixin._valueOf(signal),
        CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._valueOf(member),
    )

  @overload()
  @overload(str)
  @overload(NoneType)
  @overload(str, THIS)
  @overload(str, NoneType)
  @overload(NoneType, THIS)
  @overload(NoneType, NoneType)
  @overload(str, THIS, str)
  @overload(str, THIS, NoneType)
  @overload(str, NoneType, str)
  @overload(str, NoneType, NoneType)
  @overload(NoneType, THIS, str)
  @overload(NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, str)
  @overload(NoneType, NoneType, NoneType)
  def disconnect(
      self,
      signal: Optional[str] = None,
      receiver: Optional[QObject] = None,
      member: Optional[str] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QObject::disconnect(const char *signal, const QObject
    *receiver, const char *member) const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#disconnect

    Parameters
    ----------

    signal : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.
    """
    #  bool QObject::disconnect(const char *signal, const QObject *receiver,
    #      const char *member) const
    return self._callAs(
        'QObject', 'ritual_ZNK7QObject10disconnectEPKcPKS_S1_',
        self._bytesOf(signal), self._addressOf(receiver, 'QObject'),
        self._bytesOf(member),
    )

  @overload(THIS)
  @overload(THIS, str)
  @overload(THIS, NoneType)
  @overload(NoneType, str)
  def disconnect(
      self,
      receiver: Optional[QObject],
      member: Optional[str] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QObject::disconnect(const QObject *receiver, const char
    *member) const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#disconnect

    Parameters
    ----------

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.
    """
    #  bool QObject::disconnect(const QObject *receiver, const char *member)
    #      const
    return self._callAs(
        'QObject', 'ritual_ZNK7QObject10disconnectEPKS_PKc',
        self._addressOf(receiver, 'QObject'), self._bytesOf(member),
    )

  @staticmethod
  @overload(QMetaObject.Connection)
  def disconnect(connection: QMetaObject.Connection) -> bool:
    """
    Calls Qt's 'bool QObject::disconnect(const QMetaObject::Connection &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#disconnect

    Parameters
    ----------

    connection : QMetaObject.Connection
      Passed on as a value: Qt reads the C++ QMetaObject::Connection, which
      stays Python's own.
    """
    #  bool QObject::disconnect(const QMetaObject::Connection &a0)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN7QObject10disconnectERKN11QMetaObject10ConnectionE',
        CuteMixin._valueOf(connection),
    )

  @overload(THIS, str, THIS, str)
  @overload(THIS, str, THIS, NoneType)
  @overload(THIS, str, NoneType, str)
  @overload(THIS, str, NoneType, NoneType)
  @overload(THIS, NoneType, THIS, str)
  @overload(THIS, NoneType, THIS, NoneType)
  @overload(THIS, NoneType, NoneType, str)
  @overload(THIS, NoneType, NoneType, NoneType)
  @overload(NoneType, str, THIS, str)
  @overload(NoneType, str, THIS, NoneType)
  @overload(NoneType, str, NoneType, str)
  @overload(NoneType, str, NoneType, NoneType)
  @overload(NoneType, NoneType, THIS, str)
  @overload(NoneType, NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, NoneType, str)
  @overload(NoneType, NoneType, NoneType, NoneType)
  @overload(THIS, QMetaMethod, THIS, QMetaMethod)
  @overload(THIS, QMetaMethod, NoneType, QMetaMethod)
  @overload(NoneType, QMetaMethod, THIS, QMetaMethod)
  @overload(NoneType, QMetaMethod, NoneType, QMetaMethod)
  @overload(QMetaObject.Connection)
  def disconnect(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QObject.disconnect(...)', which
    calls one of:
    - Qt's 'static bool QObject::disconnect(const QObject *sender, const char
      *signal, const QObject *receiver, const char *member)'
    - Qt's 'static bool QObject::disconnect(const QObject *sender, const
      QMetaMethod &signal, const QObject *receiver, const QMetaMethod
      &member)'
    - Qt's 'static bool QObject::disconnect(const QMetaObject::Connection
      &a0)'
    """
    return QObject.disconnect(*args, **kwargs)

  @staticmethod
  @overload(
      THIS, object, THIS, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType, object, QMetaObject,
  )
  @overload(
      THIS, object, THIS, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType, object, NoneType,
  )
  @overload(
      THIS, object, THIS, object, NoneType, Qt.ConnectionType, object,
      QMetaObject,
  )
  @overload(
      THIS, object, THIS, object, NoneType, Qt.ConnectionType, object,
      NoneType,
  )
  @overload(
      THIS, object, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType, object, QMetaObject,
  )
  @overload(
      THIS, object, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType, object, NoneType,
  )
  @overload(
      THIS, object, NoneType, object, NoneType, Qt.ConnectionType, object,
      QMetaObject,
  )
  @overload(
      THIS, object, NoneType, object, NoneType, Qt.ConnectionType, object,
      NoneType,
  )
  @overload(
      NoneType, object, THIS, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType, object, QMetaObject,
  )
  @overload(
      NoneType, object, THIS, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType, object, NoneType,
  )
  @overload(
      NoneType, object, THIS, object, NoneType, Qt.ConnectionType, object,
      QMetaObject,
  )
  @overload(
      NoneType, object, THIS, object, NoneType, Qt.ConnectionType, object,
      NoneType,
  )
  @overload(
      NoneType, object, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType, object, QMetaObject,
  )
  @overload(
      NoneType, object, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType, object, NoneType,
  )
  @overload(
      NoneType, object, NoneType, object, NoneType, Qt.ConnectionType,
      object, QMetaObject,
  )
  @overload(
      NoneType, object, NoneType, object, NoneType, Qt.ConnectionType,
      object, NoneType,
  )
  def connectImpl(
      sender: Optional[QObject],
      signal: object,
      receiver: Optional[QObject],
      slotPtr: object,
      slot: Optional[QtPrivate.QSlotObjectBase],
      type: Qt.ConnectionType,
      types: object,
      senderMetaObject: Optional[QMetaObject],
  ) -> QMetaObject.Connection:
    """
    Calls Qt's 'QMetaObject::Connection QObject::connectImpl(const QObject
    *sender, void **signal, const QObject *receiver, void **slotPtr,
    QtPrivate::QSlotObjectBase *slot, Qt::ConnectionType type, const int
    *types, const QMetaObject *senderMetaObject)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#connectImpl

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slotPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    slot : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Qt.ConnectionType
      Passed on as its number.

    types : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    senderMetaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QMetaObject.Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QObject::connectImpl(const QObject *sender,
    #      void **signal, const QObject *receiver, void **slotPtr,
    #      QtPrivate::QSlotObjectBase *slot, Qt::ConnectionType type, const
    #      int *types, const QMetaObject *senderMetaObject)
    signal = CuteMixin._memoryOf(signal, ctypes.c_void_p, True)
    slotPtr = CuteMixin._memoryOf(slotPtr, ctypes.c_void_p, True)
    types = CuteMixin._memoryOf(types, ctypes.c_int, False)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN7QObject11connectImplEPKS_PPvS1_S3_PN9QtPrivate15QSlotObj'
        'ectBaseEN2Qt14ConnectionTypeEPKiPK11QMetaObject',
        CuteMixin._addressOf(sender, 'QObject'), signal[0],
        CuteMixin._addressOf(receiver, 'QObject'), slotPtr[0],
        CuteMixin._addressOf(slot, 'QtPrivate::QSlotObjectBase'), type.value,
        types[0], CuteMixin._addressOf(senderMetaObject, 'QMetaObject'),
    )
    return QMetaObject.Connection._cuteOwning(address)

  @staticmethod
  @overload(THIS, object, THIS, object, QMetaObject)
  @overload(THIS, object, THIS, object, NoneType)
  @overload(THIS, object, NoneType, object, QMetaObject)
  @overload(THIS, object, NoneType, object, NoneType)
  @overload(NoneType, object, THIS, object, QMetaObject)
  @overload(NoneType, object, THIS, object, NoneType)
  @overload(NoneType, object, NoneType, object, QMetaObject)
  @overload(NoneType, object, NoneType, object, NoneType)
  def disconnectImpl(
      sender: Optional[QObject],
      signal: object,
      receiver: Optional[QObject],
      slot: object,
      senderMetaObject: Optional[QMetaObject],
  ) -> bool:
    """
    Calls Qt's 'bool QObject::disconnectImpl(const QObject *sender, void
    **signal, const QObject *receiver, void **slot, const QMetaObject
    *senderMetaObject)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#disconnectImpl

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slot : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    senderMetaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QObject::disconnectImpl(const QObject *sender, void **signal,
    #      const QObject *receiver, void **slot, const QMetaObject
    #      *senderMetaObject)
    signal = CuteMixin._memoryOf(signal, ctypes.c_void_p, True)
    slot = CuteMixin._memoryOf(slot, ctypes.c_void_p, True)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN7QObject14disconnectImplEPKS_PPvS1_S3_PK11QMetaObject',
        CuteMixin._addressOf(sender, 'QObject'), signal[0],
        CuteMixin._addressOf(receiver, 'QObject'), slot[0],
        CuteMixin._addressOf(senderMetaObject, 'QMetaObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QObject'
  #  The signals Qt declares in QObject, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('destroyed', 'objectNameChanged')

  #  Qt can watch a QObject and tell when it has removed it. Every class
  #  built on this one is a QObject too, and inherits this.
  __watched_by_qt__ = True

  #  What C++ makes a QObject of, unasked, where a QObject is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QObject is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QObjectPrivate',)

  #  A C++ QObject Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QObject'

  #  The functions Qt calls itself that QObject is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'event': (
          ('_ZN7QObject5eventEP6QEvent',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QEvent'),
           )),
      ),
      'eventFilter': (
          ('_ZN7QObject11eventFilterEPS_P6QEvent',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'address', 'QtCore:QEvent'),
           )),
      ),
      'timerEvent': (
          ('_ZN7QObject10timerEventEP11QTimerEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QTimerEvent'),
           )),
      ),
      'childEvent': (
          ('_ZN7QObject10childEventEP11QChildEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QChildEvent'),
           )),
      ),
      'customEvent': (
          ('_ZN7QObject11customEventEP6QEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QEvent'),
           )),
      ),
      'connectNotify': (
          ('_ZN7QObject13connectNotifyERK11QMetaMethod',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QMetaMethod'),
           )),
      ),
      'disconnectNotify': (
          ('_ZN7QObject16disconnectNotifyERK11QMetaMethod',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QMetaMethod'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QObject::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QObject::metaObject() const
    address = self._callAs('QObject', 'ritual_ZNK7QObject10metaObjectEv')
    return QMetaObject._cuteAt(address)

  def objectName(self) -> str:
    """
    Calls Qt's 'QString QObject::objectName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#objectName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QObject::objectName() const
    return self._callAs('QObject', 'ritual_ZNK7QObject10objectNameEv')

  def isWidgetType(self) -> bool:
    """
    Calls Qt's 'bool QObject::isWidgetType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#isWidgetType
    """
    #  bool QObject::isWidgetType() const
    return self._callAs('QObject', 'ritual_ZNK7QObject12isWidgetTypeEv')

  def isWindowType(self) -> bool:
    """
    Calls Qt's 'bool QObject::isWindowType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#isWindowType
    """
    #  bool QObject::isWindowType() const
    return self._callAs('QObject', 'ritual_ZNK7QObject12isWindowTypeEv')

  def isQuickItemType(self) -> bool:
    """
    Calls Qt's 'bool QObject::isQuickItemType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#isQuickItemType
    """
    #  bool QObject::isQuickItemType() const
    return self._callAs('QObject', 'ritual_ZNK7QObject15isQuickItemTypeEv')

  def isQmlExposed(self) -> bool:
    """
    Calls Qt's 'bool QObject::isQmlExposed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#isQmlExposed
    """
    #  bool QObject::isQmlExposed() const
    return self._callAs('QObject', 'ritual_ZNK7QObject12isQmlExposedEv')

  def signalsBlocked(self) -> bool:
    """
    Calls Qt's 'bool QObject::signalsBlocked() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#signalsBlocked
    """
    #  bool QObject::signalsBlocked() const
    return self._callAs('QObject', 'ritual_ZNK7QObject14signalsBlockedEv')

  def thread(self) -> Optional[QThread]:
    """
    Calls Qt's 'QThread *QObject::thread() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#thread

    Returns
    -------

    Optional[QThread]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QThread *QObject::thread() const
    address = self._callAs('QObject', 'ritual_ZNK7QObject6threadEv')
    from . import QThread
    return QThread._cuteAt(address)

  def children(self) -> QList[QObject]:
    """
    Calls Qt's 'const QObjectList &QObject::children() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#children

    Returns
    -------

    QList[QObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QObjectList &QObject::children() const
    address = self._callAs('QObject', 'ritual_ZNK7QObject8childrenEv')
    return QList[QObject]._cuteOwning(address)

  @overload(str)
  @overload(NoneType)
  def property(self, name: Optional[str]) -> QVariant:
    """
    Calls Qt's 'QVariant QObject::property(const char *name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#property

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QObject::property(const char *name) const
    address = self._callAs(
        'QObject', 'ritual_ZNK7QObject8propertyEPKc', self._bytesOf(name),
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  def dynamicPropertyNames(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QObject::dynamicPropertyNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#dynamicPropertyNames

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QObject::dynamicPropertyNames() const
    address = self._callAs(
        'QObject', 'ritual_ZNK7QObject20dynamicPropertyNamesEv',
    )
    from . import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def parent(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QObject::parent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#parent

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QObject::parent() const
    address = self._callAs('QObject', 'ritual_ZNK7QObject6parentEv')
    return QObject._cuteAt(address)

  @overload(str)
  @overload(NoneType)
  def inherits(self, classname: Optional[str]) -> bool:
    """
    Calls Qt's 'bool QObject::inherits(const char *classname) const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#inherits

    Parameters
    ----------

    classname : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  bool QObject::inherits(const char *classname) const
    return self._callAs(
        'QObject', 'ritual_ZNK7QObject8inheritsEPKc',
        self._bytesOf(classname),
    )

  def sender(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QObject::sender() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#sender

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QObject::sender() const
    address = self._callAs('QObject', 'ritual_ZNK7QObject6senderEv')
    return QObject._cuteAt(address)

  def senderSignalIndex(self) -> int:
    """
    Calls Qt's 'int QObject::senderSignalIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#senderSignalIndex
    """
    #  int QObject::senderSignalIndex() const
    return self._callAs('QObject', 'ritual_ZNK7QObject17senderSignalIndexEv')

  @overload(str)
  @overload(NoneType)
  def receivers(self, signal: Optional[str]) -> int:
    """
    Calls Qt's 'int QObject::receivers(const char *signal) const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#receivers

    Parameters
    ----------

    signal : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QObject::receivers(const char *signal) const
    return self._callAs(
        'QObject', 'ritual_ZNK7QObject9receiversEPKc', self._bytesOf(signal),
    )

  @overload(QMetaMethod)
  def isSignalConnected(self, signal: QMetaMethod) -> bool:
    """
    Calls Qt's 'bool QObject::isSignalConnected(const QMetaMethod &signal)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#isSignalConnected

    Parameters
    ----------

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  bool QObject::isSignalConnected(const QMetaMethod &signal) const
    return self._callAs(
        'QObject', 'ritual_ZNK7QObject17isSignalConnectedERK11QMetaMethod',
        self._valueOf(signal),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setObjectName(self, name: str) -> None:
    """
    Calls Qt's 'void QObject::setObjectName(QAnyStringView name)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#setObjectName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QObject::setObjectName(QAnyStringView name)
    self._callAs(
        'QObject', 'ritual_ZN7QObject13setObjectNameE14QAnyStringView', name,
    )

  @overload(THIS)
  @overload(NoneType)
  def setParent(self, parent: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QObject::setParent(QObject *parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#setParent

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObject::setParent(QObject *parent)
    self._callAs(
        'QObject', 'ritual_ZN7QObject9setParentEPS_',
        self._addressOf(parent, 'QObject'),
    )

  @overload(str, QVariant)
  @overload(NoneType, QVariant)
  def setProperty(self, name: Optional[str], value: QVariant) -> bool:
    """
    Calls Qt's 'bool QObject::setProperty(const char *name, const QVariant
    &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#setProperty

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QObject::setProperty(const char *name, const QVariant &value)
    return self._callAs(
        'QObject', 'ritual_ZN7QObject11setPropertyEPKcRK8QVariant',
        self._bytesOf(name), self._valueOf(value),
    )

  @staticmethod
  def _checkFind(kind: Any, name: Any, options: Any) -> None:
    """
    Raises where what 'findChild' or 'findChildren' is given is not what
    they take.

    Raises
    ------

    TypeError
      The kind is no class, the name no text, None or
      'QRegularExpression', or the options no 'Qt.FindChildOption'.
    """
    from . import QRegularExpression
    if not isinstance(kind, type):
      raise TypeError('A class to find is a class, as QPushButton, not %r.'
                      % (kind,))
    if name is not None and not isinstance(name, (str, QRegularExpression)):
      raise TypeError('A name to find is a text, None for any name, or a '
                      'QRegularExpression, not %r.' % (name,))
    if not isinstance(options, Qt.FindChildOption):
      raise TypeError("The options of a search are a 'Qt.FindChildOption', "
                      'not %r.' % (options,))

  @staticmethod
  def _matchesChild(child: QObject, kind: type, name: Any) -> bool:
    """
    Tells whether a child is what 'findChild' and 'findChildren' look
    for: of the class or built on it, with the name, any name for None, or
    a name the 'QRegularExpression' matches. Written by hand, as the two
    are.
    """
    if not isinstance(child, kind):
      return False
    if name is None:
      return True
    if isinstance(name, str):
      return child.objectName() == name
    return name.match(child.objectName()).hasMatch()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(THIS)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QObject::QObject(QObject *parent)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#QObject

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QObject::QObject(QObject *parent)
    self._noteCreation(QObject, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QObjectC1EPS_',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QObjectPrivate)
  @overload(QObjectPrivate, THIS)
  @overload(QObjectPrivate, NoneType)
  def __init__(
      self,
      dd: QObjectPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QObject::QObject(QObjectPrivate &dd,
    QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#QObject

    Parameters
    ----------

    dd : QObjectPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QObject::QObject(QObjectPrivate &dd, QObject *parent)
    self._noteCreation(QObject, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QObjectC1ER14QObjectPrivatePS_',
        self._addressOf(dd, 'QObjectPrivate'), self._addressOf(parent,
        'QObject'),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def d_func(self) -> Optional[QObjectPrivate]:
    """
    Calls Qt's 'QObjectPrivate *QObject::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#d_func

    Returns
    -------

    Optional[QObjectPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObjectPrivate *QObject::d_func()
    address = self._callAs('QObject', 'ritual_ZN7QObject6d_funcEv')
    from . import QObjectPrivate
    return QObjectPrivate._cuteAt(address)

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QObject::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QObject::event(QEvent *event)
    ritual = 'ritual_ZN7QObject5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QObject5eventEP6QEvent'
    return self._callAs('QObject', ritual, self._addressOf(event))

  @overload(THIS, QEvent)
  @overload(THIS, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def eventFilter(
      self,
      watched: Optional[QObject],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QObject::eventFilter(QObject *watched, QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#eventFilter

    Parameters
    ----------

    watched : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QObject::eventFilter(QObject *watched, QEvent *event)
    ritual = 'ritual_ZN7QObject11eventFilterEPS_P6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QObject11eventFilterEPS_P6QEvent'
    return self._callAs(
        'QObject', ritual,
        self._addressOf(watched, 'QObject'), self._addressOf(event),
    )

  @overload(bool)
  def blockSignals(self, b: bool) -> bool:
    """
    Calls Qt's 'bool QObject::blockSignals(bool b)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#blockSignals

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  bool QObject::blockSignals(bool b)
    return self._callAs('QObject', 'ritual_ZN7QObject12blockSignalsEb', b)

  @overload(QThread)
  @overload(NoneType)
  def moveToThread(self, thread: Optional[QThread]) -> bool:
    """
    Calls Qt's 'bool QObject::moveToThread(QThread *thread,
    Qt::Disambiguated_t = Qt::Disambiguated)', written by hand on
    2026-12-03: Qt 6.12 adds the tag 'Qt::Disambiguated_t' only to tell
    this function apart from the one it replaces. The tag holds nothing
    and has its default, so Python never gives it; the ritual is handed
    the address of a byte, which it copies as the empty tag.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#moveToThread

    Parameters
    ----------

    thread : Optional[QThread]
      Passed on as the address of its C++ object. None is passed on as no
      object: the object then belongs to no thread, as in Qt.

    Returns
    -------

    bool
      Whether Qt moved it, as Qt says.
    """
    #  bool QObject::moveToThread(QThread *thread, Qt::Disambiguated_t a1)
    tag = ctypes.c_byte(0)
    return self._callAs(
        'QObject',
        'ritual_ZN7QObject12moveToThreadEP7QThreadN2Qt15Disambiguated_tE',
        self._addressOf(thread), ctypes.addressof(tag),
    )

  @overload(int)
  @overload(int, Qt.TimerType)
  def startTimer(
      self,
      interval: int,
      timerType: Qt.TimerType = Qt.TimerType.CoarseTimer,
  ) -> int:
    """
    Calls Qt's 'int QObject::startTimer(int interval, Qt::TimerType
    timerType)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#startTimer

    Parameters
    ----------

    interval : int
      Passed on as it is.

    timerType : Qt.TimerType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TimerType.CoarseTimer.
    """
    #  int QObject::startTimer(int interval, Qt::TimerType timerType)
    return self._callAs(
        'QObject', 'ritual_ZN7QObject10startTimerEiN2Qt9TimerTypeE',
        interval, timerType.value,
    )

  @overload(int)
  def killTimer(self, id: int) -> None:
    """
    Calls Qt's 'void QObject::killTimer(int id)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#killTimer

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QObject::killTimer(int id)
    self._callAs('QObject', 'ritual_ZN7QObject9killTimerEi', id)

  @overload(Qt.TimerId)
  def killTimer(self, id: Qt.TimerId) -> None:
    """
    Calls Qt's 'void QObject::killTimer(Qt::TimerId id)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#killTimer

    Parameters
    ----------

    id : Qt.TimerId
      Passed on as its number.
    """
    #  void QObject::killTimer(Qt::TimerId id)
    self._callAs(
        'QObject', 'ritual_ZN7QObject9killTimerEN2Qt7TimerIdE', id.value,
    )

  @overload(THIS)
  @overload(NoneType)
  def installEventFilter(self, filterObj: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QObject::installEventFilter(QObject *filterObj)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#installEventFilter

    Parameters
    ----------

    filterObj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObject::installEventFilter(QObject *filterObj)
    self._callAs(
        'QObject', 'ritual_ZN7QObject18installEventFilterEPS_',
        self._addressOf(filterObj, 'QObject'),
    )

  @overload(THIS)
  @overload(NoneType)
  def removeEventFilter(self, obj: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QObject::removeEventFilter(QObject *obj)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#removeEventFilter

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObject::removeEventFilter(QObject *obj)
    self._callAs(
        'QObject', 'ritual_ZN7QObject17removeEventFilterEPS_',
        self._addressOf(obj, 'QObject'),
    )

  def dumpObjectTree(self) -> None:
    """
    Calls Qt's 'void QObject::dumpObjectTree() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#dumpObjectTree
    """
    #  void QObject::dumpObjectTree() const
    self._callAs('QObject', 'ritual_ZNK7QObject14dumpObjectTreeEv')

  def dumpObjectInfo(self) -> None:
    """
    Calls Qt's 'void QObject::dumpObjectInfo() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#dumpObjectInfo
    """
    #  void QObject::dumpObjectInfo() const
    self._callAs('QObject', 'ritual_ZNK7QObject14dumpObjectInfoEv')

  def bindingStorage(self) -> Optional[QBindingStorage]:
    """
    Calls Qt's 'QBindingStorage *QObject::bindingStorage()'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#bindingStorage

    Returns
    -------

    Optional[QBindingStorage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBindingStorage *QObject::bindingStorage()
    address = self._callAs('QObject', 'ritual_ZN7QObject14bindingStorageEv')
    from . import QBindingStorage
    return QBindingStorage._cuteAt(address)

  @overload()
  @overload(THIS)
  @overload(NoneType)
  def destroyed(self, a0: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'void QObject::destroyed(QObject *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#destroyed

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QObject::destroyed(QObject *a0)
    self._callAs(
        'QObject', 'ritual_ZN7QObject9destroyedEPS_',
        self._addressOf(a0, 'QObject'),
    )

  @overload(str)
  def objectNameChanged(self, objectName: str) -> None:
    """
    Calls Qt's 'void QObject::objectNameChanged(const QString &objectName,
    QPrivateSignal a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#objectNameChanged

    Parameters
    ----------

    objectName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QObject::objectNameChanged(const QString &objectName,
    #      QPrivateSignal a1)
    self._callAs(
        'QObject',
        'ritual_ZN7QObject17objectNameChangedERK7QStringNS_14QPrivateSignal'
        'E',
        objectName,
    )

  def deleteLater(self) -> None:
    """
    Calls Qt's 'void QObject::deleteLater()'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#deleteLater
    """
    #  void QObject::deleteLater()
    self._callAs('QObject', 'ritual_ZN7QObject11deleteLaterEv')

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, event: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QObject::timerEvent(QTimerEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#timerEvent

    Parameters
    ----------

    event : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObject::timerEvent(QTimerEvent *event)
    ritual = 'ritual_ZN7QObject10timerEventEP11QTimerEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QObject10timerEventEP11QTimerEvent'
    self._callAs('QObject', ritual, self._addressOf(event))

  @overload(QChildEvent)
  @overload(NoneType)
  def childEvent(self, event: Optional[QChildEvent]) -> None:
    """
    Calls Qt's 'void QObject::childEvent(QChildEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#childEvent

    Parameters
    ----------

    event : Optional[QChildEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObject::childEvent(QChildEvent *event)
    ritual = 'ritual_ZN7QObject10childEventEP11QChildEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QObject10childEventEP11QChildEvent'
    self._callAs('QObject', ritual, self._addressOf(event))

  @overload(QEvent)
  @overload(NoneType)
  def customEvent(self, event: Optional[QEvent]) -> None:
    """
    Calls Qt's 'void QObject::customEvent(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#customEvent

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObject::customEvent(QEvent *event)
    ritual = 'ritual_ZN7QObject11customEventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QObject11customEventEP6QEvent'
    self._callAs('QObject', ritual, self._addressOf(event))

  @overload(QMetaMethod)
  def connectNotify(self, signal: QMetaMethod) -> None:
    """
    Calls Qt's 'void QObject::connectNotify(const QMetaMethod &signal)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#connectNotify

    Parameters
    ----------

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  void QObject::connectNotify(const QMetaMethod &signal)
    ritual = 'ritual_ZN7QObject13connectNotifyERK11QMetaMethod'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QObject13connectNotifyERK11QMetaMethod'
    self._callAs('QObject', ritual, self._valueOf(signal))

  @overload(QMetaMethod)
  def disconnectNotify(self, signal: QMetaMethod) -> None:
    """
    Calls Qt's 'void QObject::disconnectNotify(const QMetaMethod &signal)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#disconnectNotify

    Parameters
    ----------

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  void QObject::disconnectNotify(const QMetaMethod &signal)
    ritual = 'ritual_ZN7QObject16disconnectNotifyERK11QMetaMethod'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QObject16disconnectNotifyERK11QMetaMethod'
    self._callAs('QObject', ritual, self._valueOf(signal))

  @overload(str)
  def doSetObjectName(self, name: str) -> None:
    """
    Calls Qt's 'void QObject::doSetObjectName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#doSetObjectName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QObject::doSetObjectName(const QString &name)
    self._callAs(
        'QObject', 'ritual_ZN7QObject15doSetObjectNameERK7QString', name,
    )

  @overload(str, QVariant, QVariant)
  @overload(str, QVariant, NoneType)
  @overload(NoneType, QVariant, QVariant)
  @overload(NoneType, QVariant, NoneType)
  def doSetProperty(
      self,
      name: Optional[str],
      value: QVariant,
      rvalue: Optional[QVariant],
  ) -> bool:
    """
    Calls Qt's 'bool QObject::doSetProperty(const char *name, const QVariant
    &value, QVariant *rvalue)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#doSetProperty

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    rvalue : Optional[QVariant]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QObject::doSetProperty(const char *name, const QVariant &value,
    #      QVariant *rvalue)
    return self._callAs(
        'QObject', 'ritual_ZN7QObject13doSetPropertyEPKcRK8QVariantPS2_',
        self._bytesOf(name), self._valueOf(value), self._addressOf(rvalue),
    )

  def bindableObjectName(self) -> QBindable:
    """
    Gives the binding of the property 'objectName', as Qt's
    'QBindable<QString> QObject::bindableObjectName()' does; see 'QBindable'.
    """
    from . import QBindable
    return QBindable(self, 'objectName')

  def findChild(self, kind: Optional[type] = None, name: Any = None,
                options: Any = None) -> Optional[QObject]:
    """
    Gives a child of the class, or built on it, with the name, or None
    where there is none; as Qt's template 'T
    QObject::findChild(QAnyStringView name, Qt::FindChildOptions options)
    const', 'findChild<QPushButton *>' being 'findChild(QPushButton)'.
    Written by hand: a template is no single function the generator can
    call.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#findChild

    As Qt: the children first, then, unless the options say
    'FindDirectChildrenOnly', the children of each child in turn, the
    first found given.

    Parameters
    ----------

    kind : type
      The cute class looked for, QObject when left out.

    name : Any
      The name, as 'objectName' gives it; None, as left out, for any.

    options : Any
      A 'Qt.FindChildOption'; 'FindChildrenRecursively' when left out.

    Returns
    -------

    Optional[QObject]
      The child found, or None.

    Raises
    ------

    TypeError
      As '_checkFind' says.
    """
    kind = QObject if kind is None else kind
    if options is None:
      options = Qt.FindChildOption.FindChildrenRecursively
    QObject._checkFind(kind, name, options)
    deep = options is Qt.FindChildOption.FindChildrenRecursively
    children = list(self.children())
    for child in children:
      if QObject._matchesChild(child, kind, name):
        return child
    if deep:
      for child in children:
        found = child.findChild(kind, name, options)
        if found is not None:
          return found
    return None

  def findChildren(self, kind: Optional[type] = None, name: Any = None,
                   options: Any = None) -> List[QObject]:
    """
    Gives every child of the class, or built on it, with the name, or a
    name the 'QRegularExpression' matches; as Qt's templates 'QList<T>
    QObject::findChildren(...) const', 'findChildren<QLabel *>' being
    'findChildren(QLabel)'. Written by hand: a template is no single
    function the generator can call.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#findChildren

    As Qt: each child, then, unless the options say
    'FindDirectChildrenOnly', its children, before the next child.

    Parameters
    ----------

    kind : type
      The cute class looked for, QObject when left out.

    name : Any
      The name, a 'QRegularExpression' the name matches, or None, as left
      out, for any.

    options : Any
      A 'Qt.FindChildOption'; 'FindChildrenRecursively' when left out.

    Returns
    -------

    List[QObject]
      The children found, in Qt's order.

    Raises
    ------

    TypeError
      As '_checkFind' says.
    """
    kind = QObject if kind is None else kind
    if options is None:
      options = Qt.FindChildOption.FindChildrenRecursively
    QObject._checkFind(kind, name, options)
    deep = options is Qt.FindChildOption.FindChildrenRecursively
    found = []
    for child in self.children():
      if QObject._matchesChild(child, kind, name):
        found.append(child)
      if deep:
        found.extend(child.findChildren(kind, name, options))
    return found


#  Qt's 'QList<QObject *>': the list of QObject, which 'QList[QObject]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QObject. Qt has a name of its own for it.
QObjectList = QList.createSpecialization(
    QObject, 'address',
    name='QObjectList',
    make='ritual_list_make_QObject_ptr',
    add='ritual_list_add_QObject_ptr',
    size='ritual_list_size_QObject_ptr',
    at='ritual_list_at_QObject_ptr',
    drop='ritual_list_drop_QObject_ptr',
)


#  Qt's 'QSet<QObject *>': the set of QObject, which 'QSet[QObject]' gives.
#  It is made here, so that there is one as soon as there can be a QObject.
QSet.createSpecialization(
    QObject, 'address',
    make='ritual_qset_make_QObject_ptr',
    add='ritual_qset_add_QObject_ptr',
    size='ritual_qset_size_QObject_ptr',
    at='ritual_qset_at_QObject_ptr',
    drop='ritual_qset_drop_QObject_ptr',
)


#  Qt's 'QHash<QObject *, bool>', which 'QHash[QObject, 'bool']' gives. It is
#  completed here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    QObject, 'bool', 'number',
    keyCrossing='address',
    make='ritual_map_make_QHash_QObject_ptr_bool',
    put='ritual_map_put_QHash_QObject_ptr_bool',
    size='ritual_map_size_QHash_QObject_ptr_bool',
    key='ritual_map_key_QHash_QObject_ptr_bool',
    value='ritual_map_value_QHash_QObject_ptr_bool',
    has='ritual_map_has_QHash_QObject_ptr_bool',
    get='ritual_map_get_QHash_QObject_ptr_bool',
    drop='ritual_map_drop_QHash_QObject_ptr_bool',
)


#  Qt's 'QHash<QString, QObject *>', which 'QHash[str, QObject]' gives. It is
#  completed here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    str, QObject, 'address',
    make='ritual_map_make_QHash_QString_QObject_ptr',
    put='ritual_map_put_QHash_QString_QObject_ptr',
    size='ritual_map_size_QHash_QString_QObject_ptr',
    key='ritual_map_key_QHash_QString_QObject_ptr',
    value='ritual_map_value_QHash_QString_QObject_ptr',
    has='ritual_map_has_QHash_QString_QObject_ptr',
    get='ritual_map_get_QHash_QString_QObject_ptr',
    drop='ritual_map_drop_QHash_QString_QObject_ptr',
)


#  Qt's 'QHash<int, QObject *>', which 'QHash[int, QObject]' gives. It is
#  completed here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    int, QObject, 'address',
    make='ritual_map_make_QHash_int_QObject_ptr',
    put='ritual_map_put_QHash_int_QObject_ptr',
    size='ritual_map_size_QHash_int_QObject_ptr',
    key='ritual_map_key_QHash_int_QObject_ptr',
    value='ritual_map_value_QHash_int_QObject_ptr',
    has='ritual_map_has_QHash_int_QObject_ptr',
    get='ritual_map_get_QHash_int_QObject_ptr',
    drop='ritual_map_drop_QHash_int_QObject_ptr',
)


#  Qt's 'QMap<int, QObject *>', which 'QMap[int, QObject]' gives. It is
#  completed here, in the file of the class whose rituals it has.
QMap.createSpecialization(
    int, QObject, 'address',
    make='ritual_map_make_QMap_int_QObject_ptr',
    put='ritual_map_put_QMap_int_QObject_ptr',
    size='ritual_map_size_QMap_int_QObject_ptr',
    key='ritual_map_key_QMap_int_QObject_ptr',
    value='ritual_map_value_QMap_int_QObject_ptr',
    has='ritual_map_has_QMap_int_QObject_ptr',
    get='ritual_map_get_QMap_int_QObject_ptr',
    drop='ritual_map_drop_QMap_int_QObject_ptr',
)
