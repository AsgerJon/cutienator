"""
QNearFieldTargetPrivateImpl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNfc/6.12.0/QtNfc/private/qnearfieldtarget_pcsc_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QNearFieldTargetPrivateImpl to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from . import QNearFieldTarget, QNearFieldTargetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject, QVariant
  from . import QNdefMessage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QNdefMessage = WAIT['QNdefMessage']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNearFieldTargetPrivateImpl(QNearFieldTargetPrivate):
  """
  The cute side of Qt's QNearFieldTargetPrivateImpl: a plain Python object
  standing in front of one C++ QNearFieldTargetPrivateImpl.

  It is built on the cute 'QNearFieldTargetPrivate', as Qt's
  QNearFieldTargetPrivateImpl is built on Qt's QNearFieldTargetPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QNearFieldTargetPrivateImpl that has a ritual and
  that Python can call so far, 18 names in all: 'metaObject', 'uid', 'type',
  'accessMethods', 'disconnect', 'maxCommandLength', 'sendCommand',
  'readNdefMessages', 'writeNdefMessages', 'onDisconnected', 'onInvalidated',
  'onRequestCompleted', 'onNdefMessageRead', 'disconnectRequest',
  'sendCommandRequest', 'readNdefMessagesRequest',
  'writeNdefMessagesRequest', 'targetLost'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QNearFieldTargetPrivateImpl that Python can read are
  attributes, 5 in all: 'm_uid', 'm_accessMethods', 'm_maxInputLength',
  'm_connected', 'm_isValid'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QNearFieldTargetPrivateImpl::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QNearFieldTargetPrivateImpl::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QNearFieldTargetPrivateImpl::~QNearFieldTargetPrivateImpl()': the
    destructor: Python never removes a C++ QNearFieldTargetPrivateImpl.

  What has no ritual
  ------------------

  4 of the 25 functions Qt declares: 2 not a gap; 1 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 1
  leans on 'QNearFieldTargetPrivateImpl.

  What to expect
  --------------

  - The C++ QNearFieldTargetPrivateImpl is created at the first use, not by
    'QNearFieldTargetPrivateImpl(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNearFieldTargetPrivateImpl.
  - Qt tells when it has removed the C++ QNearFieldTargetPrivateImpl. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QNearFieldTargetPrivateImpl that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNearFieldTargetPrivateImpl'
  #  The signals Qt declares in QNearFieldTargetPrivateImpl, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'disconnectRequest', 'sendCommandRequest', 'readNdefMessagesRequest',
      'writeNdefMessagesRequest', 'targetLost',
  )

  #  A C++ QNearFieldTargetPrivateImpl Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNearFieldTargetPrivateImpl'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNearFieldTargetPrivateImpl, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_uid = Field()
  m_accessMethods = Field()
  m_maxInputLength = Field()
  m_connected = Field()
  m_isValid = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_uid.GET
  def _getM_uid(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QNearFieldTargetPrivateImpl::m_uid'.
    """
    #  reads the data member const QByteArray
    #      QNearFieldTargetPrivateImpl::m_uid
    address = self.uglySide.call(
        'ritual_get_27QNearFieldTargetPrivateImpl5m_uid',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @m_accessMethods.GET
  def _getM_accessMethods(self) -> QNearFieldTarget.AccessMethods:
    """
    Reads Qt's data member 'QNearFieldTarget::AccessMethods
    QNearFieldTargetPrivateImpl::m_accessMethods'.
    """
    #  reads the data member QNearFieldTarget::AccessMethods
    #      QNearFieldTargetPrivateImpl::m_accessMethods
    return QNearFieldTarget.AccessMethods(self.uglySide.call(
        'ritual_get_27QNearFieldTargetPrivateImpl15m_accessMethods',
    ))

  @m_maxInputLength.GET
  def _getM_maxInputLength(self) -> int:
    """
    Reads Qt's data member 'int
    QNearFieldTargetPrivateImpl::m_maxInputLength'.
    """
    #  reads the data member int
    #      QNearFieldTargetPrivateImpl::m_maxInputLength
    return self.uglySide.call(
        'ritual_get_27QNearFieldTargetPrivateImpl16m_maxInputLength',
    )

  @m_connected.GET
  def _getM_connected(self) -> bool:
    """
    Reads Qt's data member 'bool QNearFieldTargetPrivateImpl::m_connected'.
    """
    #  reads the data member bool QNearFieldTargetPrivateImpl::m_connected
    return self.uglySide.call(
        'ritual_get_27QNearFieldTargetPrivateImpl11m_connected',
    )

  @m_isValid.GET
  def _getM_isValid(self) -> bool:
    """
    Reads Qt's data member 'bool QNearFieldTargetPrivateImpl::m_isValid'.
    """
    #  reads the data member bool QNearFieldTargetPrivateImpl::m_isValid
    return self.uglySide.call(
        'ritual_get_27QNearFieldTargetPrivateImpl9m_isValid',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QNearFieldTargetPrivateImpl::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QNearFieldTargetPrivateImpl::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QNearFieldTargetPrivateImpl10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def uid(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QNearFieldTargetPrivateImpl::uid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#uid

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QNearFieldTargetPrivateImpl::uid() const
    address = self.uglySide.call(
        'ritual_ZNK27QNearFieldTargetPrivateImpl3uidEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def type(self) -> QNearFieldTarget.Type:
    """
    Calls Qt's 'QNearFieldTarget::Type QNearFieldTargetPrivateImpl::type()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#type

    Returns
    -------

    QNearFieldTarget.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QNearFieldTarget.Type(number)' gives.
    """
    #  QNearFieldTarget::Type QNearFieldTargetPrivateImpl::type() const
    return QNearFieldTarget.Type(self.uglySide.call(
        'ritual_ZNK27QNearFieldTargetPrivateImpl4typeEv',
    ))

  def accessMethods(self) -> QNearFieldTarget.AccessMethods:
    """
    Calls Qt's 'QNearFieldTarget::AccessMethods
    QNearFieldTargetPrivateImpl::accessMethods() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#accessMethods

    Returns
    -------

    QNearFieldTarget.AccessMethods
      The value standing for the combination Qt gave back.
    """
    #  QNearFieldTarget::AccessMethods
    #      QNearFieldTargetPrivateImpl::accessMethods() const
    return QNearFieldTarget.AccessMethods(self.uglySide.call(
        'ritual_ZNK27QNearFieldTargetPrivateImpl13accessMethodsEv',
    ))

  def maxCommandLength(self) -> int:
    """
    Calls Qt's 'int QNearFieldTargetPrivateImpl::maxCommandLength() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#maxCommandLength
    """
    #  int QNearFieldTargetPrivateImpl::maxCommandLength() const
    return self.uglySide.call(
        'ritual_ZNK27QNearFieldTargetPrivateImpl16maxCommandLengthEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_accessMethods.SET
  def _setM_accessMethods(
      self,
      value: QNearFieldTarget.AccessMethods,
  ) -> None:
    """
    Writes Qt's data member 'QNearFieldTarget::AccessMethods
    QNearFieldTargetPrivateImpl::m_accessMethods'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QNearFieldTarget.AccessMethods):
      raise TypeException(
          'm_accessMethods', value, QNearFieldTarget.AccessMethods)
    #  writes the data member QNearFieldTarget::AccessMethods
    #      QNearFieldTargetPrivateImpl::m_accessMethods
    self.uglySide.call(
        'ritual_set_27QNearFieldTargetPrivateImpl15m_accessMethods',
        value.value,
    )

  @m_maxInputLength.SET
  def _setM_maxInputLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QNearFieldTargetPrivateImpl::m_maxInputLength'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxInputLength', value, int)
    #  writes the data member int
    #      QNearFieldTargetPrivateImpl::m_maxInputLength
    self.uglySide.call(
        'ritual_set_27QNearFieldTargetPrivateImpl16m_maxInputLength', value,
    )

  @m_connected.SET
  def _setM_connected(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNearFieldTargetPrivateImpl::m_connected'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_connected', value, bool)
    #  writes the data member bool QNearFieldTargetPrivateImpl::m_connected
    self.uglySide.call(
        'ritual_set_27QNearFieldTargetPrivateImpl11m_connected', value,
    )

  @m_isValid.SET
  def _setM_isValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNearFieldTargetPrivateImpl::m_isValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isValid', value, bool)
    #  writes the data member bool QNearFieldTargetPrivateImpl::m_isValid
    self.uglySide.call(
        'ritual_set_27QNearFieldTargetPrivateImpl9m_isValid', value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QNearFieldTargetPrivateImpl::QNearFieldTargetPrivateImpl(const
    QByteArray &uid, QNearFieldTarget::AccessMethods accessMethods, int
    maxInputLength, QObject *parent)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_NFC_PCSC'.
    """
    raise NotImplementedError(
        "'QNearFieldTargetPrivateImpl.__init__' has no cute function yet. "
        "Qt's "
        "'QNearFieldTargetPrivateImpl::QNearFieldTargetPrivateImpl(const "
        "QByteArray &uid, QNearFieldTarget::AccessMethods accessMethods, "
        "int maxInputLength, QObject *parent)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'QT_NFC_PCSC'.")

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

  def disconnect(self) -> bool:
    """
    Calls Qt's 'bool QNearFieldTargetPrivateImpl::disconnect()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#disconnect
    """
    #  bool QNearFieldTargetPrivateImpl::disconnect()
    return self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl10disconnectEv',
    )

  @overload(QByteArray)
  def sendCommand(self, command: QByteArray) -> QNearFieldTarget.RequestId:
    """
    Calls Qt's 'QNearFieldTarget::RequestId
    QNearFieldTargetPrivateImpl::sendCommand(const QByteArray &command)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#sendCommand

    Parameters
    ----------

    command : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QNearFieldTarget.RequestId
      A new cute QNearFieldTarget::RequestId around the copy Qt gave back.
      Python owns it.
    """
    #  QNearFieldTarget::RequestId
    #      QNearFieldTargetPrivateImpl::sendCommand(const QByteArray
    #      &command)
    address = self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl11sendCommandERK10QByteArray',
        self._valueOf(command),
    )
    return QNearFieldTarget.RequestId._cuteOwning(address)

  def readNdefMessages(self) -> QNearFieldTarget.RequestId:
    """
    Calls Qt's 'QNearFieldTarget::RequestId
    QNearFieldTargetPrivateImpl::readNdefMessages()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#readNdefMessages

    Returns
    -------

    QNearFieldTarget.RequestId
      A new cute QNearFieldTarget::RequestId around the copy Qt gave back.
      Python owns it.
    """
    #  QNearFieldTarget::RequestId
    #      QNearFieldTargetPrivateImpl::readNdefMessages()
    address = self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl16readNdefMessagesEv',
    )
    return QNearFieldTarget.RequestId._cuteOwning(address)

  @overload(QList[QNdefMessage])
  def writeNdefMessages(
      self,
      messages: QList[QNdefMessage],
  ) -> QNearFieldTarget.RequestId:
    """
    Calls Qt's 'QNearFieldTarget::RequestId
    QNearFieldTargetPrivateImpl::writeNdefMessages(const QList<QNdefMessage>
    &messages)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#writeNdefMessages

    Parameters
    ----------

    messages : QList[QNdefMessage]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QNearFieldTarget.RequestId
      A new cute QNearFieldTarget::RequestId around the copy Qt gave back.
      Python owns it.
    """
    #  QNearFieldTarget::RequestId
    #      QNearFieldTargetPrivateImpl::writeNdefMessages(const
    #      QList<QNdefMessage> &messages)
    address = self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl17writeNdefMessagesERK5QList'
        'I12QNdefMessageE',
        self._valueOf(messages),
    )
    return QNearFieldTarget.RequestId._cuteOwning(address)

  def onDisconnected(self) -> None:
    """
    Calls Qt's 'void QNearFieldTargetPrivateImpl::onDisconnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#onDisconnected
    """
    #  void QNearFieldTargetPrivateImpl::onDisconnected()
    self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl14onDisconnectedEv',
    )

  def onInvalidated(self) -> None:
    """
    Calls Qt's 'void QNearFieldTargetPrivateImpl::onInvalidated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#onInvalidated
    """
    #  void QNearFieldTargetPrivateImpl::onInvalidated()
    self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl13onInvalidatedEv',
    )

  @overload(QNearFieldTarget.RequestId, QNearFieldTarget.Error, QVariant)
  def onRequestCompleted(
      self,
      request: QNearFieldTarget.RequestId,
      reason: QNearFieldTarget.Error,
      result: QVariant,
  ) -> None:
    """
    Calls Qt's 'void QNearFieldTargetPrivateImpl::onRequestCompleted(const
    QNearFieldTarget::RequestId &request, QNearFieldTarget::Error reason,
    const QVariant &result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html

    Parameters
    ----------

    request : QNearFieldTarget.RequestId
      Passed on as a value: Qt reads the C++ QNearFieldTarget::RequestId,
      which stays Python's own.

    reason : QNearFieldTarget.Error
      Passed on as its number.

    result : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QNearFieldTargetPrivateImpl::onRequestCompleted(const
    #      QNearFieldTarget::RequestId &request, QNearFieldTarget::Error
    #      reason, const QVariant &result)
    self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl18onRequestCompletedERKN16QN'
        'earFieldTarget9RequestIdENS0_5ErrorERK8QVariant',
        self._valueOf(request), reason.value, self._valueOf(result),
    )

  @overload(QNdefMessage)
  def onNdefMessageRead(self, message: QNdefMessage) -> None:
    """
    Calls Qt's 'void QNearFieldTargetPrivateImpl::onNdefMessageRead(const
    QNdefMessage &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#onNdefMessageRead

    Parameters
    ----------

    message : QNdefMessage
      Passed on as a value: Qt reads the C++ QNdefMessage, which stays
      Python's own.
    """
    #  void QNearFieldTargetPrivateImpl::onNdefMessageRead(const QNdefMessage
    #      &message)
    self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl17onNdefMessageReadERK12QNde'
        'fMessage',
        self._valueOf(message),
    )

  def disconnectRequest(self) -> None:
    """
    Calls Qt's 'void QNearFieldTargetPrivateImpl::disconnectRequest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#disconnectRequest
    """
    #  void QNearFieldTargetPrivateImpl::disconnectRequest()
    self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl17disconnectRequestEv',
    )

  @overload(QNearFieldTarget.RequestId, QByteArray)
  def sendCommandRequest(
      self,
      request: QNearFieldTarget.RequestId,
      command: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QNearFieldTargetPrivateImpl::sendCommandRequest(const
    QNearFieldTarget::RequestId &request, const QByteArray &command)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html

    Parameters
    ----------

    request : QNearFieldTarget.RequestId
      Passed on as a value: Qt reads the C++ QNearFieldTarget::RequestId,
      which stays Python's own.

    command : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QNearFieldTargetPrivateImpl::sendCommandRequest(const
    #      QNearFieldTarget::RequestId &request, const QByteArray &command)
    self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl18sendCommandRequestERKN16QN'
        'earFieldTarget9RequestIdERK10QByteArray',
        self._valueOf(request), self._valueOf(command),
    )

  @overload(QNearFieldTarget.RequestId)
  def readNdefMessagesRequest(
      self,
      request: QNearFieldTarget.RequestId,
  ) -> None:
    """
    Calls Qt's 'void
    QNearFieldTargetPrivateImpl::readNdefMessagesRequest(const
    QNearFieldTarget::RequestId &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html

    Parameters
    ----------

    request : QNearFieldTarget.RequestId
      Passed on as a value: Qt reads the C++ QNearFieldTarget::RequestId,
      which stays Python's own.
    """
    #  void QNearFieldTargetPrivateImpl::readNdefMessagesRequest(const
    #      QNearFieldTarget::RequestId &request)
    self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl23readNdefMessagesRequestERK'
        'N16QNearFieldTarget9RequestIdE',
        self._valueOf(request),
    )

  @overload(QNearFieldTarget.RequestId, QList[QNdefMessage])
  def writeNdefMessagesRequest(
      self,
      request: QNearFieldTarget.RequestId,
      messages: QList[QNdefMessage],
  ) -> None:
    """
    Calls Qt's 'void
    QNearFieldTargetPrivateImpl::writeNdefMessagesRequest(const
    QNearFieldTarget::RequestId &request, const QList<QNdefMessage>
    &messages)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html

    Parameters
    ----------

    request : QNearFieldTarget.RequestId
      Passed on as a value: Qt reads the C++ QNearFieldTarget::RequestId,
      which stays Python's own.

    messages : QList[QNdefMessage]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QNearFieldTargetPrivateImpl::writeNdefMessagesRequest(const
    #      QNearFieldTarget::RequestId &request, const QList<QNdefMessage>
    #      &messages)
    self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl24writeNdefMessagesRequestER'
        'KN16QNearFieldTarget9RequestIdERK5QListI12QNdefMessageE',
        self._valueOf(request), self._valueOf(messages),
    )

  @overload(QNearFieldTargetPrivate)
  @overload(NoneType)
  def targetLost(self, target: Optional[QNearFieldTargetPrivate]) -> None:
    """
    Calls Qt's 'void
    QNearFieldTargetPrivateImpl::targetLost(QNearFieldTargetPrivate
    *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnearfieldtargetprivateimpl.html#targetLost

    Parameters
    ----------

    target : Optional[QNearFieldTargetPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QNearFieldTargetPrivateImpl::targetLost(QNearFieldTargetPrivate
    #      *target)
    self.uglySide.call(
        'ritual_ZN27QNearFieldTargetPrivateImpl10targetLostEP23QNearFieldTa'
        'rgetPrivate',
        self._addressOf(target),
    )
