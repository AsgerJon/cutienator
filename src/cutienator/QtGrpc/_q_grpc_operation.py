"""
QGrpcOperation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcoperation.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QMultiHash, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QEvent, QLatin1String, QMetaObject
  from ..QtCore import QMetaType
  from ..QtProtobuf import QProtobufMessage
  from . import QGrpcOperationContext, QGrpcOperationPrivate, QGrpcStatus
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QEvent = WAIT['QEvent']
  QGrpcStatus = WAIT['QGrpcStatus']
  QProtobufMessage = WAIT['QProtobufMessage']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGrpcOperation(QObject):
  """
  The cute side of Qt's QGrpcOperation: a plain Python object standing in
  front of one C++ QGrpcOperation.

  It is built on the cute 'QObject', as Qt's QGrpcOperation is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGrpcOperation that has a ritual and that Python can
  call so far, 17 names in all: 'metaObject', 'tr', 'read', 'metadata',
  'serverInitialMetadata', 'serverTrailingMetadata', 'method', 'isFinished',
  'responseMetaType', 'finished', 'serverInitialMetadataReceived', 'cancel',
  'context', 'writeMessage', 'writesDone', 'd_func', 'event'. It can be made
  from Python, in 1 way, written by hand; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QGrpcOperation::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QGrpcOperation::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QGrpcOperation::~QGrpcOperation()': the destructor: Python never
    removes a C++ QGrpcOperation.
  - Qt's 'QGrpcOperationContext &QGrpcOperation::context()': takes in Python
    what 'const QGrpcOperationContext &QGrpcOperation::context() const'
    takes.
  - Qt's 'const QGrpcOperationPrivate *QGrpcOperation::d_func() const': takes
    in Python what 'QGrpcOperationPrivate *QGrpcOperation::d_func()' takes.

  What has no ritual
  ------------------

  11 of the 34 functions Qt declares: 8 forbidden; 2 not a gap; 1 a template.

  What to expect
  --------------

  - The C++ QGrpcOperation is created at the first use, not by
    'QGrpcOperation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcOperation.
  - Qt tells when it has removed the C++ QGrpcOperation. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's constructor, which takes the channel as
    'std::weak_ptr<QAbstractGrpcChannel> &&', is written by hand:
    'QGrpcOperation(descriptor, options, channel)' takes the cute channel
    itself (or None) and hands Qt a new weak pointer made of the shared
    pointer the channel holds, which stays as it was. Qt keeps the channel
    by that weak pointer only, as in C++.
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
    Calls Qt's 'QString QGrpcOperation::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#tr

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
    #  QString QGrpcOperation::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZN14QGrpcOperation2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcOperation'
  #  The signals Qt declares in QGrpcOperation, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('finished', 'serverInitialMetadataReceived')

  #  A C++ QGrpcOperation Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGrpcOperation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QGrpcOperation::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QGrpcOperation::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QGrpcOperation10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QProtobufMessage)
  @overload(NoneType)
  def read(self, message: Optional[QProtobufMessage]) -> bool:
    """
    Calls Qt's 'bool QGrpcOperation::read(QProtobufMessage *message) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#read

    Parameters
    ----------

    message : Optional[QProtobufMessage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGrpcOperation::read(QProtobufMessage *message) const
    return self.uglySide.call(
        'ritual_ZNK14QGrpcOperation4readEP16QProtobufMessage',
        self._addressOf(message),
    )

  def metadata(self) -> QHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'const QHash<QByteArray, QByteArray>
    &QGrpcOperation::metadata() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#metadata

    Returns
    -------

    QHash[QByteArray, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  const QHash<QByteArray, QByteArray> &QGrpcOperation::metadata() const
    address = self.uglySide.call('ritual_ZNKR14QGrpcOperation8metadataEv')
    from ..QtCore import QByteArray
    return QHash[QByteArray, QByteArray]._cuteOwning(address)

  def serverInitialMetadata(self) -> QMultiHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'const QMultiHash<QByteArray, QByteArray>
    &QGrpcOperation::serverInitialMetadata() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperation.html#serverInitialMetadata

    Returns
    -------

    QMultiHash[QByteArray, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  const QMultiHash<QByteArray, QByteArray>
    #      &QGrpcOperation::serverInitialMetadata() const
    address = self.uglySide.call(
        'ritual_ZNKR14QGrpcOperation21serverInitialMetadataEv',
    )
    from ..QtCore import QByteArray
    return QMultiHash[QByteArray, QByteArray]._cuteOwning(address)

  def serverTrailingMetadata(self) -> QMultiHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'const QMultiHash<QByteArray, QByteArray>
    &QGrpcOperation::serverTrailingMetadata() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperation.html#serverTrailingMetadata

    Returns
    -------

    QMultiHash[QByteArray, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  const QMultiHash<QByteArray, QByteArray>
    #      &QGrpcOperation::serverTrailingMetadata() const
    address = self.uglySide.call(
        'ritual_ZNKR14QGrpcOperation22serverTrailingMetadataEv',
    )
    from ..QtCore import QByteArray
    return QMultiHash[QByteArray, QByteArray]._cuteOwning(address)

  def method(self) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QGrpcOperation::method() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#method

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1StringView QGrpcOperation::method() const
    address = self.uglySide.call('ritual_ZNK14QGrpcOperation6methodEv')
    from ..QtCore import QLatin1String
    return QLatin1String._cuteOwning(address)

  def isFinished(self) -> bool:
    """
    Calls Qt's 'bool QGrpcOperation::isFinished() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#isFinished
    """
    #  bool QGrpcOperation::isFinished() const
    return self.uglySide.call('ritual_ZNK14QGrpcOperation10isFinishedEv')

  def responseMetaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QGrpcOperation::responseMetaType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperation.html#responseMetaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QGrpcOperation::responseMetaType() const
    address = self.uglySide.call(
        'ritual_ZNK14QGrpcOperation16responseMetaTypeEv',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  def context(self) -> Optional[QGrpcOperationContext]:
    """
    Calls Qt's 'const QGrpcOperationContext &QGrpcOperation::context()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#context

    Returns
    -------

    Optional[QGrpcOperationContext]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  const QGrpcOperationContext &QGrpcOperation::context() const
    address = self.uglySide.call('ritual_ZNKR14QGrpcOperation7contextEv')
    from . import QGrpcOperationContext
    return QGrpcOperationContext._cuteAt(address)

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

  @overload(
      WAIT['QtGrpc.RpcDescriptor'], WAIT['QGrpcCallOptions'],
      WAIT['QAbstractGrpcChannel'],
  )
  @overload(
      WAIT['QtGrpc.RpcDescriptor'], WAIT['QGrpcCallOptions'], NoneType,
  )
  def __init__(
      self,
      descriptor: QtGrpc.RpcDescriptor,
      options: QGrpcCallOptions,
      channel: Optional[QAbstractGrpcChannel],
  ) -> None:
    """
    Calls Qt's 'QGrpcOperation::QGrpcOperation(QtGrpc::RpcDescriptor
    descriptor, const QGrpcCallOptions &options,
    std::weak_ptr<QAbstractGrpcChannel> &&channel)', at once, as for every
    QObject. Written by hand: where C++ moves a weak pointer to the channel
    in, Python hands Qt a new one, made of the shared pointer the cute
    channel holds, and the channel stays as it was.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperation.html#QGrpcOperation

    Parameters
    ----------

    descriptor : QtGrpc.RpcDescriptor
      Passed on as a value: Qt reads the C++ QtGrpc::RpcDescriptor, which
      stays Python's own.

    options : QGrpcCallOptions
      Passed on as a value: Qt reads the C++ QGrpcCallOptions, which stays
      Python's own.

    channel : Optional[QAbstractGrpcChannel]
      Qt keeps a weak pointer to it: it does not keep the channel alive,
      so the operation finds it gone once Python lets go of a channel it
      owned. The weak pointer is made of the shared pointer the cute
      channel holds, under any of the tags naming a
      'std::shared_ptr<QAbstractGrpcChannel>' (as 'QGrpcClientBase.channel'
      gives it), or, for a channel Python owned alone, a first one, which
      takes the channel over (see 'CuteMixin._sharedOf'). None is passed on
      as an empty weak pointer: Qt then finishes the operation at once, as
      invalid, 'Channel is not available'.

    Raises
    ------

    TypeError
      The channel is held by Qt or another object, and holds no shared
      pointer Python can make the weak one of.
    """
    #  QGrpcOperation::QGrpcOperation(QtGrpc::RpcDescriptor descriptor,
    #      const QGrpcCallOptions &options,
    #      std::weak_ptr<QAbstractGrpcChannel> &&channel)
    held = None
    if channel is not None:
      holds = channel.__smart_holds__ or dict()
      for tag in holds:
        if tag.endswith('__ssp_QAbstractGrpcChannel'):
          held = holds[tag]
          break
      else:
        held = self._sharedOf(
            channel, 'QtGrpc', 'QGrpcClientBase__ssp_QAbstractGrpcChannel')
    self._noteCreation(QGrpcOperation, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_cute_grpc_operation_new',
        self._valueOf(descriptor), self._valueOf(options), held,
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

  @overload(QGrpcStatus)
  def finished(self, status: QGrpcStatus) -> None:
    """
    Calls Qt's 'void QGrpcOperation::finished(const QGrpcStatus &status)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#finished

    Parameters
    ----------

    status : QGrpcStatus
      Passed on as a value: Qt reads the C++ QGrpcStatus, which stays
      Python's own.
    """
    #  void QGrpcOperation::finished(const QGrpcStatus &status)
    self.uglySide.call(
        'ritual_ZN14QGrpcOperation8finishedERK11QGrpcStatus',
        self._valueOf(status),
    )

  @overload(QMultiHash[QByteArray, QByteArray])
  def serverInitialMetadataReceived(
      self,
      metadata: QMultiHash[QByteArray, QByteArray],
  ) -> None:
    """
    Calls Qt's 'void QGrpcOperation::serverInitialMetadataReceived(const
    QMultiHash<QByteArray, QByteArray> &metadata)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperation.html#serverInitialMetadataReceived

    Parameters
    ----------

    metadata : QMultiHash[QByteArray, QByteArray]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QGrpcOperation::serverInitialMetadataReceived(const
    #      QMultiHash<QByteArray, QByteArray> &metadata)
    self.uglySide.call(
        'ritual_ZN14QGrpcOperation29serverInitialMetadataReceivedERK10QMult'
        'iHashI10QByteArrayS1_E',
        self._valueOf(metadata),
    )

  def cancel(self) -> None:
    """
    Calls Qt's 'void QGrpcOperation::cancel()'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#cancel
    """
    #  void QGrpcOperation::cancel()
    self.uglySide.call('ritual_ZN14QGrpcOperation6cancelEv')

  @overload(QProtobufMessage)
  def writeMessage(self, message: QProtobufMessage) -> None:
    """
    Calls Qt's 'void QGrpcOperation::writeMessage(const QProtobufMessage
    &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#writeMessage

    Parameters
    ----------

    message : QProtobufMessage
      Passed on as a value: Qt reads the C++ QProtobufMessage, which stays
      Python's own.
    """
    #  void QGrpcOperation::writeMessage(const QProtobufMessage &message)
    self.uglySide.call(
        'ritual_ZN14QGrpcOperation12writeMessageERK16QProtobufMessage',
        self._valueOf(message),
    )

  def writesDone(self) -> None:
    """
    Calls Qt's 'void QGrpcOperation::writesDone()'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#writesDone
    """
    #  void QGrpcOperation::writesDone()
    self.uglySide.call('ritual_ZN14QGrpcOperation10writesDoneEv')

  def d_func(self) -> Optional[QGrpcOperationPrivate]:
    """
    Calls Qt's 'QGrpcOperationPrivate *QGrpcOperation::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#d_func

    Returns
    -------

    Optional[QGrpcOperationPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGrpcOperationPrivate *QGrpcOperation::d_func()
    address = self.uglySide.call('ritual_ZN14QGrpcOperation6d_funcEv')
    from . import QGrpcOperationPrivate
    return QGrpcOperationPrivate._cuteAt(address)

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QGrpcOperation::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperation.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGrpcOperation::event(QEvent *event)
    ritual = 'ritual_ZN14QGrpcOperation5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QGrpcOperation5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))
