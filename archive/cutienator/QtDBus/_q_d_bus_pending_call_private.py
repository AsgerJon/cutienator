"""
QDBusPendingCallPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbuspendingcall_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusPendingCallPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaType, QObject
  from . import QDBusConnectionPrivate, QDBusMessage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusConnectionPrivate = WAIT['QDBusConnectionPrivate']
  QDBusMessage = WAIT['QDBusMessage']
  QMetaType = WAIT['QMetaType']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusPendingCallPrivate(QSharedData):
  """
  The cute side of Qt's QDBusPendingCallPrivate: a plain Python object
  standing in front of one C++ QDBusPendingCallPrivate.

  It is built on the cute 'QSharedData', as Qt's QDBusPendingCallPrivate is
  built on Qt's QSharedData, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDBusPendingCallPrivate that has a ritual and that
  Python can call so far, 4 names in all: 'setReplyCallback',
  'waitForFinished', 'setMetaTypes', 'checkReceivedSignature'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QDBusPendingCallPrivate that Python can read are attributes, 9 in all:
  'sentMessage', 'connection', 'receiver', 'metaTypes', 'methodIdx',
  'watcherHelper', 'replyMessage', 'pending', 'expectedReplySignature'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QPointer<QObject>
    QDBusPendingCallPrivate::receiver': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member DBusPendingCall *
    QDBusPendingCallPrivate::pending': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 1 leans on
  'QDBusPendingCallWatcherHelper; 1 leans on 'qdbus_resolve_me(char const*)',
  which Qt's source does not mark for use from outside Qt and has no code for
  that could be taken.

  What to expect
  --------------

  - The C++ QDBusPendingCallPrivate is created at the first use, not by
    'QDBusPendingCallPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDBusPendingCallPrivate.
  - Each name of Qt's QDBusPendingCallPrivate that has no cute function yet,
    'waitForFinishedWithGui', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusPendingCallPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusPendingCallPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sentMessage = Field()
  connection = Field()
  receiver = Field()
  metaTypes = Field()
  methodIdx = Field()
  watcherHelper = Field()
  replyMessage = Field()
  pending = Field()
  expectedReplySignature = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sentMessage.GET
  def _getSentMessage(self) -> QDBusMessage:
    """
    Reads Qt's data member 'QDBusMessage
    QDBusPendingCallPrivate::sentMessage'.
    """
    #  reads the data member const QDBusMessage
    #      QDBusPendingCallPrivate::sentMessage
    address = self.uglySide.call(
        'ritual_get_23QDBusPendingCallPrivate11sentMessage',
    )
    from . import QDBusMessage
    return QDBusMessage._cuteOwning(address)

  @connection.GET
  def _getConnection(self) -> Optional[QDBusConnectionPrivate]:
    """
    Reads Qt's data member 'QDBusConnectionPrivate *
    QDBusPendingCallPrivate::connection'.
    """
    #  reads the data member QDBusConnectionPrivate *const
    #      QDBusPendingCallPrivate::connection
    address = self.uglySide.call(
        'ritual_get_23QDBusPendingCallPrivate10connection',
    )
    from . import QDBusConnectionPrivate
    return QDBusConnectionPrivate._cuteAt(address)

  @receiver.GET
  def _getReceiver(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QDBusPendingCallPrivate::receiver'.
    """
    #  reads the data member QPointer<QObject>
    #      QDBusPendingCallPrivate::receiver
    address = self.uglySide.call(
        'ritual_get_23QDBusPendingCallPrivate8receiver',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @metaTypes.GET
  def _getMetaTypes(self) -> QList[QMetaType]:
    """
    Reads Qt's data member 'QList<QMetaType>
    QDBusPendingCallPrivate::metaTypes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QDBusPendingCallPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QMetaType>
    #      QDBusPendingCallPrivate::metaTypes
    address = self.uglySide.call(
        'ritual_get_23QDBusPendingCallPrivate9metaTypes',
    )
    from ..QtCore import QMetaType
    return QList[QMetaType]._cuteInside(address, self)

  @methodIdx.GET
  def _getMethodIdx(self) -> int:
    """
    Reads Qt's data member 'int QDBusPendingCallPrivate::methodIdx'.
    """
    #  reads the data member int QDBusPendingCallPrivate::methodIdx
    return self.uglySide.call(
        'ritual_get_23QDBusPendingCallPrivate9methodIdx',
    )

  @watcherHelper.GET
  def _getWatcherHelper(self) -> Optional[QDBusPendingCallWatcherHelper]:
    """
    Reads Qt's data member 'QDBusPendingCallWatcherHelper *
    QDBusPendingCallPrivate::watcherHelper'.
    """
    #  reads the data member QDBusPendingCallWatcherHelper *
    #      QDBusPendingCallPrivate::watcherHelper
    address = self.uglySide.call(
        'ritual_get_23QDBusPendingCallPrivate13watcherHelper',
    )
    from . import QDBusPendingCallWatcherHelper
    return QDBusPendingCallWatcherHelper._cuteAt(address)

  @replyMessage.GET
  def _getReplyMessage(self) -> QDBusMessage:
    """
    Reads Qt's data member 'QDBusMessage
    QDBusPendingCallPrivate::replyMessage' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QDBusPendingCallPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QDBusMessage
    #      QDBusPendingCallPrivate::replyMessage
    address = self.uglySide.call(
        'ritual_get_23QDBusPendingCallPrivate12replyMessage',
    )
    from . import QDBusMessage
    return QDBusMessage._cuteInside(address, self)

  @pending.GET
  def _getPending(self) -> Optional[int]:
    """
    Reads Qt's data member 'DBusPendingCall *
    QDBusPendingCallPrivate::pending'.
    """
    #  reads the data member DBusPendingCall *
    #      QDBusPendingCallPrivate::pending
    return self.uglySide.call('ritual_get_23QDBusPendingCallPrivate7pending')

  @expectedReplySignature.GET
  def _getExpectedReplySignature(self) -> str:
    """
    Reads Qt's data member 'QString
    QDBusPendingCallPrivate::expectedReplySignature'.
    """
    #  reads the data member QString
    #      QDBusPendingCallPrivate::expectedReplySignature
    return self.uglySide.call(
        'ritual_get_23QDBusPendingCallPrivate22expectedReplySignature',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaTypes.SET
  def _setMetaTypes(self, value: QList[QMetaType]) -> None:
    """
    Writes Qt's data member 'QList<QMetaType>
    QDBusPendingCallPrivate::metaTypes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if isinstance(value, (list, tuple)):
      value = QList[QMetaType](value)
    if not isinstance(value, QList[QMetaType]):
      raise TypeException('metaTypes', value, QList[QMetaType])
    #  writes the data member QList<QMetaType>
    #      QDBusPendingCallPrivate::metaTypes
    self.uglySide.call(
        'ritual_set_23QDBusPendingCallPrivate9metaTypes',
        self._valueOf(value),
    )

  @methodIdx.SET
  def _setMethodIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDBusPendingCallPrivate::methodIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('methodIdx', value, int)
    #  writes the data member int QDBusPendingCallPrivate::methodIdx
    self.uglySide.call(
        'ritual_set_23QDBusPendingCallPrivate9methodIdx', value,
    )

  @watcherHelper.SET
  def _setWatcherHelper(self, value: QDBusPendingCallWatcherHelper) -> None:
    """
    Writes Qt's data member 'QDBusPendingCallWatcherHelper *
    QDBusPendingCallPrivate::watcherHelper'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QDBusPendingCallWatcherHelper
    if not isinstance(value, (QDBusPendingCallWatcherHelper, NoneType)):
      raise TypeException(
          'watcherHelper', value, QDBusPendingCallWatcherHelper, NoneType)
    #  writes the data member QDBusPendingCallWatcherHelper *
    #      QDBusPendingCallPrivate::watcherHelper
    self.uglySide.call(
        'ritual_set_23QDBusPendingCallPrivate13watcherHelper',
        self._addressOf(value),
    )

  @replyMessage.SET
  def _setReplyMessage(self, value: QDBusMessage) -> None:
    """
    Writes Qt's data member 'QDBusMessage
    QDBusPendingCallPrivate::replyMessage'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QDBusMessage
    if not isinstance(value, QDBusMessage):
      raise TypeException('replyMessage', value, QDBusMessage)
    #  writes the data member QDBusMessage
    #      QDBusPendingCallPrivate::replyMessage
    self.uglySide.call(
        'ritual_set_23QDBusPendingCallPrivate12replyMessage',
        self._valueOf(value),
    )

  @expectedReplySignature.SET
  def _setExpectedReplySignature(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QDBusPendingCallPrivate::expectedReplySignature'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('expectedReplySignature', value, str)
    #  writes the data member QString
    #      QDBusPendingCallPrivate::expectedReplySignature
    self.uglySide.call(
        'ritual_set_23QDBusPendingCallPrivate22expectedReplySignature',
        value,
    )

  @overload(QObject, str)
  @overload(QObject, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def setReplyCallback(
      self,
      target: Optional[QObject],
      member: Optional[str],
  ) -> bool:
    """
    Calls Qt's 'bool QDBusPendingCallPrivate::setReplyCallback(QObject
    *target, const char *member)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingcallprivate.html#setReplyCallback

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  bool QDBusPendingCallPrivate::setReplyCallback(QObject *target, const
    #      char *member)
    return self.uglySide.call(
        'ritual_ZN23QDBusPendingCallPrivate16setReplyCallbackEP7QObjectPKc',
        self._addressOf(target, 'QObject'), self._bytesOf(member),
    )

  @overload(int, QMetaType)
  @overload(int, NoneType)
  def setMetaTypes(self, count: int, types: Optional[QMetaType]) -> None:
    """
    Calls Qt's 'void QDBusPendingCallPrivate::setMetaTypes(int count, const
    QMetaType *types)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingcallprivate.html#setMetaTypes

    Parameters
    ----------

    count : int
      Passed on as it is.

    types : Optional[QMetaType]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDBusPendingCallPrivate::setMetaTypes(int count, const QMetaType
    #      *types)
    self.uglySide.call(
        'ritual_ZN23QDBusPendingCallPrivate12setMetaTypesEiPK9QMetaType',
        count, self._addressOf(types),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDBusMessage, QDBusConnectionPrivate)
  @overload(QDBusMessage, NoneType)
  def __init__(
      self,
      sent: QDBusMessage,
      connection: Optional[QDBusConnectionPrivate],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDBusPendingCallPrivate::QDBusPendingCallPrivate(const QDBusMessage
    &sent, QDBusConnectionPrivate *connection)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingcallprivate.html

    Parameters
    ----------

    sent : QDBusMessage
      Passed on as a value: Qt reads the C++ QDBusMessage, which stays
      Python's own.

    connection : Optional[QDBusConnectionPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDBusPendingCallPrivate::QDBusPendingCallPrivate(const QDBusMessage
    #      &sent, QDBusConnectionPrivate *connection)
    self._noteCreation(QDBusPendingCallPrivate, lambda: Rituals.callFrom(
        'QtDBus',
        'ritual_ZN23QDBusPendingCallPrivateC1ERK12QDBusMessageP22QDBusConne'
        'ctionPrivate',
        self._valueOf(sent), self._addressOf(connection),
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

  def waitForFinished(self) -> None:
    """
    Calls Qt's 'void QDBusPendingCallPrivate::waitForFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingcallprivate.html#waitForFinished
    """
    #  void QDBusPendingCallPrivate::waitForFinished()
    self.uglySide.call(
        'ritual_ZN23QDBusPendingCallPrivate15waitForFinishedEv',
    )

  def checkReceivedSignature(self) -> None:
    """
    Calls Qt's 'void QDBusPendingCallPrivate::checkReceivedSignature()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingcallprivate.html
    """
    #  void QDBusPendingCallPrivate::checkReceivedSignature()
    self.uglySide.call(
        'ritual_ZN23QDBusPendingCallPrivate22checkReceivedSignatureEv',
    )

  @staticmethod
  def waitForFinishedWithGui(*__, **_) -> Never:
    """
    Qt's 'void QDBusPendingCallPrivate::waitForFinishedWithGui()': leans on
    'QDBusPendingCallWatcherHelper::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusPendingCallPrivate.waitForFinishedWithGui' has no cute "
        "function yet. Qt's 'void "
        "QDBusPendingCallPrivate::waitForFinishedWithGui()': leans on "
        "'QDBusPendingCallWatcherHelper::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
