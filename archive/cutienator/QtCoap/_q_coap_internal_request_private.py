"""
QCoapInternalRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoapinternalrequest_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QCoapInternalRequestPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QtCoap, QCoapInternalMessagePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QCoapInternalRequest

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCoapInternalRequestPrivate(QCoapInternalMessagePrivate):
  """
  The cute side of Qt's QCoapInternalRequestPrivate: a plain Python object
  standing in front of one C++ QCoapInternalRequestPrivate.

  It is built on the cute 'QCoapInternalMessagePrivate', as Qt's
  QCoapInternalRequestPrivate is built on Qt's QCoapInternalMessagePrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCoapInternalRequestPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QCoapInternalRequestPrivate that Python can read are attributes, 11 in all:
  'targetUri', 'method', 'connection', 'fullPayload', 'timeout',
  'retransmissionCounter', 'timeoutTimer', 'maxTransmitWaitTimer',
  'multicastExpireTimer', 'observeCancelled', 'transmissionInProgress'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCoapInternalRequest *QCoapInternalRequestPrivate::q_func()
    const': takes in Python what 'QCoapInternalRequest
    *QCoapInternalRequestPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QCoapInternalRequestPrivate is created at the first use, not by
    'QCoapInternalRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCoapInternalRequestPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCoapInternalRequestPrivate'

  #  A C++ QCoapInternalRequestPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCoapInternalRequestPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCoapInternalRequestPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  targetUri = Field()
  method = Field()
  connection = Field()
  fullPayload = Field()
  timeout = Field()
  retransmissionCounter = Field()
  timeoutTimer = Field()
  maxTransmitWaitTimer = Field()
  multicastExpireTimer = Field()
  observeCancelled = Field()
  transmissionInProgress = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @targetUri.GET
  def _getTargetUri(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QCoapInternalRequestPrivate::targetUri' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCoapInternalRequestPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl QCoapInternalRequestPrivate::targetUri
    address = self.uglySide.call(
        'ritual_get_27QCoapInternalRequestPrivate9targetUri',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @method.GET
  def _getMethod(self) -> QtCoap.Method:
    """
    Reads Qt's data member 'QtCoap::Method
    QCoapInternalRequestPrivate::method'.
    """
    #  reads the data member QtCoap::Method
    #      QCoapInternalRequestPrivate::method
    return QtCoap.Method(self.uglySide.call(
        'ritual_get_27QCoapInternalRequestPrivate6method',
    ))

  @connection.GET
  def _getConnection(self) -> Optional[QCoapConnection]:
    """
    Reads Qt's data member 'QCoapConnection *
    QCoapInternalRequestPrivate::connection'.
    """
    #  reads the data member QCoapConnection *
    #      QCoapInternalRequestPrivate::connection
    address = self.uglySide.call(
        'ritual_get_27QCoapInternalRequestPrivate10connection',
    )
    from . import QCoapConnection
    return QCoapConnection._cuteAt(address)

  @fullPayload.GET
  def _getFullPayload(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QCoapInternalRequestPrivate::fullPayload' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCoapInternalRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QCoapInternalRequestPrivate::fullPayload
    address = self.uglySide.call(
        'ritual_get_27QCoapInternalRequestPrivate11fullPayload',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @timeout.GET
  def _getTimeout(self) -> int:
    """
    Reads Qt's data member 'uint QCoapInternalRequestPrivate::timeout'.
    """
    #  reads the data member uint QCoapInternalRequestPrivate::timeout
    return self.uglySide.call(
        'ritual_get_27QCoapInternalRequestPrivate7timeout',
    )

  @retransmissionCounter.GET
  def _getRetransmissionCounter(self) -> int:
    """
    Reads Qt's data member 'uint
    QCoapInternalRequestPrivate::retransmissionCounter'.
    """
    #  reads the data member uint
    #      QCoapInternalRequestPrivate::retransmissionCounter
    return self.uglySide.call(
        'ritual_get_27QCoapInternalRequestPrivate21retransmissionCounter',
    )

  @timeoutTimer.GET
  def _getTimeoutTimer(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer *
    QCoapInternalRequestPrivate::timeoutTimer'.
    """
    #  reads the data member QTimer *
    #      QCoapInternalRequestPrivate::timeoutTimer
    address = self.uglySide.call(
        'ritual_get_27QCoapInternalRequestPrivate12timeoutTimer',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @maxTransmitWaitTimer.GET
  def _getMaxTransmitWaitTimer(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer *
    QCoapInternalRequestPrivate::maxTransmitWaitTimer'.
    """
    #  reads the data member QTimer *
    #      QCoapInternalRequestPrivate::maxTransmitWaitTimer
    address = self.uglySide.call(
        'ritual_get_27QCoapInternalRequestPrivate20maxTransmitWaitTimer',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @multicastExpireTimer.GET
  def _getMulticastExpireTimer(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer *
    QCoapInternalRequestPrivate::multicastExpireTimer'.
    """
    #  reads the data member QTimer *
    #      QCoapInternalRequestPrivate::multicastExpireTimer
    address = self.uglySide.call(
        'ritual_get_27QCoapInternalRequestPrivate20multicastExpireTimer',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @observeCancelled.GET
  def _getObserveCancelled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCoapInternalRequestPrivate::observeCancelled'.
    """
    #  reads the data member bool
    #      QCoapInternalRequestPrivate::observeCancelled
    return self.uglySide.call(
        'ritual_get_27QCoapInternalRequestPrivate16observeCancelled',
    )

  @transmissionInProgress.GET
  def _getTransmissionInProgress(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCoapInternalRequestPrivate::transmissionInProgress'.
    """
    #  reads the data member bool
    #      QCoapInternalRequestPrivate::transmissionInProgress
    return self.uglySide.call(
        'ritual_get_27QCoapInternalRequestPrivate22transmissionInProgress',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @targetUri.SET
  def _setTargetUri(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QCoapInternalRequestPrivate::targetUri'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('targetUri', value, QUrl)
    #  writes the data member QUrl QCoapInternalRequestPrivate::targetUri
    self.uglySide.call(
        'ritual_set_27QCoapInternalRequestPrivate9targetUri',
        self._valueOf(value),
    )

  @method.SET
  def _setMethod(self, value: QtCoap.Method) -> None:
    """
    Writes Qt's data member 'QtCoap::Method
    QCoapInternalRequestPrivate::method'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QtCoap.Method):
      raise TypeException('method', value, QtCoap.Method)
    #  writes the data member QtCoap::Method
    #      QCoapInternalRequestPrivate::method
    self.uglySide.call(
        'ritual_set_27QCoapInternalRequestPrivate6method', value.value,
    )

  @connection.SET
  def _setConnection(self, value: QCoapConnection) -> None:
    """
    Writes Qt's data member 'QCoapConnection *
    QCoapInternalRequestPrivate::connection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCoapConnection
    if not isinstance(value, (QCoapConnection, NoneType)):
      raise TypeException('connection', value, QCoapConnection, NoneType)
    #  writes the data member QCoapConnection *
    #      QCoapInternalRequestPrivate::connection
    self.uglySide.call(
        'ritual_set_27QCoapInternalRequestPrivate10connection',
        self._addressOf(value),
    )

  @fullPayload.SET
  def _setFullPayload(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QCoapInternalRequestPrivate::fullPayload'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('fullPayload', value, QByteArray)
    #  writes the data member QByteArray
    #      QCoapInternalRequestPrivate::fullPayload
    self.uglySide.call(
        'ritual_set_27QCoapInternalRequestPrivate11fullPayload',
        self._valueOf(value),
    )

  @timeout.SET
  def _setTimeout(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QCoapInternalRequestPrivate::timeout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('timeout', value, int)
    #  writes the data member uint QCoapInternalRequestPrivate::timeout
    self.uglySide.call(
        'ritual_set_27QCoapInternalRequestPrivate7timeout', value,
    )

  @retransmissionCounter.SET
  def _setRetransmissionCounter(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QCoapInternalRequestPrivate::retransmissionCounter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('retransmissionCounter', value, int)
    #  writes the data member uint
    #      QCoapInternalRequestPrivate::retransmissionCounter
    self.uglySide.call(
        'ritual_set_27QCoapInternalRequestPrivate21retransmissionCounter',
        value,
    )

  @timeoutTimer.SET
  def _setTimeoutTimer(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer *
    QCoapInternalRequestPrivate::timeoutTimer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException('timeoutTimer', value, QTimer, NoneType)
    #  writes the data member QTimer *
    #      QCoapInternalRequestPrivate::timeoutTimer
    self.uglySide.call(
        'ritual_set_27QCoapInternalRequestPrivate12timeoutTimer',
        self._addressOf(value),
    )

  @maxTransmitWaitTimer.SET
  def _setMaxTransmitWaitTimer(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer *
    QCoapInternalRequestPrivate::maxTransmitWaitTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException('maxTransmitWaitTimer', value, QTimer, NoneType)
    #  writes the data member QTimer *
    #      QCoapInternalRequestPrivate::maxTransmitWaitTimer
    self.uglySide.call(
        'ritual_set_27QCoapInternalRequestPrivate20maxTransmitWaitTimer',
        self._addressOf(value),
    )

  @multicastExpireTimer.SET
  def _setMulticastExpireTimer(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer *
    QCoapInternalRequestPrivate::multicastExpireTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException('multicastExpireTimer', value, QTimer, NoneType)
    #  writes the data member QTimer *
    #      QCoapInternalRequestPrivate::multicastExpireTimer
    self.uglySide.call(
        'ritual_set_27QCoapInternalRequestPrivate20multicastExpireTimer',
        self._addressOf(value),
    )

  @observeCancelled.SET
  def _setObserveCancelled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCoapInternalRequestPrivate::observeCancelled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('observeCancelled', value, bool)
    #  writes the data member bool
    #      QCoapInternalRequestPrivate::observeCancelled
    self.uglySide.call(
        'ritual_set_27QCoapInternalRequestPrivate16observeCancelled', value,
    )

  @transmissionInProgress.SET
  def _setTransmissionInProgress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCoapInternalRequestPrivate::transmissionInProgress'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('transmissionInProgress', value, bool)
    #  writes the data member bool
    #      QCoapInternalRequestPrivate::transmissionInProgress
    self.uglySide.call(
        'ritual_set_27QCoapInternalRequestPrivate22transmissionInProgress',
        value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCoapInternalRequestPrivate::QCoapInternalRequestPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapinternalrequestprivate.html
    """
    #  QCoapInternalRequestPrivate::QCoapInternalRequestPrivate()
    self._noteCreation(QCoapInternalRequestPrivate, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN27QCoapInternalRequestPrivateC1Ev',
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

  def q_func(self) -> Optional[QCoapInternalRequest]:
    """
    Calls Qt's 'QCoapInternalRequest *QCoapInternalRequestPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapinternalrequestprivate.html#q_func

    Returns
    -------

    Optional[QCoapInternalRequest]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCoapInternalRequest *QCoapInternalRequestPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QCoapInternalRequestPrivate6q_funcEv',
    )
    from . import QCoapInternalRequest
    return QCoapInternalRequest._cuteAt(address)
