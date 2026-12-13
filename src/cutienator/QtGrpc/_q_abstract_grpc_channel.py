"""
QAbstractGrpcChannel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qabstractgrpcchannel.h, Qt 6.12.0. Changes made here are lost,
#  save '__init__', '__doc__', written by hand on 2026-12-12 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtProtobuf import QAbstractProtobufSerializer
  from . import QGrpcChannelOptions, QGrpcInterceptorChain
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
  Python can call so far, 4 names in all: 'serializer', 'channelOptions',
  'setChannelOptions', 'interceptorChain'. None can be made from Python: one
  comes out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractGrpcChannel::~QAbstractGrpcChannel()': the destructor:
    Python never removes a C++ QAbstractGrpcChannel.
  - Qt's 'void QAbstractGrpcChannel::setChannelOptions(QGrpcChannelOptions
    &&options)': takes a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  17 of the 23 functions Qt declares: 7 not a gap; 6 forbidden; 4 the class
  is abstract, so C++ cannot make one, and the Cute++ class does not fill in
  every function it leaves open.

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
    docstring says why: Qt declares four of the five abstract methods of
    the class private, and a gRPC channel written in Python was given up
    on 2026-12-08 (his decision, Qt's public API alone). So no class of a
    program can write 'serializer', 'call', 'serverStream', 'clientStream'
    or 'bidiStream' anew ('__virtual_left_out__'); a channel Qt made, as a
    QGrpcHttp2Channel, is used through this class all the same.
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
      abstract, as said under the last of these.
    - Qt's 'QAbstractGrpcChannel::QAbstractGrpcChannel(const
      QGrpcChannelOptions &options)': the class is abstract, as said under
      the last of these.
    - Qt's 'QAbstractGrpcChannel::QAbstractGrpcChannel(QGrpcInterceptorChain
      interceptorChain)': the class is abstract, as said under the last of
      these.
    - Qt's 'QAbstractGrpcChannel::QAbstractGrpcChannel(const
      QGrpcChannelOptions &options, QGrpcInterceptorChain interceptorChain)':

    the class is abstract, so C++ makes no QAbstractGrpcChannel itself, only
    one of a class filling in its five abstract methods, and there is no
    Cute++ class that does. Looked at by hand on 2026-12-12: four of them,
    'call', 'serverStream', 'clientStream' and 'bidiStream', each taking
    'QGrpcOperationContext *' and 'QByteArray &&', Qt declares private
    (qtgrpc/src/grpc/qabstractgrpcchannel.h), and on 2026-12-08 he gave up
    a gRPC channel written in Python with them (Qt's public API alone; see
    bin/dev_tooling/by_hand.txt): their hand rituals were taken out, and
    CuteClassExpert writes no override of a function Qt declares private.
    The fifth, the public 'serializer', alone makes no channel.

    A Cute++ class may fill in a function Qt declares private in a public
    header where Qt's own public classes rely on it being filled in (the
    ruling of 2026-12-12), and these four are such, as QGrpcHttp2Channel
    (qgrpchttp2channel.h) fills them in; so what keeps them out is his
    decision of 2026-12-08 alone. The road, on his word to bring the
    channel written in Python back: a hand Cute++ class
    'CuteQAbstractGrpcChannel' overriding all five, each asking the Python
    function a class of the program wrote, the message handed to Python as
    a QByteArray it reads (Qt's own stays Qt's), the serializer given back
    as a std::shared_ptr Python holds; these four constructors on it, the
    protected constructors of Qt being reached from the Cute++ class alone;
    and '__virtual_functions__' in the place of '__virtual_left_out__'. A
    QGrpcHttp2Channel, Qt's own channel, needs none of it.
    """
    raise NotImplementedError(
        "'QAbstractGrpcChannel.__init__' has no cute function yet. Qt's "
        "QAbstractGrpcChannel is abstract, and four of its five abstract "
        "methods, 'call', 'serverStream', 'clientStream' and "
        "'bidiStream', Qt declares private: a gRPC channel written in "
        "Python was given up on 2026-12-08 (Qt's public API alone), so no "
        "Cute++ class fills them in, and C++ makes no channel of this "
        "class. Use a channel Qt makes, as QGrpcHttp2Channel.")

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
