"""
QQmlNotifierEndpoint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlnotifierendpoint_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlNotifierEndpoint to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QQmlNotifier
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlNotifier = WAIT['QQmlNotifier']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlNotifierEndpoint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlNotifierEndpoint: a plain Python object standing
  in front of one C++ QQmlNotifierEndpoint.

  C++ hands a QQmlNotifierEndpoint around as a copy, so every C++
  QQmlNotifierEndpoint behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlNotifierEndpoint that has a ritual and that
  Python can call so far, 13 names in all: 'isConnected', 'disconnect',
  'isNotifying', 'startNotifying', 'stopNotifying', 'cancelNotify',
  'signalIndex', 'callbackType', 'nextEndpoint', 'sender', 'setSender',
  'senderAsObject', 'senderAsNotifier'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQmlNotifierEndpoint that
  Python can read are attributes, 6 in all: 'next', 'prev', 'senderPtr',
  'callback', 'needsConnectNotify', 'sourceSignal'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlNotifierEndpoint::~QQmlNotifierEndpoint()': the destructor:
    Python removes its C++ QQmlNotifierEndpoint by it, and has no other use
    for it.
  - Qt's 'writes the data member QQmlNotifierEndpoint **
    QQmlNotifierEndpoint::prev': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QQmlNotifierEndpoint is created at the first use, not by
    'QQmlNotifierEndpoint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlNotifierEndpoint back gives a copy the ritual
    made for Python, in a new cute QQmlNotifierEndpoint.
  """

  #  The enums Qt writes inside QQmlNotifierEndpoint, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Callback(CuteNum):
    """
    The enum 'QQmlNotifierEndpoint::Callback' of Qt, with the 7 names Qt
    gives in it.
    """

    NULL = Kee[int](0)
    QQmlBoundSignal = Kee[int](1)
    QQmlJavaScriptExpressionGuard = Kee[int](2)
    QQmlVMEMetaObjectEndpoint = Kee[int](3)
    QQmlUnbindableToUnbindableGuard = Kee[int](4)
    QQmlUnbindableToBindableGuard = Kee[int](5)
    QQmlDirtyReferenceObject = Kee[int](6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlNotifierEndpoint'

  #  What C++ makes a QQmlNotifierEndpoint of, unasked, where a
  #  QQmlNotifierEndpoint is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQmlNotifierEndpoint is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlNotifierEndpoint.Callback',)

  #  Qt's '~QQmlNotifierEndpoint()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlNotifierEndpoint behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQmlNotifierEndpointD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlNotifierEndpoint, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  next = Field()
  prev = Field()
  senderPtr = Field()
  callback = Field()
  needsConnectNotify = Field()
  sourceSignal = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.GET
  def _getNext(self) -> Optional[QQmlNotifierEndpoint]:
    """
    Reads Qt's data member 'QQmlNotifierEndpoint *
    QQmlNotifierEndpoint::next'.
    """
    #  reads the data member QQmlNotifierEndpoint *
    #      QQmlNotifierEndpoint::next
    address = self._callAs(
        'QQmlNotifierEndpoint', 'ritual_get_20QQmlNotifierEndpoint4next',
    )
    return QQmlNotifierEndpoint._cuteAt(address)

  @prev.GET
  def _getPrev(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlNotifierEndpoint **
    QQmlNotifierEndpoint::prev'.
    """
    #  reads the data member QQmlNotifierEndpoint **
    #      QQmlNotifierEndpoint::prev
    return self._callAs(
        'QQmlNotifierEndpoint', 'ritual_get_20QQmlNotifierEndpoint4prev',
    )

  @senderPtr.GET
  def _getSenderPtr(self) -> int:
    """
    Reads Qt's data member 'qintptr QQmlNotifierEndpoint::senderPtr'.
    """
    #  reads the data member qintptr QQmlNotifierEndpoint::senderPtr
    return self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_get_20QQmlNotifierEndpoint9senderPtr',
    )

  @callback.GET
  def _getCallback(self) -> Callback:
    """
    Reads Qt's data member 'QQmlNotifierEndpoint::Callback
    QQmlNotifierEndpoint::callback'.
    """
    #  reads the data member Callback QQmlNotifierEndpoint::callback
    return QQmlNotifierEndpoint.Callback(self._callAs(
        'QQmlNotifierEndpoint', 'ritual_get_20QQmlNotifierEndpoint8callback',
    ))

  @needsConnectNotify.GET
  def _getNeedsConnectNotify(self) -> int:
    """
    Reads Qt's data member 'int QQmlNotifierEndpoint::needsConnectNotify'.
    """
    #  reads the data member int QQmlNotifierEndpoint::needsConnectNotify
    return self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_get_20QQmlNotifierEndpoint18needsConnectNotify',
    )

  @sourceSignal.GET
  def _getSourceSignal(self) -> int:
    """
    Reads Qt's data member 'int QQmlNotifierEndpoint::sourceSignal'.
    """
    #  reads the data member int QQmlNotifierEndpoint::sourceSignal
    return self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_get_20QQmlNotifierEndpoint12sourceSignal',
    )

  @overload()
  def isConnected(self) -> bool:
    """
    Calls Qt's 'bool QQmlNotifierEndpoint::isConnected() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#isConnected
    """
    #  bool QQmlNotifierEndpoint::isConnected() const
    return self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZNK20QQmlNotifierEndpoint11isConnectedEv',
    )

  @overload(QObject, int)
  @overload(NoneType, int)
  def isConnected(
      self,
      source: Optional[QObject],
      sourceSignal: int,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlNotifierEndpoint::isConnected(QObject *source, int
    sourceSignal) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#isConnected

    Parameters
    ----------

    source : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sourceSignal : int
      Passed on as it is.
    """
    #  bool QQmlNotifierEndpoint::isConnected(QObject *source, int
    #      sourceSignal) const
    return self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZNK20QQmlNotifierEndpoint11isConnectedEP7QObjecti',
        self._addressOf(source, 'QObject'), sourceSignal,
    )

  @overload(QQmlNotifier)
  @overload(NoneType)
  def isConnected(self, a0: Optional[QQmlNotifier]) -> bool:
    """
    Calls Qt's 'bool QQmlNotifierEndpoint::isConnected(QQmlNotifier *a0)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#isConnected

    Parameters
    ----------

    a0 : Optional[QQmlNotifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlNotifierEndpoint::isConnected(QQmlNotifier *a0) const
    return self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZNK20QQmlNotifierEndpoint11isConnectedEP12QQmlNotifier',
        self._addressOf(a0),
    )

  def isNotifying(self) -> bool:
    """
    Calls Qt's 'bool QQmlNotifierEndpoint::isNotifying() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#isNotifying
    """
    #  bool QQmlNotifierEndpoint::isNotifying() const
    return self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZNK20QQmlNotifierEndpoint11isNotifyingEv',
    )

  def signalIndex(self) -> int:
    """
    Calls Qt's 'int QQmlNotifierEndpoint::signalIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#signalIndex
    """
    #  int QQmlNotifierEndpoint::signalIndex() const
    return self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZNK20QQmlNotifierEndpoint11signalIndexEv',
    )

  def callbackType(self) -> Callback:
    """
    Calls Qt's 'Callback QQmlNotifierEndpoint::callbackType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#callbackType

    Returns
    -------

    Callback
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Callback(number)' gives.
    """
    #  Callback QQmlNotifierEndpoint::callbackType() const
    return QQmlNotifierEndpoint.Callback(self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZNK20QQmlNotifierEndpoint12callbackTypeEv',
    ))

  def nextEndpoint(self) -> Optional[QQmlNotifierEndpoint]:
    """
    Calls Qt's 'QQmlNotifierEndpoint *QQmlNotifierEndpoint::nextEndpoint()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#nextEndpoint

    Returns
    -------

    Optional[QQmlNotifierEndpoint]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlNotifierEndpoint *QQmlNotifierEndpoint::nextEndpoint() const
    address = self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZNK20QQmlNotifierEndpoint12nextEndpointEv',
    )
    return QQmlNotifierEndpoint._cuteAt(address)

  def sender(self) -> int:
    """
    Calls Qt's 'qintptr QQmlNotifierEndpoint::sender() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#sender
    """
    #  qintptr QQmlNotifierEndpoint::sender() const
    return self._callAs(
        'QQmlNotifierEndpoint', 'ritual_ZNK20QQmlNotifierEndpoint6senderEv',
    )

  def senderAsObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlNotifierEndpoint::senderAsObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#senderAsObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlNotifierEndpoint::senderAsObject() const
    address = self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZNK20QQmlNotifierEndpoint14senderAsObjectEv',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def senderAsNotifier(self) -> Optional[QQmlNotifier]:
    """
    Calls Qt's 'QQmlNotifier *QQmlNotifierEndpoint::senderAsNotifier()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#senderAsNotifier

    Returns
    -------

    Optional[QQmlNotifier]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlNotifier *QQmlNotifierEndpoint::senderAsNotifier() const
    address = self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZNK20QQmlNotifierEndpoint16senderAsNotifierEv',
    )
    from . import QQmlNotifier
    return QQmlNotifier._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.SET
  def _setNext(self, value: QQmlNotifierEndpoint) -> None:
    """
    Writes Qt's data member 'QQmlNotifierEndpoint *
    QQmlNotifierEndpoint::next'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlNotifierEndpoint, NoneType)):
      raise TypeException('next', value, QQmlNotifierEndpoint, NoneType)
    #  writes the data member QQmlNotifierEndpoint *
    #      QQmlNotifierEndpoint::next
    self._callAs(
        'QQmlNotifierEndpoint', 'ritual_set_20QQmlNotifierEndpoint4next',
        self._addressOf(value, 'QQmlNotifierEndpoint'),
    )

  @senderPtr.SET
  def _setSenderPtr(self, value: int) -> None:
    """
    Writes Qt's data member 'qintptr QQmlNotifierEndpoint::senderPtr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('senderPtr', value, int)
    #  writes the data member qintptr QQmlNotifierEndpoint::senderPtr
    self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_set_20QQmlNotifierEndpoint9senderPtr',
        value,
    )

  @callback.SET
  def _setCallback(self, value: Callback) -> None:
    """
    Writes Qt's data member 'QQmlNotifierEndpoint::Callback
    QQmlNotifierEndpoint::callback'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlNotifierEndpoint.Callback):
      raise TypeException('callback', value, QQmlNotifierEndpoint.Callback)
    #  writes the data member Callback QQmlNotifierEndpoint::callback
    self._callAs(
        'QQmlNotifierEndpoint', 'ritual_set_20QQmlNotifierEndpoint8callback',
        value.value,
    )

  @needsConnectNotify.SET
  def _setNeedsConnectNotify(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlNotifierEndpoint::needsConnectNotify'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('needsConnectNotify', value, int)
    #  writes the data member int QQmlNotifierEndpoint::needsConnectNotify
    self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_set_20QQmlNotifierEndpoint18needsConnectNotify',
        value,
    )

  @sourceSignal.SET
  def _setSourceSignal(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlNotifierEndpoint::sourceSignal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sourceSignal', value, int)
    #  writes the data member int QQmlNotifierEndpoint::sourceSignal
    self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_set_20QQmlNotifierEndpoint12sourceSignal',
        value,
    )

  @overload(int)
  def setSender(self, sender: int) -> None:
    """
    Calls Qt's 'void QQmlNotifierEndpoint::setSender(qintptr sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#setSender

    Parameters
    ----------

    sender : int
      Passed on as it is.
    """
    #  void QQmlNotifierEndpoint::setSender(qintptr sender)
    self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZN20QQmlNotifierEndpoint9setSenderEx',
        sender,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlNotifierEndpoint:
    """
    Gives a new QQmlNotifierEndpoint made by Qt's copy constructor: a C++
    QQmlNotifierEndpoint of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlNotifierEndpoint(self)

  def __deepcopy__(self, memo: dict) -> QQmlNotifierEndpoint:
    """As '__copy__': C++ copies a QQmlNotifierEndpoint whole."""
    return QQmlNotifierEndpoint(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Callback)
  def __init__(self, callback: Callback) -> None:
    """
    Notes what was given, for Qt's
    'QQmlNotifierEndpoint::QQmlNotifierEndpoint(Callback callback)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#QQmlNotifierEndpoint

    Parameters
    ----------

    callback : Callback
      Passed on as its number.
    """
    #  QQmlNotifierEndpoint::QQmlNotifierEndpoint(Callback callback)
    self._noteCreation(QQmlNotifierEndpoint, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlNotifierEndpointC1ENS_8CallbackE',
        callback.value,
    ))

  @overload(THIS)
  def __init__(self, other: QQmlNotifierEndpoint) -> None:
    """
    Notes what was given, for Qt's
    'QQmlNotifierEndpoint::QQmlNotifierEndpoint(const QQmlNotifierEndpoint
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#QQmlNotifierEndpoint

    Parameters
    ----------

    other : QQmlNotifierEndpoint
      Passed on as a value: Qt reads the C++ QQmlNotifierEndpoint, which
      stays Python's own.
    """
    #  QQmlNotifierEndpoint::QQmlNotifierEndpoint(const QQmlNotifierEndpoint
    #      &other)
    self._noteCreation(QQmlNotifierEndpoint, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlNotifierEndpointC1ERKS_',
        self._valueOf(other, 'QQmlNotifierEndpoint'),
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

  def disconnect(self) -> None:
    """
    Calls Qt's 'void QQmlNotifierEndpoint::disconnect()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#disconnect
    """
    #  void QQmlNotifierEndpoint::disconnect()
    self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZN20QQmlNotifierEndpoint10disconnectEv',
    )

  def startNotifying(self) -> int:
    """
    Calls Qt's 'void QQmlNotifierEndpoint::startNotifying(qintptr
    *originalSenderPtr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#startNotifying

    Returns
    -------

    int
      What Qt left in 'originalSenderPtr', in that order.
    """
    #  void QQmlNotifierEndpoint::startNotifying(qintptr *originalSenderPtr)
    originalSenderPtr = ctypes.c_longlong()
    self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZN20QQmlNotifierEndpoint14startNotifyingEPx',
        ctypes.addressof(originalSenderPtr),
    )
    return originalSenderPtr.value

  def stopNotifying(self) -> int:
    """
    Calls Qt's 'void QQmlNotifierEndpoint::stopNotifying(qintptr
    *originalSenderPtr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#stopNotifying

    Returns
    -------

    int
      What Qt left in 'originalSenderPtr', in that order.
    """
    #  void QQmlNotifierEndpoint::stopNotifying(qintptr *originalSenderPtr)
    originalSenderPtr = ctypes.c_longlong()
    self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZN20QQmlNotifierEndpoint13stopNotifyingEPx',
        ctypes.addressof(originalSenderPtr),
    )
    return originalSenderPtr.value

  def cancelNotify(self) -> None:
    """
    Calls Qt's 'void QQmlNotifierEndpoint::cancelNotify()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlnotifierendpoint.html#cancelNotify
    """
    #  void QQmlNotifierEndpoint::cancelNotify()
    self._callAs(
        'QQmlNotifierEndpoint',
        'ritual_ZN20QQmlNotifierEndpoint12cancelNotifyEv',
    )
