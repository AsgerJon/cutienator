"""
QNetworkReplyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkreply_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QNetworkReplyPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from ..QtCore import QIODevicePrivate
from . import QNetworkAccessManager, QNetworkHeadersPrivate, QNetworkReply

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNetworkReplyPrivate(QIODevicePrivate, QNetworkHeadersPrivate):
  """
  The cute side of Qt's QNetworkReplyPrivate: a plain Python object standing
  in front of one C++ QNetworkReplyPrivate.

  It is built on the cute 'QIODevicePrivate', as Qt's QNetworkReplyPrivate is
  built on Qt's QIODevicePrivate, and has everything that class has. It is
  built on the cute 'QNetworkHeadersPrivate' as well, as Qt's
  QNetworkReplyPrivate is built on Qt's QNetworkHeadersPrivate too, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QNetworkReplyPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'setManager', 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QNetworkReplyPrivate that Python can read are attributes, 11 in all:
  'request', 'originalRequest', 'url', 'manager', 'readBufferMaxSize',
  'downloadProgressSignalChoke', 'uploadProgressSignalChoke',
  'emitAllUploadProgressSignals', 'operation', 'errorCode', 'isFinished'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QNetworkReply *QNetworkReplyPrivate::q_func() const': takes
    in Python what 'QNetworkReply *QNetworkReplyPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QNetworkAccessManager>
    QNetworkReplyPrivate::manager': a data member of a type Python has no way
    to hand over yet.

  What to expect
  --------------

  - The C++ QNetworkReplyPrivate is created at the first use, not by
    'QNetworkReplyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNetworkReplyPrivate.
  """

  #  The enums Qt writes inside QNetworkReplyPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class State(CuteNum):
    """
    The enum 'QNetworkReplyPrivate::State' of Qt, with the 5 names Qt gives
    in it.
    """

    Idle = Kee[int](0)
    Buffering = Kee[int](1)
    Working = Kee[int](2)
    Finished = Kee[int](3)
    Aborted = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QNetworkReply, QNetworkAccessManager)
  @overload(QNetworkReply, NoneType)
  @overload(NoneType, QNetworkAccessManager)
  @overload(NoneType, NoneType)
  def setManager(
      reply: Optional[QNetworkReply],
      manager: Optional[QNetworkAccessManager],
  ) -> None:
    """
    Calls Qt's 'void QNetworkReplyPrivate::setManager(QNetworkReply *reply,
    QNetworkAccessManager *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyprivate.html#setManager

    Parameters
    ----------

    reply : Optional[QNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    manager : Optional[QNetworkAccessManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QNetworkReplyPrivate::setManager(QNetworkReply *reply,
    #      QNetworkAccessManager *manager)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN20QNetworkReplyPrivate10setManagerEP13QNetworkReplyP21QNe'
        'tworkAccessManager',
        CuteMixin._addressOf(reply), CuteMixin._addressOf(manager),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkReplyPrivate'

  #  Qt's QNetworkReplyPrivate is built on more than one class. The part of a
  #  C++ QNetworkReplyPrivate that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QNetworkHeadersPrivate':
          'ritual_cast_QNetworkReplyPrivate_QNetworkHeadersPrivate',
  }

  #  A C++ QNetworkReplyPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNetworkReplyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkReplyPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  request = Field()
  originalRequest = Field()
  url = Field()
  manager = Field()
  readBufferMaxSize = Field()
  downloadProgressSignalChoke = Field()
  uploadProgressSignalChoke = Field()
  emitAllUploadProgressSignals = Field()
  operation = Field()
  errorCode = Field()
  isFinished = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @request.GET
  def _getRequest(self) -> QNetworkRequest:
    """
    Reads Qt's data member 'QNetworkRequest QNetworkReplyPrivate::request' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QNetworkReplyPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QNetworkRequest QNetworkReplyPrivate::request
    address = self.uglySide.call('ritual_get_20QNetworkReplyPrivate7request')
    from . import QNetworkRequest
    return QNetworkRequest._cuteInside(address, self)

  @originalRequest.GET
  def _getOriginalRequest(self) -> QNetworkRequest:
    """
    Reads Qt's data member 'QNetworkRequest
    QNetworkReplyPrivate::originalRequest' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QNetworkReplyPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QNetworkRequest
    #      QNetworkReplyPrivate::originalRequest
    address = self.uglySide.call(
        'ritual_get_20QNetworkReplyPrivate15originalRequest',
    )
    from . import QNetworkRequest
    return QNetworkRequest._cuteInside(address, self)

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QNetworkReplyPrivate::url' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QNetworkReplyPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QNetworkReplyPrivate::url
    address = self.uglySide.call('ritual_get_20QNetworkReplyPrivate3url')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @manager.GET
  def _getManager(self) -> Optional[QNetworkAccessManager]:
    """
    Reads Qt's data member 'QPointer<QNetworkAccessManager>
    QNetworkReplyPrivate::manager'.
    """
    #  reads the data member QPointer<QNetworkAccessManager>
    #      QNetworkReplyPrivate::manager
    address = self.uglySide.call('ritual_get_20QNetworkReplyPrivate7manager')
    return QNetworkAccessManager._cuteAt(address)

  @readBufferMaxSize.GET
  def _getReadBufferMaxSize(self) -> int:
    """
    Reads Qt's data member 'qint64 QNetworkReplyPrivate::readBufferMaxSize'.
    """
    #  reads the data member qint64 QNetworkReplyPrivate::readBufferMaxSize
    return self.uglySide.call(
        'ritual_get_20QNetworkReplyPrivate17readBufferMaxSize',
    )

  @downloadProgressSignalChoke.GET
  def _getDownloadProgressSignalChoke(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QNetworkReplyPrivate::downloadProgressSignalChoke' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QNetworkReplyPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer
    #      QNetworkReplyPrivate::downloadProgressSignalChoke
    address = self.uglySide.call(
        'ritual_get_20QNetworkReplyPrivate27downloadProgressSignalChoke',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @uploadProgressSignalChoke.GET
  def _getUploadProgressSignalChoke(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QNetworkReplyPrivate::uploadProgressSignalChoke' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNetworkReplyPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer
    #      QNetworkReplyPrivate::uploadProgressSignalChoke
    address = self.uglySide.call(
        'ritual_get_20QNetworkReplyPrivate25uploadProgressSignalChoke',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @emitAllUploadProgressSignals.GET
  def _getEmitAllUploadProgressSignals(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNetworkReplyPrivate::emitAllUploadProgressSignals'.
    """
    #  reads the data member bool
    #      QNetworkReplyPrivate::emitAllUploadProgressSignals
    return self.uglySide.call(
        'ritual_get_20QNetworkReplyPrivate28emitAllUploadProgressSignals',
    )

  @operation.GET
  def _getOperation(self) -> QNetworkAccessManager.Operation:
    """
    Reads Qt's data member 'QNetworkAccessManager::Operation
    QNetworkReplyPrivate::operation'.
    """
    #  reads the data member QNetworkAccessManager::Operation
    #      QNetworkReplyPrivate::operation
    return QNetworkAccessManager.Operation(self.uglySide.call(
        'ritual_get_20QNetworkReplyPrivate9operation',
    ))

  @errorCode.GET
  def _getErrorCode(self) -> QNetworkReply.NetworkError:
    """
    Reads Qt's data member 'QNetworkReply::NetworkError
    QNetworkReplyPrivate::errorCode'.
    """
    #  reads the data member QNetworkReply::NetworkError
    #      QNetworkReplyPrivate::errorCode
    return QNetworkReply.NetworkError(self.uglySide.call(
        'ritual_get_20QNetworkReplyPrivate9errorCode',
    ))

  @isFinished.GET
  def _getIsFinished(self) -> bool:
    """
    Reads Qt's data member 'bool QNetworkReplyPrivate::isFinished'.
    """
    #  reads the data member bool QNetworkReplyPrivate::isFinished
    return self.uglySide.call(
        'ritual_get_20QNetworkReplyPrivate10isFinished',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @request.SET
  def _setRequest(self, value: QNetworkRequest) -> None:
    """
    Writes Qt's data member 'QNetworkRequest QNetworkReplyPrivate::request'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QNetworkRequest
    if not isinstance(value, QNetworkRequest):
      raise TypeException('request', value, QNetworkRequest)
    #  writes the data member QNetworkRequest QNetworkReplyPrivate::request
    self.uglySide.call(
        'ritual_set_20QNetworkReplyPrivate7request', self._valueOf(value),
    )

  @originalRequest.SET
  def _setOriginalRequest(self, value: QNetworkRequest) -> None:
    """
    Writes Qt's data member 'QNetworkRequest
    QNetworkReplyPrivate::originalRequest'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QNetworkRequest
    if not isinstance(value, QNetworkRequest):
      raise TypeException('originalRequest', value, QNetworkRequest)
    #  writes the data member QNetworkRequest
    #      QNetworkReplyPrivate::originalRequest
    self.uglySide.call(
        'ritual_set_20QNetworkReplyPrivate15originalRequest',
        self._valueOf(value),
    )

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QNetworkReplyPrivate::url'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QNetworkReplyPrivate::url
    self.uglySide.call(
        'ritual_set_20QNetworkReplyPrivate3url', self._valueOf(value),
    )

  @readBufferMaxSize.SET
  def _setReadBufferMaxSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QNetworkReplyPrivate::readBufferMaxSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readBufferMaxSize', value, int)
    #  writes the data member qint64 QNetworkReplyPrivate::readBufferMaxSize
    self.uglySide.call(
        'ritual_set_20QNetworkReplyPrivate17readBufferMaxSize', value,
    )

  @downloadProgressSignalChoke.SET
  def _setDownloadProgressSignalChoke(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QNetworkReplyPrivate::downloadProgressSignalChoke'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException(
          'downloadProgressSignalChoke', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QNetworkReplyPrivate::downloadProgressSignalChoke
    self.uglySide.call(
        'ritual_set_20QNetworkReplyPrivate27downloadProgressSignalChoke',
        self._valueOf(value),
    )

  @uploadProgressSignalChoke.SET
  def _setUploadProgressSignalChoke(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QNetworkReplyPrivate::uploadProgressSignalChoke'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('uploadProgressSignalChoke', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QNetworkReplyPrivate::uploadProgressSignalChoke
    self.uglySide.call(
        'ritual_set_20QNetworkReplyPrivate25uploadProgressSignalChoke',
        self._valueOf(value),
    )

  @emitAllUploadProgressSignals.SET
  def _setEmitAllUploadProgressSignals(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNetworkReplyPrivate::emitAllUploadProgressSignals'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('emitAllUploadProgressSignals', value, bool)
    #  writes the data member bool
    #      QNetworkReplyPrivate::emitAllUploadProgressSignals
    self.uglySide.call(
        'ritual_set_20QNetworkReplyPrivate28emitAllUploadProgressSignals',
        value,
    )

  @operation.SET
  def _setOperation(self, value: QNetworkAccessManager.Operation) -> None:
    """
    Writes Qt's data member 'QNetworkAccessManager::Operation
    QNetworkReplyPrivate::operation'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkAccessManager.Operation):
      raise TypeException(
          'operation', value, QNetworkAccessManager.Operation)
    #  writes the data member QNetworkAccessManager::Operation
    #      QNetworkReplyPrivate::operation
    self.uglySide.call(
        'ritual_set_20QNetworkReplyPrivate9operation', value.value,
    )

  @errorCode.SET
  def _setErrorCode(self, value: QNetworkReply.NetworkError) -> None:
    """
    Writes Qt's data member 'QNetworkReply::NetworkError
    QNetworkReplyPrivate::errorCode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkReply.NetworkError):
      raise TypeException('errorCode', value, QNetworkReply.NetworkError)
    #  writes the data member QNetworkReply::NetworkError
    #      QNetworkReplyPrivate::errorCode
    self.uglySide.call(
        'ritual_set_20QNetworkReplyPrivate9errorCode', value.value,
    )

  @isFinished.SET
  def _setIsFinished(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNetworkReplyPrivate::isFinished'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isFinished', value, bool)
    #  writes the data member bool QNetworkReplyPrivate::isFinished
    self.uglySide.call(
        'ritual_set_20QNetworkReplyPrivate10isFinished', value,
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
    'QNetworkReplyPrivate::QNetworkReplyPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyprivate.html#QNetworkReplyPrivate
    """
    #  QNetworkReplyPrivate::QNetworkReplyPrivate()
    self._noteCreation(QNetworkReplyPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN20QNetworkReplyPrivateC1Ev',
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

  def q_func(self) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QNetworkReplyPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qnetworkreplyprivate.html#q_func

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QNetworkReplyPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QNetworkReplyPrivate6q_funcEv')
    return QNetworkReply._cuteAt(address)
