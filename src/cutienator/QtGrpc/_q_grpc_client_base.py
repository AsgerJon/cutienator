"""
QGrpcClientBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcclientbase.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QLatin1String, QMetaObject, QMetaType
  from ..QtProtobuf import QProtobufMessage
  from . import QAbstractGrpcChannel, QGrpcBidiStream, QGrpcCallOptions
  from . import QGrpcCallReply, QGrpcClientStream, QGrpcOperation
  from . import QGrpcServerStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractGrpcChannel = WAIT['QAbstractGrpcChannel']
  QEvent = WAIT['QEvent']
  QGrpcCallOptions = WAIT['QGrpcCallOptions']
  QGrpcOperation = WAIT['QGrpcOperation']
  QLatin1String = WAIT['QLatin1String']
  QMetaType = WAIT['QMetaType']
  QProtobufMessage = WAIT['QProtobufMessage']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGrpcClientBase(QObject):
  """
  The cute side of Qt's QGrpcClientBase: a plain Python object standing in
  front of one C++ QGrpcClientBase.

  It is built on the cute 'QObject', as Qt's QGrpcClientBase is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGrpcClientBase that has a ritual and that Python
  can call so far, 12 names in all: 'metaObject', 'tr', 'attachChannel',
  'channel', 'channelChanged', 'call', 'serverStream', 'clientStream',
  'bidiStream', 'setOperationResponseMetaType', 'd_func', 'event'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QGrpcClientBase::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QGrpcClientBase::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QGrpcClientBase::~QGrpcClientBase()': the destructor: Python never
    removes a C++ QGrpcClientBase.
  - Qt's 'const QGrpcClientBasePrivate *QGrpcClientBase::d_func() const':
    takes in Python what 'QGrpcClientBasePrivate *QGrpcClientBase::d_func()'
    takes.

  What has no ritual
  ------------------

  6 of the 23 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QGrpcClientBase is created at the first use, not by
    'QGrpcClientBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcClientBase.
  - Qt tells when it has removed the C++ QGrpcClientBase. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QGrpcClientBase::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcclientbase.html#tr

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
    #  QString QGrpcClientBase::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZN15QGrpcClientBase2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QGrpcOperation, QMetaType)
  @overload(NoneType, QMetaType)
  def setOperationResponseMetaType(
      operation: Optional[QGrpcOperation],
      responseMetaType: QMetaType,
  ) -> None:
    """
    Calls Qt's 'void
    QGrpcClientBase::setOperationResponseMetaType(QGrpcOperation *operation,
    QMetaType responseMetaType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcclientbase.html#setOperationResponseMetaType

    Parameters
    ----------

    operation : Optional[QGrpcOperation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    responseMetaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QGrpcClientBase::setOperationResponseMetaType(QGrpcOperation
    #      *operation, QMetaType responseMetaType)
    Rituals.callFrom(
        'QtGrpc',
        'ritual_ZN15QGrpcClientBase28setOperationResponseMetaTypeEP14QGrpcO'
        'peration9QMetaType',
        CuteMixin._addressOf(operation),
        CuteMixin._valueOf(responseMetaType),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcClientBase'
  #  The signals Qt declares in QGrpcClientBase, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('channelChanged',)

  #  A C++ QGrpcClientBase Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGrpcClientBase'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QGrpcClientBase::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcclientbase.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QGrpcClientBase::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QGrpcClientBase10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def channel(self) -> Optional[QAbstractGrpcChannel]:
    """
    Calls Qt's 'std::shared_ptr<QAbstractGrpcChannel>
    QGrpcClientBase::channel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcclientbase.html#channel

    Returns
    -------

    Optional[QAbstractGrpcChannel]
      The cute object the std::shared_ptr<QAbstractGrpcChannel> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  std::shared_ptr<QAbstractGrpcChannel> QGrpcClientBase::channel() const
    address = self.uglySide.call('ritual_ZNK15QGrpcClientBase7channelEv')
    from . import QAbstractGrpcChannel
    return QAbstractGrpcChannel._cuteShared(
        address,
        'QtGrpc',
        'QGrpcClientBase__ssp_QAbstractGrpcChannel')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QLatin1String)
  @overload(QLatin1String, QObject)
  @overload(QLatin1String, NoneType)
  def __init__(
      self,
      service: QLatin1String,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGrpcClientBase::QGrpcClientBase(QLatin1StringView service, QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcclientbase.html#QGrpcClientBase

    Parameters
    ----------

    service : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QGrpcClientBase::QGrpcClientBase(QLatin1StringView service, QObject
    #      *parent)
    self._noteCreation(QGrpcClientBase, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN15QGrpcClientBaseC1E13QLatin1StringP7QObject',
        self._valueOf(service), self._addressOf(parent, 'QObject'),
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

  @overload(QAbstractGrpcChannel)
  @overload(NoneType)
  def attachChannel(self, channel: Optional[QAbstractGrpcChannel]) -> bool:
    """
    Calls Qt's 'bool
    QGrpcClientBase::attachChannel(std::shared_ptr<QAbstractGrpcChannel>
    channel)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcclientbase.html#attachChannel

    Parameters
    ----------

    channel : Optional[QAbstractGrpcChannel]
      Passed on as a std::shared_ptr<QAbstractGrpcChannel> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.
    """
    #  bool QGrpcClientBase::attachChannel(std::
    #      shared_ptr<QAbstractGrpcChannel> channel)
    return self.uglySide.call(
        'ritual_ZN15QGrpcClientBase13attachChannelESt10shared_ptrI20QAbstra'
        'ctGrpcChannelE',
        self._sharedOf(channel, 'QtGrpc',
        'QGrpcClientBase__ssp_QAbstractGrpcChannel'),
    )

  def channelChanged(self) -> None:
    """
    Calls Qt's 'void QGrpcClientBase::channelChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcclientbase.html#channelChanged
    """
    #  void QGrpcClientBase::channelChanged()
    self.uglySide.call('ritual_ZN15QGrpcClientBase14channelChangedEv')

  @overload(QLatin1String, QProtobufMessage, QGrpcCallOptions)
  def call(
      self,
      method: QLatin1String,
      arg: QProtobufMessage,
      options: QGrpcCallOptions,
  ) -> Optional[QGrpcCallReply]:
    """
    Calls Qt's 'std::unique_ptr<QGrpcCallReply>
    QGrpcClientBase::call(QLatin1StringView method, const QProtobufMessage
    &arg, const QGrpcCallOptions &options)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcclientbase.html#call

    Parameters
    ----------

    method : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    arg : QProtobufMessage
      Passed on as a value: Qt reads the C++ QProtobufMessage, which stays
      Python's own.

    options : QGrpcCallOptions
      Passed on as a value: Qt reads the C++ QGrpcCallOptions, which stays
      Python's own.

    Returns
    -------

    Optional[QGrpcCallReply]
      The object Qt gave out of its std::unique_ptr<QGrpcCallReply>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QGrpcCallReply>
    #      QGrpcClientBase::call(QLatin1StringView method, const
    #      QProtobufMessage &arg, const QGrpcCallOptions &options)
    address = self.uglySide.call(
        'ritual_ZN15QGrpcClientBase4callE13QLatin1StringRK16QProtobufMessag'
        'eRK16QGrpcCallOptions',
        self._valueOf(method), self._valueOf(arg), self._valueOf(options),
    )
    from . import QGrpcCallReply
    return QGrpcCallReply._cuteTaken(address)

  @overload(QLatin1String, QProtobufMessage, QGrpcCallOptions)
  def serverStream(
      self,
      method: QLatin1String,
      arg: QProtobufMessage,
      options: QGrpcCallOptions,
  ) -> Optional[QGrpcServerStream]:
    """
    Calls Qt's 'std::unique_ptr<QGrpcServerStream>
    QGrpcClientBase::serverStream(QLatin1StringView method, const
    QProtobufMessage &arg, const QGrpcCallOptions &options)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcclientbase.html#serverStream

    Parameters
    ----------

    method : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    arg : QProtobufMessage
      Passed on as a value: Qt reads the C++ QProtobufMessage, which stays
      Python's own.

    options : QGrpcCallOptions
      Passed on as a value: Qt reads the C++ QGrpcCallOptions, which stays
      Python's own.

    Returns
    -------

    Optional[QGrpcServerStream]
      The object Qt gave out of its std::unique_ptr<QGrpcServerStream>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QGrpcServerStream>
    #      QGrpcClientBase::serverStream(QLatin1StringView method, const
    #      QProtobufMessage &arg, const QGrpcCallOptions &options)
    address = self.uglySide.call(
        'ritual_ZN15QGrpcClientBase12serverStreamE13QLatin1StringRK16QProto'
        'bufMessageRK16QGrpcCallOptions',
        self._valueOf(method), self._valueOf(arg), self._valueOf(options),
    )
    from . import QGrpcServerStream
    return QGrpcServerStream._cuteTaken(address)

  @overload(QLatin1String, QProtobufMessage, QGrpcCallOptions)
  def clientStream(
      self,
      method: QLatin1String,
      arg: QProtobufMessage,
      options: QGrpcCallOptions,
  ) -> Optional[QGrpcClientStream]:
    """
    Calls Qt's 'std::unique_ptr<QGrpcClientStream>
    QGrpcClientBase::clientStream(QLatin1StringView method, const
    QProtobufMessage &arg, const QGrpcCallOptions &options)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcclientbase.html#clientStream

    Parameters
    ----------

    method : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    arg : QProtobufMessage
      Passed on as a value: Qt reads the C++ QProtobufMessage, which stays
      Python's own.

    options : QGrpcCallOptions
      Passed on as a value: Qt reads the C++ QGrpcCallOptions, which stays
      Python's own.

    Returns
    -------

    Optional[QGrpcClientStream]
      The object Qt gave out of its std::unique_ptr<QGrpcClientStream>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QGrpcClientStream>
    #      QGrpcClientBase::clientStream(QLatin1StringView method, const
    #      QProtobufMessage &arg, const QGrpcCallOptions &options)
    address = self.uglySide.call(
        'ritual_ZN15QGrpcClientBase12clientStreamE13QLatin1StringRK16QProto'
        'bufMessageRK16QGrpcCallOptions',
        self._valueOf(method), self._valueOf(arg), self._valueOf(options),
    )
    from . import QGrpcClientStream
    return QGrpcClientStream._cuteTaken(address)

  @overload(QLatin1String, QProtobufMessage, QGrpcCallOptions)
  def bidiStream(
      self,
      method: QLatin1String,
      arg: QProtobufMessage,
      options: QGrpcCallOptions,
  ) -> Optional[QGrpcBidiStream]:
    """
    Calls Qt's 'std::unique_ptr<QGrpcBidiStream>
    QGrpcClientBase::bidiStream(QLatin1StringView method, const
    QProtobufMessage &arg, const QGrpcCallOptions &options)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcclientbase.html#bidiStream

    Parameters
    ----------

    method : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    arg : QProtobufMessage
      Passed on as a value: Qt reads the C++ QProtobufMessage, which stays
      Python's own.

    options : QGrpcCallOptions
      Passed on as a value: Qt reads the C++ QGrpcCallOptions, which stays
      Python's own.

    Returns
    -------

    Optional[QGrpcBidiStream]
      The object Qt gave out of its std::unique_ptr<QGrpcBidiStream>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QGrpcBidiStream>
    #      QGrpcClientBase::bidiStream(QLatin1StringView method, const
    #      QProtobufMessage &arg, const QGrpcCallOptions &options)
    address = self.uglySide.call(
        'ritual_ZN15QGrpcClientBase10bidiStreamE13QLatin1StringRK16QProtobu'
        'fMessageRK16QGrpcCallOptions',
        self._valueOf(method), self._valueOf(arg), self._valueOf(options),
    )
    from . import QGrpcBidiStream
    return QGrpcBidiStream._cuteTaken(address)

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QGrpcClientBasePrivate *QGrpcClientBase::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcclientbase.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QGrpcClientBasePrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QGrpcClientBasePrivate *QGrpcClientBase::d_func()
    return self.uglySide.call('ritual_ZN15QGrpcClientBase6d_funcEv')

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QGrpcClientBase::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcclientbase.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGrpcClientBase::event(QEvent *event)
    ritual = 'ritual_ZN15QGrpcClientBase5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QGrpcClientBase5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))
