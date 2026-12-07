"""
QAbstractGrpcChannel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qabstractgrpcchannel.h, Qt 6.12.0. Changes made here are lost,
#  save 'bidiStream', 'call', 'clientStream', 'serverStream', written by
#  hand on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtProtobuf import QAbstractProtobufSerializer
  from . import QAbstractGrpcChannelPrivate, QGrpcChannelOptions
  from . import QGrpcInterceptorChain
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGrpcChannelOptions = WAIT['QGrpcChannelOptions']


class QAbstractGrpcChannel(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractGrpcChannel: a plain Python object standing
  in front of one C++ QAbstractGrpcChannel.

  What exists
  -----------

  Every function of Qt's QAbstractGrpcChannel that has a ritual and that
  Python can call so far, 9 names in all: 'serializer', 'channelOptions',
  'setChannelOptions', 'interceptorChain', 'd_func', 'bidiStream', 'call',
  'clientStream', 'serverStream'. None can be made from Python: one comes
  out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractGrpcChannel::~QAbstractGrpcChannel()': the destructor:
    Python never removes a C++ QAbstractGrpcChannel.
  - Qt's 'void QAbstractGrpcChannel::setChannelOptions(QGrpcChannelOptions
    &&options)': takes a type Python has no way to hand over yet.
  - Qt's 'const QAbstractGrpcChannelPrivate *QAbstractGrpcChannel::d_func()
    const': takes in Python what 'QAbstractGrpcChannelPrivate
    *QAbstractGrpcChannel::d_func()' takes.

  What has no ritual
  ------------------

  11 of the 23 functions Qt declares: 6 forbidden; 5 the class is abstract,
  so C++ cannot make one, and the Cute++ class does not fill in every
  function it leaves open.

  What to expect
  --------------

  - The C++ QAbstractGrpcChannel is created at the first use, not by
    'QAbstractGrpcChannel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractGrpcChannel.
  - Each name of Qt's QAbstractGrpcChannel that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  - Qt's 'call', 'serverStream', 'clientStream' and 'bidiStream', which
    take the message as 'QByteArray &&', are written by hand:
    'channel.call(context, data)' hands Qt a copy of 'data', which stays
    Python's own and unchanged, where C++ would move it into the channel.
    The context is the one 'QGrpcOperation.context' gives; None is refused.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractGrpcChannel'

  #  The functions Qt calls itself that QAbstractGrpcChannel is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'serializer': (
          'std::shared_ptr<QAbstractProtobufSerializer> '
          'QAbstractGrpcChannel::serializer() const',
      ),
      'call': (
          'void QAbstractGrpcChannel::call(QGrpcOperationContext *, '
          'QByteArray &&)',
      ),
      'serverStream': (
          'void QAbstractGrpcChannel::serverStream(QGrpcOperationContext '
          '*, QByteArray &&)',
      ),
      'clientStream': (
          'void QAbstractGrpcChannel::clientStream(QGrpcOperationContext '
          '*, QByteArray &&)',
      ),
      'bidiStream': (
          'void QAbstractGrpcChannel::bidiStream(QGrpcOperationContext *, '
          'QByteArray &&)',
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def serializer(self) -> Optional[QAbstractProtobufSerializer]:
    """
    Calls Qt's 'std::shared_ptr<QAbstractProtobufSerializer>
    QAbstractGrpcChannel::serializer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractgrpcchannel.html#serializer

    Returns
    -------

    Optional[QAbstractProtobufSerializer]
      The cute object the std::shared_ptr<QAbstractProtobufSerializer> Qt
      gave back points at, which holds a copy of it, so the object lives as
      long as Python holds it; None when it points at none.
    """
    #  std::shared_ptr<QAbstractProtobufSerializer>
    #      QAbstractGrpcChannel::serializer() const
    address = self.uglySide.call(
        'ritual_ZNK20QAbstractGrpcChannel10serializerEv',
    )
    from ..QtProtobuf import QAbstractProtobufSerializer
    return QAbstractProtobufSerializer._cuteShared(
        address,
        'QtGrpc',
        'QAbstractGrpcChannel__ssp_QAbstractProtobufSerializer')

  def channelOptions(self) -> QGrpcChannelOptions:
    """
    Calls Qt's 'const QGrpcChannelOptions
    &QAbstractGrpcChannel::channelOptions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractgrpcchannel.html#channelOptions

    Returns
    -------

    QGrpcChannelOptions
      A new cute QGrpcChannelOptions around the copy Qt gave back. Python
      owns it.
    """
    #  const QGrpcChannelOptions &QAbstractGrpcChannel::channelOptions()
    #      const
    address = self.uglySide.call(
        'ritual_ZNKR20QAbstractGrpcChannel14channelOptionsEv',
    )
    from . import QGrpcChannelOptions
    return QGrpcChannelOptions._cuteOwning(address)

  def interceptorChain(self) -> Optional[QGrpcInterceptorChain]:
    """
    Calls Qt's 'const QGrpcInterceptorChain
    &QAbstractGrpcChannel::interceptorChain() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractgrpcchannel.html#interceptorChain

    Returns
    -------

    Optional[QGrpcInterceptorChain]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  const QGrpcInterceptorChain &QAbstractGrpcChannel::interceptorChain()
    #      const
    address = self.uglySide.call(
        'ritual_ZNKR20QAbstractGrpcChannel16interceptorChainEv',
    )
    from . import QGrpcInterceptorChain
    return QGrpcInterceptorChain._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QGrpcChannelOptions)
  def setChannelOptions(self, options: QGrpcChannelOptions) -> None:
    """
    Calls Qt's 'void QAbstractGrpcChannel::setChannelOptions(const
    QGrpcChannelOptions &options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractgrpcchannel.html#setChannelOptions

    Parameters
    ----------

    options : QGrpcChannelOptions
      Passed on as a value: Qt reads the C++ QGrpcChannelOptions, which stays
      Python's own.
    """
    #  void QAbstractGrpcChannel::setChannelOptions(const QGrpcChannelOptions
    #      &options)
    self.uglySide.call(
        'ritual_ZN20QAbstractGrpcChannel17setChannelOptionsERK19QGrpcChanne'
        'lOptions',
        self._valueOf(options),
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
    - Qt's 'QAbstractGrpcChannel::QAbstractGrpcChannel()': the class is
      abstract, so C++ cannot make one, and the Cute++ class does not fill in
      every function it leaves open.
    - Qt's
      'QAbstractGrpcChannel::QAbstractGrpcChannel(QAbstractGrpcChannelPrivate
      &dd)': the class is abstract, so C++ cannot make one, and the Cute++
      class does not fill in every function it leaves open.
    - Qt's 'QAbstractGrpcChannel::QAbstractGrpcChannel(const
      QGrpcChannelOptions &options)': the class is abstract, so C++ cannot
      make one, and the Cute++ class does not fill in every function it
      leaves open.
    - Qt's 'QAbstractGrpcChannel::QAbstractGrpcChannel(QGrpcInterceptorChain
      interceptorChain)': the class is abstract, so C++ cannot make one, and
      the Cute++ class does not fill in every function it leaves open.
    - Qt's 'QAbstractGrpcChannel::QAbstractGrpcChannel(const
      QGrpcChannelOptions &options, QGrpcInterceptorChain interceptorChain)':
      the class is abstract, so C++ cannot make one, and the Cute++ class
      does not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QAbstractGrpcChannel.__init__' has no cute function yet. Qt's "
        "'QAbstractGrpcChannel::QAbstractGrpcChannel()': the class is "
        "abstract, so C++ cannot make one, and the Cute++ class does not "
        "fill in every function it leaves open. Qt's "
        "'QAbstractGrpcChannel::QAbstractGrpcChannel(QAbstractGrpcChannelPri"
        "vate &dd)': the class is abstract, so C++ cannot make one, and the "
        "Cute++ class does not fill in every function it leaves open. Qt's "
        "'QAbstractGrpcChannel::QAbstractGrpcChannel(const "
        "QGrpcChannelOptions &options)': the class is abstract, so C++ "
        "cannot make one, and the Cute++ class does not fill in every "
        "function it leaves open. Qt's "
        "'QAbstractGrpcChannel::QAbstractGrpcChannel(QGrpcInterceptorChain "
        "interceptorChain)': the class is abstract, so C++ cannot make one, "
        "and the Cute++ class does not fill in every function it leaves "
        "open. Qt's 'QAbstractGrpcChannel::QAbstractGrpcChannel(const "
        "QGrpcChannelOptions &options, QGrpcInterceptorChain "
        "interceptorChain)': the class is abstract, so C++ cannot make one, "
        "and the Cute++ class does not fill in every function it leaves "
        "open.")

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

  def d_func(self) -> Optional[QAbstractGrpcChannelPrivate]:
    """
    Calls Qt's 'QAbstractGrpcChannelPrivate *QAbstractGrpcChannel::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractgrpcchannel.html#d_func

    Returns
    -------

    Optional[QAbstractGrpcChannelPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractGrpcChannelPrivate *QAbstractGrpcChannel::d_func()
    address = self.uglySide.call('ritual_ZN20QAbstractGrpcChannel6d_funcEv')
    from . import QAbstractGrpcChannelPrivate
    return QAbstractGrpcChannelPrivate._cuteAt(address)

  @overload(WAIT['QGrpcOperationContext'], WAIT['QByteArray'])
  def bidiStream(
      self,
      operationContext: QGrpcOperationContext,
      messageData: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QAbstractGrpcChannel::bidiStream(QGrpcOperationContext
    *operationContext, QByteArray &&messageData)'.

    Starts on the channel a stream both ways: the first of many messages out,
    many back, as Qt's clients do. Written by hand: where C++ moves the
    message into the channel, Python hands Qt a copy and keeps its own
    QByteArray as it was.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractgrpcchannel.html#bidiStream

    Parameters
    ----------

    operationContext : QGrpcOperationContext
      Passed on as the address of its C++ object: the context of the
      operation started, as 'QGrpcOperation.context' gives it. None is
      refused: Qt's channels read the context at once.

    messageData : QByteArray
      The message, as the serializer of the channel wrote it. Qt is handed
      a copy; the C++ QByteArray stays Python's own, unchanged.
    """
    #  void QAbstractGrpcChannel::bidiStream(QGrpcOperationContext
    #      *operationContext, QByteArray &&messageData)
    self.uglySide.call(
        'ritual_cute_grpc_channel_bidi_stream',
        self._addressOf(operationContext), self._valueOf(messageData),
    )

  @overload(WAIT['QGrpcOperationContext'], WAIT['QByteArray'])
  def call(
      self,
      operationContext: QGrpcOperationContext,
      messageData: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QAbstractGrpcChannel::call(QGrpcOperationContext
    *operationContext, QByteArray &&messageData)'.

    Starts on the channel a unary call: one message out, one answer back, as
    Qt's clients do. Written by hand: where C++ moves the message into the
    channel, Python hands Qt a copy and keeps its own QByteArray as it was.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractgrpcchannel.html#call

    Parameters
    ----------

    operationContext : QGrpcOperationContext
      Passed on as the address of its C++ object: the context of the
      operation started, as 'QGrpcOperation.context' gives it. None is
      refused: Qt's channels read the context at once.

    messageData : QByteArray
      The message, as the serializer of the channel wrote it. Qt is handed
      a copy; the C++ QByteArray stays Python's own, unchanged.
    """
    #  void QAbstractGrpcChannel::call(QGrpcOperationContext
    #      *operationContext, QByteArray &&messageData)
    self.uglySide.call(
        'ritual_cute_grpc_channel_call',
        self._addressOf(operationContext), self._valueOf(messageData),
    )

  @overload(WAIT['QGrpcOperationContext'], WAIT['QByteArray'])
  def clientStream(
      self,
      operationContext: QGrpcOperationContext,
      messageData: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QAbstractGrpcChannel::clientStream(QGrpcOperationContext
    *operationContext, QByteArray &&messageData)'.

    Starts on the channel a stream from the client: the first of many
    messages out, one answer back, as Qt's clients do. Written by hand: where
    C++ moves the message into the channel, Python hands Qt a copy and keeps
    its own QByteArray as it was.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractgrpcchannel.html#clientStream

    Parameters
    ----------

    operationContext : QGrpcOperationContext
      Passed on as the address of its C++ object: the context of the
      operation started, as 'QGrpcOperation.context' gives it. None is
      refused: Qt's channels read the context at once.

    messageData : QByteArray
      The message, as the serializer of the channel wrote it. Qt is handed
      a copy; the C++ QByteArray stays Python's own, unchanged.
    """
    #  void QAbstractGrpcChannel::clientStream(QGrpcOperationContext
    #      *operationContext, QByteArray &&messageData)
    self.uglySide.call(
        'ritual_cute_grpc_channel_client_stream',
        self._addressOf(operationContext), self._valueOf(messageData),
    )

  @overload(WAIT['QGrpcOperationContext'], WAIT['QByteArray'])
  def serverStream(
      self,
      operationContext: QGrpcOperationContext,
      messageData: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QAbstractGrpcChannel::serverStream(QGrpcOperationContext
    *operationContext, QByteArray &&messageData)'.

    Starts on the channel a stream from the server: one message out, many
    back, as Qt's clients do. Written by hand: where C++ moves the message
    into the channel, Python hands Qt a copy and keeps its own QByteArray as
    it was.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractgrpcchannel.html#serverStream

    Parameters
    ----------

    operationContext : QGrpcOperationContext
      Passed on as the address of its C++ object: the context of the
      operation started, as 'QGrpcOperation.context' gives it. None is
      refused: Qt's channels read the context at once.

    messageData : QByteArray
      The message, as the serializer of the channel wrote it. Qt is handed
      a copy; the C++ QByteArray stays Python's own, unchanged.
    """
    #  void QAbstractGrpcChannel::serverStream(QGrpcOperationContext
    #      *operationContext, QByteArray &&messageData)
    self.uglySide.call(
        'ritual_cute_grpc_channel_server_stream',
        self._addressOf(operationContext), self._valueOf(messageData),
    )
