"""
QGrpcOperationContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcoperationcontext.h, Qt 6.12.0. Changes made here are lost,
#  save 'serializer', 'setServerInitialMetadata',
#  'setServerTrailingMetadata', written by hand on 2026-12-06 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING
from worktoy.core.sentinels import THIS

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QMultiHash, QObject
from . import QtGrpc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QEvent, QLatin1String, QMetaObject
  from ..QtCore import QMetaType
  from ..QtProtobuf import QAbstractProtobufSerializer
  from . import QGrpcCallOptions, QGrpcOperation, QGrpcStatus
else:
  QAbstractProtobufSerializer = WAIT['QAbstractProtobufSerializer']
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QEvent = WAIT['QEvent']
  QGrpcCallOptions = WAIT['QGrpcCallOptions']
  QGrpcOperation = WAIT['QGrpcOperation']
  QGrpcStatus = WAIT['QGrpcStatus']
  QMetaType = WAIT['QMetaType']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGrpcOperationContext(QObject):
  """
  The cute side of Qt's QGrpcOperationContext: a plain Python object standing
  in front of one C++ QGrpcOperationContext.

  It is built on the cute 'QObject', as Qt's QGrpcOperationContext is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGrpcOperationContext that has a ritual and that
  Python can call so far, 25 names in all: 'metaObject', 'tr', 'method',
  'service', 'descriptor', 'callOptions', 'serverMetadata',
  'setServerMetadata', 'serverInitialMetadata', 'serverTrailingMetadata',
  'responseMetaType', 'setResponseMetaType', 'operationId', 'finished',
  'messageReceived', 'cancelRequested', 'writeMessageRequested',
  'writesDoneRequested', 'serverInitialMetadataReceived', 'd_func',
  'operation', 'event', 'serializer', 'setServerInitialMetadata',
  'setServerTrailingMetadata'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QGrpcOperationContext::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QGrpcOperationContext::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QGrpcOperationContext::~QGrpcOperationContext()': the destructor:
    Python never removes a C++ QGrpcOperationContext.
  - Qt's 'void QGrpcOperationContext::setServerMetadata(QHash<QByteArray,
    QByteArray> &&metadata)': takes a type Python has no way to hand over
    yet.
  - Qt's 'const QGrpcOperationContextPrivate *QGrpcOperationContext::d_func()
    const': takes in Python what 'QGrpcOperationContextPrivate
    *QGrpcOperationContext::d_func()' takes.
  - Qt's 'QGrpcOperation &QGrpcOperationContext::operation()': takes in
    Python what 'const QGrpcOperation &QGrpcOperationContext::operation()
    const' takes.

  What has no ritual
  ------------------

  11 of the 43 functions Qt declares: 9 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QGrpcOperationContext is created at the first use, not by
    'QGrpcOperationContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcOperationContext.
  - Qt tells when it has removed the C++ QGrpcOperationContext. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's 'serializer', 'setServerInitialMetadata' and
    'setServerTrailingMetadata' are written by hand. 'serializer()' gives
    the cute serializer itself, the one the channel has, for Qt's
    'std::shared_ptr<const QAbstractProtobufSerializer>' (Python has no
    const). 'setServerInitialMetadata(metadata)' and
    'setServerTrailingMetadata(metadata)', with a QMultiHash[QByteArray,
    QByteArray] or a list of pairs of QByteArray, hand Qt a copy of the
    map, which stays Python's own and unchanged, where C++ would move it
    into the context.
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
    Calls Qt's 'QString QGrpcOperationContext::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperationcontext.html#tr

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
    #  QString QGrpcOperationContext::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZN21QGrpcOperationContext2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcOperationContext'
  #  The signals Qt declares in QGrpcOperationContext, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'finished', 'messageReceived', 'cancelRequested',
      'writeMessageRequested', 'writesDoneRequested',
      'serverInitialMetadataReceived',
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QGrpcOperationContext::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QGrpcOperationContext::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QGrpcOperationContext10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def method(self) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QGrpcOperationContext::method() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperationcontext.html#method

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1StringView QGrpcOperationContext::method() const
    address = self.uglySide.call(
        'ritual_ZNK21QGrpcOperationContext6methodEv',
    )
    from ..QtCore import QLatin1String
    return QLatin1String._cuteOwning(address)

  def service(self) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QGrpcOperationContext::service() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperationcontext.html#service

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1StringView QGrpcOperationContext::service() const
    address = self.uglySide.call(
        'ritual_ZNK21QGrpcOperationContext7serviceEv',
    )
    from ..QtCore import QLatin1String
    return QLatin1String._cuteOwning(address)

  def descriptor(self) -> QtGrpc.RpcDescriptor:
    """
    Calls Qt's 'QtGrpc::RpcDescriptor QGrpcOperationContext::descriptor()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#descriptor

    Returns
    -------

    QtGrpc.RpcDescriptor
      A new cute QtGrpc::RpcDescriptor around the copy Qt gave back. Python
      owns it.
    """
    #  QtGrpc::RpcDescriptor QGrpcOperationContext::descriptor() const
    address = self.uglySide.call(
        'ritual_ZNK21QGrpcOperationContext10descriptorEv',
    )
    return QtGrpc.RpcDescriptor._cuteOwning(address)

  def callOptions(self) -> QGrpcCallOptions:
    """
    Calls Qt's 'const QGrpcCallOptions &QGrpcOperationContext::callOptions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#callOptions

    Returns
    -------

    QGrpcCallOptions
      A new cute QGrpcCallOptions around the copy Qt gave back. Python owns
      it.
    """
    #  const QGrpcCallOptions &QGrpcOperationContext::callOptions() const
    address = self.uglySide.call(
        'ritual_ZNKR21QGrpcOperationContext11callOptionsEv',
    )
    from . import QGrpcCallOptions
    return QGrpcCallOptions._cuteOwning(address)

  def serverMetadata(self) -> QHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'const QHash<QByteArray, QByteArray>
    &QGrpcOperationContext::serverMetadata() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#serverMetadata

    Returns
    -------

    QHash[QByteArray, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  const QHash<QByteArray, QByteArray>
    #      &QGrpcOperationContext::serverMetadata() const
    address = self.uglySide.call(
        'ritual_ZNKR21QGrpcOperationContext14serverMetadataEv',
    )
    from ..QtCore import QByteArray
    return QHash[QByteArray, QByteArray]._cuteOwning(address)

  def serverInitialMetadata(self) -> QMultiHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'const QMultiHash<QByteArray, QByteArray>
    &QGrpcOperationContext::serverInitialMetadata() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#serverInitialMetadata

    Returns
    -------

    QMultiHash[QByteArray, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  const QMultiHash<QByteArray, QByteArray>
    #      &QGrpcOperationContext::serverInitialMetadata() const
    address = self.uglySide.call(
        'ritual_ZNKR21QGrpcOperationContext21serverInitialMetadataEv',
    )
    from ..QtCore import QByteArray
    return QMultiHash[QByteArray, QByteArray]._cuteOwning(address)

  def serverTrailingMetadata(self) -> QMultiHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'const QMultiHash<QByteArray, QByteArray>
    &QGrpcOperationContext::serverTrailingMetadata() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#serverTrailingMetadata

    Returns
    -------

    QMultiHash[QByteArray, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  const QMultiHash<QByteArray, QByteArray>
    #      &QGrpcOperationContext::serverTrailingMetadata() const
    address = self.uglySide.call(
        'ritual_ZNKR21QGrpcOperationContext22serverTrailingMetadataEv',
    )
    from ..QtCore import QByteArray
    return QMultiHash[QByteArray, QByteArray]._cuteOwning(address)

  def responseMetaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QGrpcOperationContext::responseMetaType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#responseMetaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QGrpcOperationContext::responseMetaType() const
    address = self.uglySide.call(
        'ritual_ZNK21QGrpcOperationContext16responseMetaTypeEv',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  def operationId(self) -> int:
    """
    Calls Qt's 'quint64 QGrpcOperationContext::operationId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#operationId
    """
    #  quint64 QGrpcOperationContext::operationId() const
    return self.uglySide.call(
        'ritual_ZNK21QGrpcOperationContext11operationIdEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QHash[QByteArray, QByteArray])
  def setServerMetadata(
      self,
      metadata: QHash[QByteArray, QByteArray],
  ) -> None:
    """
    Calls Qt's 'void QGrpcOperationContext::setServerMetadata(const
    QHash<QByteArray, QByteArray> &metadata)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#setServerMetadata

    Parameters
    ----------

    metadata : QHash[QByteArray, QByteArray]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QGrpcOperationContext::setServerMetadata(const QHash<QByteArray,
    #      QByteArray> &metadata)
    self.uglySide.call(
        'ritual_ZN21QGrpcOperationContext17setServerMetadataERK5QHashI10QBy'
        'teArrayS1_E',
        self._valueOf(metadata),
    )

  @overload(QMetaType)
  def setResponseMetaType(self, metaType: QMetaType) -> None:
    """
    Calls Qt's 'void QGrpcOperationContext::setResponseMetaType(QMetaType
    metaType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#setResponseMetaType

    Parameters
    ----------

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QGrpcOperationContext::setResponseMetaType(QMetaType metaType)
    self.uglySide.call(
        'ritual_ZN21QGrpcOperationContext19setResponseMetaTypeE9QMetaType',
        self._valueOf(metaType),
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
    Calls Qt's 'void QGrpcOperationContext::finished(const QGrpcStatus
    &status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#finished

    Parameters
    ----------

    status : QGrpcStatus
      Passed on as a value: Qt reads the C++ QGrpcStatus, which stays
      Python's own.
    """
    #  void QGrpcOperationContext::finished(const QGrpcStatus &status)
    self.uglySide.call(
        'ritual_ZN21QGrpcOperationContext8finishedERK11QGrpcStatus',
        self._valueOf(status),
    )

  @overload(QByteArray)
  def messageReceived(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QGrpcOperationContext::messageReceived(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#messageReceived

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QGrpcOperationContext::messageReceived(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN21QGrpcOperationContext15messageReceivedERK10QByteArray',
        self._valueOf(data),
    )

  def cancelRequested(self) -> None:
    """
    Calls Qt's 'void QGrpcOperationContext::cancelRequested()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#cancelRequested
    """
    #  void QGrpcOperationContext::cancelRequested()
    self.uglySide.call('ritual_ZN21QGrpcOperationContext15cancelRequestedEv')

  @overload(QByteArray)
  def writeMessageRequested(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QGrpcOperationContext::writeMessageRequested(const
    QByteArray &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#writeMessageRequested

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QGrpcOperationContext::writeMessageRequested(const QByteArray
    #      &data)
    self.uglySide.call(
        'ritual_ZN21QGrpcOperationContext21writeMessageRequestedERK10QByteA'
        'rray',
        self._valueOf(data),
    )

  def writesDoneRequested(self) -> None:
    """
    Calls Qt's 'void QGrpcOperationContext::writesDoneRequested()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#writesDoneRequested
    """
    #  void QGrpcOperationContext::writesDoneRequested()
    self.uglySide.call(
        'ritual_ZN21QGrpcOperationContext19writesDoneRequestedEv',
    )

  @overload(QMultiHash[QByteArray, QByteArray])
  def serverInitialMetadataReceived(
      self,
      metadata: QMultiHash[QByteArray, QByteArray],
  ) -> None:
    """
    Calls Qt's 'void
    QGrpcOperationContext::serverInitialMetadataReceived(const
    QMultiHash<QByteArray, QByteArray> &metadata, QPrivateSignal a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html

    Parameters
    ----------

    metadata : QMultiHash[QByteArray, QByteArray]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QGrpcOperationContext::serverInitialMetadataReceived(const
    #      QMultiHash<QByteArray, QByteArray> &metadata, QPrivateSignal a1)
    self.uglySide.call(
        'ritual_ZN21QGrpcOperationContext29serverInitialMetadataReceivedERK'
        '10QMultiHashI10QByteArrayS1_ENS_14QPrivateSignalE',
        self._valueOf(metadata),
    )

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QGrpcOperationContext::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperationcontext.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGrpcOperationContext::event(QEvent *event)
    return self.uglySide.call(
        'ritual_ZN21QGrpcOperationContext5eventEP6QEvent',
        self._addressOf(event),
    )

  def serializer(self) -> Optional[QAbstractProtobufSerializer]:
    """
    Calls Qt's 'std::shared_ptr<const QAbstractProtobufSerializer>
    QGrpcOperationContext::serializer() const'. Written by hand: the
    serializer of the channel the operation runs on, the very object
    'QAbstractGrpcChannel.serializer' gives. Python has no const, so the
    cute object is the serializer itself.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#serializer

    Returns
    -------

    Optional[QAbstractProtobufSerializer]
      The cute object the std::shared_ptr Qt gave back points at, which
      holds a copy of it, so the object lives as long as Python holds it;
      None when it points at none, as for an operation started with no
      channel.
    """
    #  std::shared_ptr<const QAbstractProtobufSerializer>
    #      QGrpcOperationContext::serializer() const
    address = self.uglySide.call('ritual_cute_operation_context_serializer')
    from ..QtProtobuf import QAbstractProtobufSerializer
    return QAbstractProtobufSerializer._cuteShared(
        address,
        'QtGrpc',
        'QGrpcOperationContext__ssp_QAbstractProtobufSerializer')

  @overload(QMultiHash[QByteArray, QByteArray])
  def setServerInitialMetadata(
      self,
      metadata: QMultiHash[QByteArray, QByteArray],
  ) -> None:
    """
    Calls Qt's 'void
    QGrpcOperationContext::setServerInitialMetadata(QMultiHash<QByteArray,
    QByteArray> &&metadata)'. Written by hand: where C++ moves the map into
    the context, Python hands Qt a copy and keeps its own map as it was.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html

    Parameters
    ----------

    metadata : QMultiHash[QByteArray, QByteArray]
      Passed on as a map of Qt, of which Qt is handed a copy: the C++ map
      stays Python's own, unchanged. A list or a tuple of pairs (key,
      value) of QByteArray is made into one first, and refused when a key
      or a value does not fit.
    """
    #  void QGrpcOperationContext::setServerInitialMetadata(
    #      QMultiHash<QByteArray, QByteArray> &&metadata)
    self.uglySide.call(
        'ritual_cute_operation_context_set_server_initial_metadata',
        self._valueOf(metadata),
    )

  @overload(QMultiHash[QByteArray, QByteArray])
  def setServerTrailingMetadata(
      self,
      metadata: QMultiHash[QByteArray, QByteArray],
  ) -> None:
    """
    Calls Qt's 'void
    QGrpcOperationContext::setServerTrailingMetadata(QMultiHash<QByteArray,
    QByteArray> &&metadata)'. Written by hand: where C++ moves the map into
    the context, Python hands Qt a copy and keeps its own map as it was.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html

    Parameters
    ----------

    metadata : QMultiHash[QByteArray, QByteArray]
      Passed on as a map of Qt, of which Qt is handed a copy: the C++ map
      stays Python's own, unchanged. A list or a tuple of pairs (key,
      value) of QByteArray is made into one first, and refused when a key
      or a value does not fit.
    """
    #  void QGrpcOperationContext::setServerTrailingMetadata(
    #      QMultiHash<QByteArray, QByteArray> &&metadata)
    self.uglySide.call(
        'ritual_cute_operation_context_set_server_trailing_metadata',
        self._valueOf(metadata),
    )
