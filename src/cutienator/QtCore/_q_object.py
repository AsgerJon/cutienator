"""
QObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobject.h, Qt 6.12.0. Changes made here are lost, save
#  '_matchesChild', '_checkFind', 'findChild', 'findChildren',
#  'moveToThread', 'objectNameChanged', written by hand on 2026-12-01, and
#  'connect', 'disconnect', written by hand on 2026-12-16, and kept by hand
#  (the last on 2026-12-03), and 'bindableObjectName', written by hand on
#  2026-12-04 and kept by hand, and 'setParent', 'deleteLater', written by
#  hand on 2026-12-12, and '__getattr__', '__setattr__', '__made_by_qml__',
#  written by hand on 2026-12-17, and 'tr', written by hand on 2026-12-22,
#  and 'inherits', written by hand on 2026-12-23, and '_refuseCircle',
#  'setParent', written by hand on 2026-12-23, and 'property', 'setProperty',
#  'deleteLater', written by hand on 2026-12-23, and 'connect', 'disconnect',
#  '__named_links__', '__links_noted__', '_noteLink', '_endLinks',
#  '_refuseMoving', 'setParent', 'deleteLater', written by hand on
#  2026-12-24, and '_refuseLeaving', 'setParent', written by hand on
#  2026-12-24, and '_findNamed', written by hand on 2026-12-24, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
import sys
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CheckedProperties, CuteMixin, MetaCute, NamedCall
from ..cute import Signal, WAIT
from ..occult import Rituals
from . import Qt, QHash, QList, QMetaObject, QMap, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Never, Optional

  from . import QBindingStorage, QByteArray, QChildEvent, QEvent, QMetaMethod
  from . import QBindable, QThread, QTimerEvent, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChildEvent = WAIT['QChildEvent']
  QEvent = WAIT['QEvent']
  QMetaMethod = WAIT['QMetaMethod']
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
  so far, 43 names in all: 'metaObject', 'tr', 'event', 'eventFilter',
  'objectName', 'setObjectName', 'isWidgetType', 'isWindowType',
  'isQuickItemType', 'isQmlExposed', 'signalsBlocked', 'blockSignals',
  'thread', 'moveToThread', 'startTimer', 'killTimer', 'children',
  'setParent', 'installEventFilter', 'removeEventFilter', 'connect',
  'disconnect', 'dumpObjectTree', 'dumpObjectInfo', 'setProperty',
  'property', 'dynamicPropertyNames', 'bindingStorage', 'destroyed',
  'objectNameChanged', 'parent', 'inherits', 'deleteLater', 'sender',
  'senderSignalIndex', 'receivers', 'isSignalConnected', 'timerEvent',
  'childEvent', 'customEvent', 'connectNotify', 'disconnectNotify',
  'bindableObjectName'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QObject::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QObject::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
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
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - What QML wrote into an object is on it: 'item.start()' calls a function
    written there, 'item.told.connect(f)' hears a signal, 'item.count' reads
    a property and 'item.count = 5' sets it; see '__getattr__' and
    '__setattr__', written by hand.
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
    Calls Qt's 'QString QObject::tr(const char *s, const char *c, int n)',
    which looks for the text in the context 'QObject'. A class of a program
    built on this one, or on another class of Qt, has a 'tr' of its own,
    which looks in the context of the class first; see 'ProgramTr'.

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
        CuteMixin._lentAddressOf(sender), CuteMixin._bytesOf(signal),
        CuteMixin._lentAddressOf(receiver), CuteMixin._bytesOf(member),
        type.value,
    )
    return QObject._noteLink(
        sender, QMetaObject.Connection._cuteOwning(address), signal,
        receiver, member)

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
        CuteMixin._lentAddressOf(sender), CuteMixin._valueOf(signal),
        CuteMixin._lentAddressOf(receiver), CuteMixin._valueOf(method),
        type.value,
    )
    return QObject._noteLink(
        sender, QMetaObject.Connection._cuteOwning(address), signal,
        receiver, method)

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
    address = self.uglySide.call(
        'ritual_ZNK7QObject7connectEPKS_PKcS3_N2Qt14ConnectionTypeE',
        self._lentAddressOf(sender), self._bytesOf(signal),
        self._bytesOf(member), type.value,
    )
    return QObject._noteLink(
        sender, QMetaObject.Connection._cuteOwning(address), signal, self,
        member)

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
    if sender is not None:
      ended = sender._endLinks(signal, receiver, member)
      if ended is not None:
        return ended
    #  bool QObject::disconnect(const QObject *sender, const char *signal,
    #      const QObject *receiver, const char *member)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QObject10disconnectEPKS_PKcS1_S3_',
        CuteMixin._lentAddressOf(sender), CuteMixin._bytesOf(signal),
        CuteMixin._lentAddressOf(receiver), CuteMixin._bytesOf(member),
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
    if sender is not None:
      ended = sender._endLinks(signal, receiver, member)
      if ended is not None:
        return ended
    #  bool QObject::disconnect(const QObject *sender, const QMetaMethod
    #      &signal, const QObject *receiver, const QMetaMethod &member)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QObject10disconnectEPKS_RK11QMetaMethodS1_S4_',
        CuteMixin._lentAddressOf(sender), CuteMixin._valueOf(signal),
        CuteMixin._lentAddressOf(receiver), CuteMixin._valueOf(member),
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

    Where the signal, the receiver or the member is not named, it ends every
    connection that fits and that the program made, as 'signal.disconnect()'
    does of one signal, and leaves those Qt made; see '_endLinks'. Written by
    hand on 2026-12-24 (the ledger's P273 and P298).
    """
    ended = self._endLinks(signal, receiver, member)
    if ended is not None:
      return ended
    #  bool QObject::disconnect(const char *signal, const QObject *receiver,
    #      const char *member) const
    return self.uglySide.call(
        'ritual_ZNK7QObject10disconnectEPKcPKS_S1_',
        self._bytesOf(signal), self._lentAddressOf(receiver),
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
    ended = self._endLinks(None, receiver, member)
    if ended is not None:
      return ended
    #  bool QObject::disconnect(const QObject *receiver, const char *member)
    #      const
    return self.uglySide.call(
        'ritual_ZNK7QObject10disconnectEPKS_PKc',
        self._lentAddressOf(receiver), self._bytesOf(member),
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
    address = self.uglySide.call('ritual_ZNK7QObject10metaObjectEv')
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
    return self.uglySide.call('ritual_ZNK7QObject10objectNameEv')

  def isWidgetType(self) -> bool:
    """
    Calls Qt's 'bool QObject::isWidgetType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#isWidgetType
    """
    #  bool QObject::isWidgetType() const
    return self.uglySide.call('ritual_ZNK7QObject12isWidgetTypeEv')

  def isWindowType(self) -> bool:
    """
    Calls Qt's 'bool QObject::isWindowType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#isWindowType
    """
    #  bool QObject::isWindowType() const
    return self.uglySide.call('ritual_ZNK7QObject12isWindowTypeEv')

  def isQuickItemType(self) -> bool:
    """
    Calls Qt's 'bool QObject::isQuickItemType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#isQuickItemType
    """
    #  bool QObject::isQuickItemType() const
    return self.uglySide.call('ritual_ZNK7QObject15isQuickItemTypeEv')

  def isQmlExposed(self) -> bool:
    """
    Calls Qt's 'bool QObject::isQmlExposed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#isQmlExposed
    """
    #  bool QObject::isQmlExposed() const
    return self.uglySide.call('ritual_ZNK7QObject12isQmlExposedEv')

  def signalsBlocked(self) -> bool:
    """
    Calls Qt's 'bool QObject::signalsBlocked() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#signalsBlocked
    """
    #  bool QObject::signalsBlocked() const
    return self.uglySide.call('ritual_ZNK7QObject14signalsBlockedEv')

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
    address = self.uglySide.call('ritual_ZNK7QObject6threadEv')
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
    address = self.uglySide.call('ritual_ZNK7QObject8childrenEv')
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
    given = CheckedProperties.readFrom(self, name)
    if given is not None:
      return given
    address = self.uglySide.call(
        'ritual_ZNK7QObject8propertyEPKc', self._bytesOf(name),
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
    address = self.uglySide.call(
        'ritual_ZNK7QObject20dynamicPropertyNamesEv',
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
    address = self.uglySide.call('ritual_ZNK7QObject6parentEv')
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
      Passed on as the bytes of the text. None is passed on as no text. The
      name of a class of the program is asked of Python, which made it.
    """
    for each in type(self).__mro__:
      if each.__name__ == classname and issubclass(each, QObject) and (
          '__qt_class__' not in vars(each)):
        return True
    #  bool QObject::inherits(const char *classname) const
    return self.uglySide.call(
        'ritual_ZNK7QObject8inheritsEPKc', self._bytesOf(classname),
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
    address = self.uglySide.call('ritual_ZNK7QObject6senderEv')
    return QObject._cuteAt(address)

  def senderSignalIndex(self) -> int:
    """
    Calls Qt's 'int QObject::senderSignalIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#senderSignalIndex
    """
    #  int QObject::senderSignalIndex() const
    return self.uglySide.call('ritual_ZNK7QObject17senderSignalIndexEv')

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
    return self.uglySide.call(
        'ritual_ZNK7QObject9receiversEPKc', self._bytesOf(signal),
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
    return self.uglySide.call(
        'ritual_ZNK7QObject17isSignalConnectedERK11QMetaMethod',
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
    self.uglySide.call(
        'ritual_ZN7QObject13setObjectNameE14QAnyStringView', name,
    )

  def _refuseCircle(self, parent: Optional[QObject]) -> None:
    """
    Looks whether an object may be the parent of this one: Qt goes around for
    ever where one is inside of the other, or is it. Written by hand on
    2026-12-23 (the ledger's P231). Where there are items of a scene, by
    their tree too: a QGraphicsObject is in both (2026-12-24, P289).

    Raises
    ------

    ValueError
      It may not.
    """
    if parent is None:
      return
    parts = [ref() for ref in self.__kept_parts__ or ()]
    for one in (self, *parts):
      if one is None or one.uglySide.isGone():
        continue
      own, other = one._addressAs('QObject'), parent._addressAs('QObject')
      if 'cutienator.QtWidgets' in sys.modules:
        isAbove = Rituals.callFrom(
            'QtWidgets', 'ritual_cute_object_is_above_all', own, other)
      else:
        isAbove = Rituals.callFrom(
            'QtCore', 'ritual_cute_object_is_above', own, other, False)
      if isAbove:
        break
    else:
      return
    infoSpec = """The %s cannot be the parent of this %s: it is this very
    one or is inside of it, and Qt would go around for ever."""
    info = infoSpec % (type(parent).__name__, type(self).__name__)
    raise ValueError(' '.join(info.split()))

  #  The connections 'connect' made of the names or the QMetaMethods of a
  #  signal and a slot, by the address of the sender: each with the signal,
  #  the address of the receiver and the slot; and how many were noted since
  #  those that have ended were last let go of.
  __named_links__ = dict()  # type: Dict[int, List[tuple]]
  __links_noted__ = 0  # type: int

  @staticmethod
  def _noteLink(
      sender: Optional[QObject],
      connection: Any,
      signal: Any,
      receiver: Optional[QObject],
      member: Any,
  ) -> Any:
    """
    Notes a connection made by 'connect', for '_endLinks', and gives it back.
    Written by hand on 2026-12-24 (the ledger's P273 and P298).
    """
    if sender is None or receiver is None:
      return connection
    links = QObject.__named_links__
    QObject.__links_noted__ += 1
    if QObject.__links_noted__ > 1000:
      QObject.__links_noted__ = 0
      for address, held in [*links.items()]:
        held[:] = [link for link in held if Rituals.callFrom(
            'QtCore', 'ritual_cute_connection_made',
            link[0].uglySide.getAddress())]
        if not held:
          links.pop(address, None)
    links.setdefault(sender._addressAs('QObject'), []).append(
        (connection, signal, receiver._addressAs('QObject'), member))
    return connection

  @staticmethod
  def _findNamed(one: QObject, named: Any) -> Optional[int]:
    """
    Finds the method index of a signal or a slot of an object. A form with
    arguments left out counts as the whole one, as it does for Qt where a
    connection ends. Written by hand on 2026-12-24 (the ledger's P298).

    Parameters
    ----------

    one : QObject
      The object that has it.

    named : Any
      Its name as 'SIGNAL' and 'SLOT' of C++ give it, its QMetaMethod or its
      method index; None, one that is not valid and one below 0 name nothing.

    Returns
    -------

    Optional[int]
      The index; None where nothing is named, and -1 where the object has no
      such method.
    """
    from . import QMetaMethod
    if named is None:
      return None
    meta = QObject.metaObject(one)
    if isinstance(named, str):
      text = bytes(QMetaObject.normalizedSignature(named[1:])).decode()
      index = meta.indexOfMethod(text)
    elif isinstance(named, QMetaMethod):
      if not named.isValid():
        return None
      index = named.methodIndex()
    elif named < 0:
      return None
    else:
      index = named
    if not 0 <= index < meta.methodCount():
      return -1
    if isinstance(named, QMetaMethod) and meta.method(index) != named:
      return -1
    cloned = QMetaMethod.Attributes.Cloned.value
    while index and meta.method(index).attributes() & cloned:
      index -= 1
    return index

  def _endLinks(
      self,
      signal: Any = None,
      receiver: Optional[QObject] = None,
      member: Any = None,
      **kwargs: Any,
  ) -> Optional[bool]:
    """
    Ends each connection of a signal of this object that the program made and
    that fits what is named. Qt ends its own too where one of the three is
    not named, and says that it does: a view was not told any more that its
    model went, and ended the program. 'disconnectNotify' is told of each
    connection that ends, with its signal. Written by hand on 2026-12-24 (the
    ledger's P273 and P298).

    Parameters
    ----------

    signal : Any
      The signal, as '_findNamed' takes it.

    receiver : Optional[QObject]
      The object that has the slot.

    member : Any
      The slot, as '_findNamed' takes it.

    kwargs : Any
      'isOne' ends the first that fits alone, for 'disconnectOne' of
      QMetaObject.

    Returns
    -------

    Optional[bool]
      Whether there was one; None where Qt has to answer: all three are
      named, or what is named is not there, of which Qt warns.
    """
    from . import QMetaMethod
    signalAt = self._findNamed(self, signal)
    if isinstance(signal, str) and signal[:1] != '2':
      return None
    if receiver is None:
      memberAt = None
      if member is not None and not (
          isinstance(member, QMetaMethod) and not member.isValid()):
        if not isinstance(member, int) or member >= 0:
          return None
    else:
      memberAt = self._findNamed(receiver, member)
    if signalAt == -1 or memberAt == -1:
      return None
    if signalAt is not None and memberAt is not None:
      return None
    address = self._addressAs('QObject')
    receiverAt = None if receiver is None else receiver._addressAs('QObject')

    def isMeant(index: Any, place: int) -> bool:
      """Whether a connection has the signal and the receiver."""
      if receiverAt is not None and place != receiverAt:
        return False
      if signalAt is None:
        return True
      return self._findNamed(self, index) == signalAt

    ended, isOne = False, kwargs.get('isOne', False)
    links = QObject.__named_links__.pop(address, [])
    left = []
    for link in links:
      connection, name, place, slot = link
      if (isOne and ended) or not isMeant(name, place) or (
          memberAt is not None
          and self._findNamed(receiver, slot) != memberAt):
        left.append(link)
      else:
        ended = QObject.disconnect(connection) or ended
    if left:
      QObject.__named_links__.setdefault(address, []).extend(left)
    if memberAt is None and not (isOne and ended):
      ended = Signal.endAll(address, isMeant) or ended
    return ended

  def _refuseMoving(self) -> None:
    """
    Refuses another parent for an object that goes with something else; see
    'setParent' and 'CuteMixin._neededBy'. Written by hand on 2026-12-24 (the
    ledger's P272).

    Raises
    ------

    RuntimeError
      It does.
    """
    owner = self._neededBy()
    if owner is not None and not self.__takes_other_parent__:
      infoSpec = """Qt goes on using the C++ %s and removes it itself,
      together with %s: a program gives it no other parent."""
      info = infoSpec % (type(self).__name__, owner)
      raise RuntimeError(' '.join(info.split()))

  def _refuseLeaving(self, parent: Optional[QObject]) -> None:
    """
    Refuses another parent for an object its parent goes on reading: it would
    go together with the new one, and the old one read freed memory. See
    '__stays_in__' of 'CuteMixin'. Written by hand on 2026-12-24 (the
    ledger's P280).

    Parameters
    ----------

    parent : Optional[QObject]
      The parent it is to have.

    Raises
    ------

    RuntimeError
      It has another one, which reads it.
    """
    if not self.__stays_in__:
      return
    holder = QObject.parent(self)
    if holder is None or holder is parent:
      return
    for name, back in self.__stays_in__.items():
      #  The class may be one of Qt's own, which no program has a name for.
      if not QObject.inherits(holder, name):
        continue
      infoSpec = """This %s is in a %s, which goes on reading it and removes
      it itself: it takes no other parent there.%s"""
      owner = type(holder).__name__
      if owner == 'QObject' or name == 'QQuickGraphsItem':
        owner = 'graph'
      info = infoSpec % (type(self).__name__, owner, back)
      raise RuntimeError(' '.join(info.split()))

  @overload(THIS)
  @overload(NoneType)
  def setParent(self, parent: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QObject::setParent(QObject *parent)'.

    Written by hand on 2026-12-12: with a parent that is not None, Qt holds
    the object, so its cute side is kept alive until Qt removes the object
    ('Ugly.keepCuteSide'), as for an object made with a parent: Qt then
    calls what a class of the program wrote anew on the cute object the
    program made, and 'Ugly.at' finds it, after the program let go of it.
    'setParent(None)' does not undo that: Ugly has no call that lets go of
    a cute side kept, so it lives on until Qt removes the object, and the
    program then removes it by 'deleteLater'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#setParent

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    RuntimeError
      Qt goes on using the object and removes it itself, as the
      QPlatformVideoSink of a QVideoSink: with another parent it would go
      together with that, and the next use of it by Qt would end the
      program. See 'CuteMixin._neededBy', and
      '__takes_other_parent__' for the few that may have another. Written by
      hand on 2026-12-16. Or its parent goes on reading it, as a series its
      slices; see '_refuseLeaving'.
    """
    self._refuseMoving()
    self._refuseLeaving(parent)
    self._refuseCircle(parent)
    #  void QObject::setParent(QObject *parent)
    self.uglySide.call(
        'ritual_ZN7QObject9setParentEPS_', self._addressOf(parent),
    )
    if parent is not None:
      self.uglySide.keepCuteSide()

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
    written = CheckedProperties.writeTo(self, name, value)
    if written is not None:
      return written
    return self.uglySide.call(
        'ritual_ZN7QObject11setPropertyEPKcRK8QVariant',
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
      return QObject.objectName(child) == name
    return name.match(QObject.objectName(child)).hasMatch()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Whether QML made the object, of a class of a program that is a type of
  #  QML: it may have written properties into it. See '__setattr__'.
  __made_by_qml__ = False

  def __getattr__(self, name: str) -> Any:
    """
    Gives what the C++ object has under a name beyond its cute class: what
    QML wrote into it, above all, and what a class of C++ has that
    cutienator has no cute class of, as the Button of Qt Quick Controls.

      item.start()                         item.add(3, 4)
      item.told.connect(self.onTold)       item.told.emit(5)
      item.count                           button.clicked.connect(item.start)

    Python asks here only where nothing else has the name: what the cute
    class has, and an attribute of the program, are found before it.
    Written by hand on 2026-12-17 (the ledger's P167, his word "just design
    and build").

    What comes back
    ---------------

    - A signal, as one written in QML, 'signal told(int x)', or that of a
      property written there, 'countChanged': a Signal as any other. The
      function connected is handed each argument as Python has it.
    - A public function: a method that calls it at once, in this thread,
      and gives what it gives, as Python has it. Each argument is made what
      the function asks for, as 'QMetaObject.invokeMethod' says, which
      calls it later, or in the thread of the object. JavaScript sees None
      as 'undefined', so an argument with a default in QML takes that. What
      JavaScript throws Qt writes as a warning, and None comes back.
    - The value of a property, as Python has it: a list or an object of
      JavaScript is a copy, a list or a dict. 'item.count = 5' sets one; see
      '__setattr__'.

    Parameters
    ----------

    name : str
      The name.

    Raises
    ------

    AttributeError
      The C++ object has nothing of that name either.

    TypeError
      Python cannot take a value of the type of the property yet.
    """
    if not name.startswith('_'):
      for found in NamedCall.findOn(self, name):
        return found
    #  Python's own way to say it, and what a property of the class itself
    #  raised, where that brought Python here.
    return object.__getattribute__(self, name)

  def __setattr__(self, name: str, value: Any) -> None:
    """
    Sets a property the C++ object has beyond its cute class, as one
    written in QML, 'item.count = 5', the value made the type of the
    property, as an argument of a function is. As in C++, a binding QML has
    on it ends then. Any other name is set on this object, as Python sets
    it: a class of a program has its attributes to itself, and QML is asked
    of its objects only where QML made them. Written by hand on 2026-12-17
    (the ledger's P167).

    A function set at a name of Qt is put on this one object, and Qt calls
    it where it calls that name itself, as in 'label.mousePressEvent = f';
    see 'CuteMixin.__setattr__' (the ledger's P232, 2026-12-23).

    Parameters
    ----------

    name : str
      The name.

    value : Any
      The value.

    Raises
    ------

    AttributeError
      QML declares the property 'readonly'.

    TypeError
      The property takes no such value.
    """
    #  Quick where neither QML nor Qt has the name; see '__free_names__'.
    if (name not in self.__free_names__ or self.__made_by_qml__) and (
        not name.startswith('_') and NamedCall.setOn(self, name, value)):
      return
    super().__setattr__(name, value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(THIS)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QObject::QObject(QObject *parent)' at once: Qt watches the
    object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#QObject

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QObject::QObject(QObject *parent)
    self._noteCreation(QObject, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QObjectC1EPS_', self._addressOf(parent),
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

  @overload(QEvent)
  def event(self, event: QEvent) -> bool:
    """
    Calls Qt's 'bool QObject::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#event

    Parameters
    ----------

    event : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool QObject::event(QEvent *event)
    ritual = 'ritual_ZN7QObject5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QObject5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(THIS, QEvent)
  def eventFilter(
      self,
      watched: QObject,
      event: QEvent,
  ) -> bool:
    """
    Calls Qt's 'bool QObject::eventFilter(QObject *watched, QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#eventFilter

    Parameters
    ----------

    watched : QObject
      Passed on as the address of its C++ object.

    event : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool QObject::eventFilter(QObject *watched, QEvent *event)
    ritual = 'ritual_ZN7QObject11eventFilterEPS_P6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QObject11eventFilterEPS_P6QEvent'
    return self.uglySide.call(
        ritual, self._addressOf(watched), self._addressOf(event),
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
    return self.uglySide.call('ritual_ZN7QObject12blockSignalsEb', b)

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
    return self.uglySide.call(
        'ritual_ZN7QObject10startTimerEiN2Qt9TimerTypeE',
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
    self.uglySide.call('ritual_ZN7QObject9killTimerEi', id)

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
    self.uglySide.call('ritual_ZN7QObject9killTimerEN2Qt7TimerIdE', id.value)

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
    self.uglySide.call(
        'ritual_ZN7QObject18installEventFilterEPS_',
        self._addressOf(filterObj),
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
    self.uglySide.call(
        'ritual_ZN7QObject17removeEventFilterEPS_', self._addressOf(obj),
    )

  def dumpObjectTree(self) -> None:
    """
    Calls Qt's 'void QObject::dumpObjectTree() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#dumpObjectTree
    """
    #  void QObject::dumpObjectTree() const
    self.uglySide.call('ritual_ZNK7QObject14dumpObjectTreeEv')

  def dumpObjectInfo(self) -> None:
    """
    Calls Qt's 'void QObject::dumpObjectInfo() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#dumpObjectInfo
    """
    #  void QObject::dumpObjectInfo() const
    self.uglySide.call('ritual_ZNK7QObject14dumpObjectInfoEv')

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
    address = self.uglySide.call('ritual_ZN7QObject14bindingStorageEv')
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
    self.uglySide.call(
        'ritual_ZN7QObject9destroyedEPS_', self._addressOf(a0),
    )

  @overload(str)
  def objectNameChanged(self, objectName: str) -> None:
    """
    Qt's 'void QObject::objectNameChanged(const QString &objectName,
    QPrivateSignal a1)': an eldritch signal. C++ lets the class alone emit
    it, so no ritual does; emitting it from Python goes through Qt's
    meta-object, see 'Signal.emitThroughMeta'. A program connects to it as to
    any signal.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#objectNameChanged
    """
    Signal.emitThroughMeta(self, 'objectNameChanged', objectName)

  def deleteLater(self) -> None:
    """
    Calls Qt's 'void QObject::deleteLater()'.

    Written by hand on 2026-12-12: the removal asked for is counted
    ('CuteMixin._notePostedRemoval'), so that as Python ends
    'CuteMixin._finishDeletes' runs one more round of Qt's removals for
    one asked for during a round, as by a function connected to
    'destroyed', which Qt runs in no round that began before it.

    Qt's own words: https://doc.qt.io/qt-6/qobject.html#deleteLater

    Raises
    ------

    RuntimeError
      Qt goes on using the object and removes it itself, as the
      QPlatformVideoSink of a QVideoSink: the next use of it by Qt would
      end the program. See 'CuteMixin._neededBy'.
    """
    owner = self._neededBy()
    if owner is not None:
      infoSpec = """Qt goes on using the C++ %s and removes it itself,
      together with %s: a program never does."""
      info = infoSpec % (type(self).__name__, owner)
      raise RuntimeError(' '.join(info.split()))
    #  void QObject::deleteLater()
    if self.uglySide.isCutOff() and not self.uglySide.isGone():
      #  Of no other use, and removed all the same; see 'Ugly.readDevices'.
      Rituals.callFrom('QtCore', 'ritual_ZN7QObject11deleteLaterEv',
                       self.uglySide.__cpp_address__)
    else:
      self.uglySide.call('ritual_ZN7QObject11deleteLaterEv')
    CuteMixin._notePostedRemoval()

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
    self.uglySide.call(ritual, self._addressOf(event))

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
    self.uglySide.call(ritual, self._addressOf(event))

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
    self.uglySide.call(ritual, self._addressOf(event))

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
    self.uglySide.call(ritual, self._valueOf(signal))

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
    self.uglySide.call(ritual, self._valueOf(signal))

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
    children = list(QObject.children(self))
    for child in children:
      if QObject._matchesChild(child, kind, name):
        return child
    if deep:
      for child in children:
        found = QObject.findChild(child, kind, name, options)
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
    for child in QObject.children(self):
      if QObject._matchesChild(child, kind, name):
        found.append(child)
      if deep:
        found.extend(QObject.findChildren(child, kind, name, options))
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
