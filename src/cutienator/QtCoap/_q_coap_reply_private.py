"""
QCoapReplyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoapreply_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCoapReplyPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QIODevicePrivate
from . import QtCoap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QObject
  from ..QtNetwork import QHostAddress
  from . import QCoapMessage, QCoapReply, QCoapRequest
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QCoapMessage = WAIT['QCoapMessage']
  QCoapRequest = WAIT['QCoapRequest']
  QHostAddress = WAIT['QHostAddress']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCoapReplyPrivate(QIODevicePrivate):
  """
  The cute side of Qt's QCoapReplyPrivate: a plain Python object standing in
  front of one C++ QCoapReplyPrivate.

  It is built on the cute 'QIODevicePrivate', as Qt's QCoapReplyPrivate is
  built on Qt's QIODevicePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCoapReplyPrivate that has a ritual and that Python
  can call so far, 8 names in all: '_q_setRunning', '_q_setContent',
  '_q_setNotified', '_q_setObserveCancelled', '_q_setFinished',
  '_q_setError', 'createCoapReply', 'q_func'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QCoapReplyPrivate that
  Python can read are attributes, 7 in all: 'request', 'message',
  'responseCode', 'error', 'isRunning', 'isFinished', 'isAborted'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCoapReply *QCoapReplyPrivate::q_func() const': takes in
    Python what 'QCoapReply *QCoapReplyPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QCoapReplyPrivate is created at the first use, not by
    'QCoapReplyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCoapReplyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCoapRequest)
  @overload(QCoapRequest, QObject)
  @overload(QCoapRequest, NoneType)
  def createCoapReply(
      request: QCoapRequest,
      parent: Optional[QObject] = None,
  ) -> Optional[QCoapReply]:
    """
    Calls Qt's 'QCoapReply *QCoapReplyPrivate::createCoapReply(const
    QCoapRequest &request, QObject *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapreplyprivate.html#createCoapReply

    Parameters
    ----------

    request : QCoapRequest
      Passed on as a value: Qt reads the C++ QCoapRequest, which stays
      Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QCoapReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCoapReply *QCoapReplyPrivate::createCoapReply(const QCoapRequest
    #      &request, QObject *parent)
    address = Rituals.callFrom(
        'QtCoap',
        'ritual_ZN17QCoapReplyPrivate15createCoapReplyERK12QCoapRequestP7QO'
        'bject',
        CuteMixin._valueOf(request), CuteMixin._addressOf(parent, 'QObject'),
    )
    from . import QCoapReply
    return QCoapReply._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCoapReplyPrivate'

  #  What C++ makes a QCoapReplyPrivate of, unasked, where a
  #  QCoapReplyPrivate is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QCoapReplyPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QCoapRequest',)

  #  A C++ QCoapReplyPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCoapReplyPrivate'

  #  The functions Qt calls itself that QCoapReplyPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      '_q_setContent': (
          ('_ZN17QCoapReplyPrivate13_q_setContentERK12QHostAddressRK12QCoap'
           'MessageN6QtCoap12ResponseCodeE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtNetwork:QHostAddress'),
               ('address', 'value', 'QtCoap:QCoapMessage'),
               ('int', 'enum', 'QtCoap:QtCoap.ResponseCode'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCoapReplyPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  request = Field()
  message = Field()
  responseCode = Field()
  error = Field()
  isRunning = Field()
  isFinished = Field()
  isAborted = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @request.GET
  def _getRequest(self) -> QCoapRequest:
    """
    Reads Qt's data member 'QCoapRequest QCoapReplyPrivate::request' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCoapReplyPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QCoapRequest QCoapReplyPrivate::request
    address = self.uglySide.call('ritual_get_17QCoapReplyPrivate7request')
    from . import QCoapRequest
    return QCoapRequest._cuteInside(address, self)

  @message.GET
  def _getMessage(self) -> QCoapMessage:
    """
    Reads Qt's data member 'QCoapMessage QCoapReplyPrivate::message' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCoapReplyPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QCoapMessage QCoapReplyPrivate::message
    address = self.uglySide.call('ritual_get_17QCoapReplyPrivate7message')
    from . import QCoapMessage
    return QCoapMessage._cuteInside(address, self)

  @responseCode.GET
  def _getResponseCode(self) -> QtCoap.ResponseCode:
    """
    Reads Qt's data member 'QtCoap::ResponseCode
    QCoapReplyPrivate::responseCode'.
    """
    #  reads the data member QtCoap::ResponseCode
    #      QCoapReplyPrivate::responseCode
    return QtCoap.ResponseCode(self.uglySide.call(
        'ritual_get_17QCoapReplyPrivate12responseCode',
    ))

  @error.GET
  def _getError(self) -> QtCoap.Error:
    """
    Reads Qt's data member 'QtCoap::Error QCoapReplyPrivate::error'.
    """
    #  reads the data member QtCoap::Error QCoapReplyPrivate::error
    return QtCoap.Error(self.uglySide.call(
        'ritual_get_17QCoapReplyPrivate5error',
    ))

  @isRunning.GET
  def _getIsRunning(self) -> bool:
    """
    Reads Qt's data member 'bool QCoapReplyPrivate::isRunning'.
    """
    #  reads the data member bool QCoapReplyPrivate::isRunning
    return self.uglySide.call('ritual_get_17QCoapReplyPrivate9isRunning')

  @isFinished.GET
  def _getIsFinished(self) -> bool:
    """
    Reads Qt's data member 'bool QCoapReplyPrivate::isFinished'.
    """
    #  reads the data member bool QCoapReplyPrivate::isFinished
    return self.uglySide.call('ritual_get_17QCoapReplyPrivate10isFinished')

  @isAborted.GET
  def _getIsAborted(self) -> bool:
    """
    Reads Qt's data member 'bool QCoapReplyPrivate::isAborted'.
    """
    #  reads the data member bool QCoapReplyPrivate::isAborted
    return self.uglySide.call('ritual_get_17QCoapReplyPrivate9isAborted')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @request.SET
  def _setRequest(self, value: QCoapRequest) -> None:
    """
    Writes Qt's data member 'QCoapRequest QCoapReplyPrivate::request'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCoapRequest
    if not isinstance(value, QCoapRequest):
      raise TypeException('request', value, QCoapRequest)
    #  writes the data member QCoapRequest QCoapReplyPrivate::request
    self.uglySide.call(
        'ritual_set_17QCoapReplyPrivate7request', self._valueOf(value),
    )

  @message.SET
  def _setMessage(self, value: QCoapMessage) -> None:
    """
    Writes Qt's data member 'QCoapMessage QCoapReplyPrivate::message'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCoapMessage
    if not isinstance(value, QCoapMessage):
      raise TypeException('message', value, QCoapMessage)
    #  writes the data member QCoapMessage QCoapReplyPrivate::message
    self.uglySide.call(
        'ritual_set_17QCoapReplyPrivate7message', self._valueOf(value),
    )

  @responseCode.SET
  def _setResponseCode(self, value: QtCoap.ResponseCode) -> None:
    """
    Writes Qt's data member 'QtCoap::ResponseCode
    QCoapReplyPrivate::responseCode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtCoap.ResponseCode):
      raise TypeException('responseCode', value, QtCoap.ResponseCode)
    #  writes the data member QtCoap::ResponseCode
    #      QCoapReplyPrivate::responseCode
    self.uglySide.call(
        'ritual_set_17QCoapReplyPrivate12responseCode', value.value,
    )

  @error.SET
  def _setError(self, value: QtCoap.Error) -> None:
    """
    Writes Qt's data member 'QtCoap::Error QCoapReplyPrivate::error'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtCoap.Error):
      raise TypeException('error', value, QtCoap.Error)
    #  writes the data member QtCoap::Error QCoapReplyPrivate::error
    self.uglySide.call('ritual_set_17QCoapReplyPrivate5error', value.value)

  @isRunning.SET
  def _setIsRunning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCoapReplyPrivate::isRunning'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isRunning', value, bool)
    #  writes the data member bool QCoapReplyPrivate::isRunning
    self.uglySide.call('ritual_set_17QCoapReplyPrivate9isRunning', value)

  @isFinished.SET
  def _setIsFinished(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCoapReplyPrivate::isFinished'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isFinished', value, bool)
    #  writes the data member bool QCoapReplyPrivate::isFinished
    self.uglySide.call('ritual_set_17QCoapReplyPrivate10isFinished', value)

  @isAborted.SET
  def _setIsAborted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCoapReplyPrivate::isAborted'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isAborted', value, bool)
    #  writes the data member bool QCoapReplyPrivate::isAborted
    self.uglySide.call('ritual_set_17QCoapReplyPrivate9isAborted', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QCoapRequest)
  def __init__(self, request: QCoapRequest) -> None:
    """
    Notes what was given, for Qt's
    'QCoapReplyPrivate::QCoapReplyPrivate(const QCoapRequest &request)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapreplyprivate.html#QCoapReplyPrivate

    Parameters
    ----------

    request : QCoapRequest
      Passed on as a value: Qt reads the C++ QCoapRequest, which stays
      Python's own.
    """
    #  QCoapReplyPrivate::QCoapReplyPrivate(const QCoapRequest &request)
    self._noteCreation(QCoapReplyPrivate, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN17QCoapReplyPrivateC1ERK12QCoapRequest',
        self._valueOf(request),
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

  @overload(QByteArray, int)
  def _q_setRunning(self, token: QByteArray, messageId: int) -> None:
    """
    Calls Qt's 'void QCoapReplyPrivate::_q_setRunning(const QCoapToken &a0,
    QCoapMessageId a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapreplyprivate.html#_q_setRunning

    Parameters
    ----------

    token : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    messageId : int
      Passed on as it is.
    """
    #  void QCoapReplyPrivate::_q_setRunning(const QCoapToken &a0,
    #      QCoapMessageId a1)
    self.uglySide.call(
        'ritual_ZN17QCoapReplyPrivate13_q_setRunningERK10QByteArrayt',
        self._valueOf(token), messageId,
    )

  @overload(QHostAddress, QCoapMessage, QtCoap.ResponseCode)
  def _q_setContent(
      self,
      sender: QHostAddress,
      msg: QCoapMessage,
      code: QtCoap.ResponseCode,
  ) -> None:
    """
    Calls Qt's 'void QCoapReplyPrivate::_q_setContent(const QHostAddress
    &sender, const QCoapMessage &a1, QtCoap::ResponseCode a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapreplyprivate.html#_q_setContent

    Parameters
    ----------

    sender : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    msg : QCoapMessage
      Passed on as a value: Qt reads the C++ QCoapMessage, which stays
      Python's own.

    code : QtCoap.ResponseCode
      Passed on as its number.
    """
    #  void QCoapReplyPrivate::_q_setContent(const QHostAddress &sender,
    #      const QCoapMessage &a1, QtCoap::ResponseCode a2)
    ritual = (
        'ritual_ZN17QCoapReplyPrivate13_q_setContentERK12QHostAddressRK12QC'
        'oapMessageN6QtCoap12ResponseCodeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QCoapReplyPrivate13_q_setContentERK12QHostAddress'
          'RK12QCoapMessageN6QtCoap12ResponseCodeE')
    self.uglySide.call(
        ritual, self._valueOf(sender), self._valueOf(msg), code.value,
    )

  def _q_setNotified(self) -> None:
    """
    Calls Qt's 'void QCoapReplyPrivate::_q_setNotified()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapreplyprivate.html#_q_setNotified
    """
    #  void QCoapReplyPrivate::_q_setNotified()
    self.uglySide.call('ritual_ZN17QCoapReplyPrivate14_q_setNotifiedEv')

  def _q_setObserveCancelled(self) -> None:
    """
    Calls Qt's 'void QCoapReplyPrivate::_q_setObserveCancelled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapreplyprivate.html#_q_setObserveCancelled
    """
    #  void QCoapReplyPrivate::_q_setObserveCancelled()
    self.uglySide.call(
        'ritual_ZN17QCoapReplyPrivate22_q_setObserveCancelledEv',
    )

  @overload()
  @overload(QtCoap.Error)
  def _q_setFinished(self, newError: QtCoap.Error = QtCoap.Error.Ok) -> None:
    """
    Calls Qt's 'void QCoapReplyPrivate::_q_setFinished(QtCoap::Error a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapreplyprivate.html#_q_setFinished

    Parameters
    ----------

    newError : QtCoap.Error
      Passed on as its number. May be left out, as in Qt: it is then
      QtCoap.Error.Ok.
    """
    #  void QCoapReplyPrivate::_q_setFinished(QtCoap::Error a0)
    self.uglySide.call(
        'ritual_ZN17QCoapReplyPrivate14_q_setFinishedEN6QtCoap5ErrorE',
        newError.value,
    )

  @overload(QtCoap.ResponseCode)
  def _q_setError(self, code: QtCoap.ResponseCode) -> None:
    """
    Calls Qt's 'void QCoapReplyPrivate::_q_setError(QtCoap::ResponseCode
    code)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoapreplyprivate.html#_q_setError

    Parameters
    ----------

    code : QtCoap.ResponseCode
      Passed on as its number.
    """
    #  void QCoapReplyPrivate::_q_setError(QtCoap::ResponseCode code)
    self.uglySide.call(
        'ritual_ZN17QCoapReplyPrivate11_q_setErrorEN6QtCoap12ResponseCodeE',
        code.value,
    )

  @overload(QtCoap.Error)
  def _q_setError(self, a0: QtCoap.Error) -> None:
    """
    Calls Qt's 'void QCoapReplyPrivate::_q_setError(QtCoap::Error a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoapreplyprivate.html#_q_setError

    Parameters
    ----------

    a0 : QtCoap.Error
      Passed on as its number.
    """
    #  void QCoapReplyPrivate::_q_setError(QtCoap::Error a0)
    self.uglySide.call(
        'ritual_ZN17QCoapReplyPrivate11_q_setErrorEN6QtCoap5ErrorE',
        a0.value,
    )

  def q_func(self) -> Optional[QCoapReply]:
    """
    Calls Qt's 'QCoapReply *QCoapReplyPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcoapreplyprivate.html#q_func

    Returns
    -------

    Optional[QCoapReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCoapReply *QCoapReplyPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QCoapReplyPrivate6q_funcEv')
    from . import QCoapReply
    return QCoapReply._cuteAt(address)
