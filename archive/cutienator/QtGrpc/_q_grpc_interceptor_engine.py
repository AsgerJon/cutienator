"""
QGrpcInterceptorEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/6.12.0/QtGrpc/private/qgrpcinterceptorengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGrpcInterceptorEngine to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMultiHash
from . import QtGrpc, QGrpcStartInterceptor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from ..QtProtobuf import QProtobufMessage
  from . import QAbstractGrpcChannel, QGrpcCallOptions, QGrpcInterceptorChain
  from . import QGrpcOperationContext, QGrpcStatus
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractGrpcChannel = WAIT['QAbstractGrpcChannel']
  QByteArray = WAIT['QByteArray']
  QGrpcCallOptions = WAIT['QGrpcCallOptions']
  QGrpcOperationContext = WAIT['QGrpcOperationContext']
  QGrpcStatus = WAIT['QGrpcStatus']
  QProtobufMessage = WAIT['QProtobufMessage']


class QGrpcInterceptorEngine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcInterceptorEngine: a plain Python object
  standing in front of one C++ QGrpcInterceptorEngine.

  What exists
  -----------

  Every function of Qt's QGrpcInterceptorEngine that has a ritual and that
  Python can call so far, 10 names in all: 'interceptorChain',
  'hasHandlerFor', 'onStart', 'onInitialMetadata', 'onMessageReceived',
  'onWriteMessage', 'onWritesDone', 'onTrailingMetadata', 'onFinished',
  'onCancel'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QGrpcInterceptorEngine that Python can read are attributes,
  1 in all: 'm_parentChannel'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QGrpcInterceptorEngine::addInterceptor(QSpan<const
    QtGrpcPrivate::InterceptorCapabilityBinding> bindings)': takes a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 1 a template; 1 the compiler refuses its
  ritual as it would be written here.

  What to expect
  --------------

  - The C++ QGrpcInterceptorEngine is created at the first use, not by
    'QGrpcInterceptorEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcInterceptorEngine.
  - Each name of Qt's QGrpcInterceptorEngine that has no cute function yet,
    'addInterceptor', 'invoke', 'setInterceptorChain', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcInterceptorEngine'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGrpcInterceptorEngine, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_parentChannel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parentChannel.GET
  def _getM_parentChannel(self) -> Optional[QAbstractGrpcChannel]:
    """
    Reads Qt's data member 'const QAbstractGrpcChannel &
    QGrpcInterceptorEngine::m_parentChannel'.
    """
    #  reads the data member const QAbstractGrpcChannel &
    #      QGrpcInterceptorEngine::m_parentChannel
    address = self.uglySide.call(
        'ritual_get_22QGrpcInterceptorEngine15m_parentChannel',
    )
    from . import QAbstractGrpcChannel
    return QAbstractGrpcChannel._cuteAt(address)

  def interceptorChain(self) -> Optional[QGrpcInterceptorChain]:
    """
    Calls Qt's 'const QGrpcInterceptorChain
    &QGrpcInterceptorEngine::interceptorChain() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorengine.html#interceptorChain

    Returns
    -------

    Optional[QGrpcInterceptorChain]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  const QGrpcInterceptorChain
    #      &QGrpcInterceptorEngine::interceptorChain() const
    address = self.uglySide.call(
        'ritual_ZNK22QGrpcInterceptorEngine16interceptorChainEv',
    )
    from . import QGrpcInterceptorChain
    return QGrpcInterceptorChain._cuteAt(address)

  @overload(QtGrpc.InterceptorCapability)
  def hasHandlerFor(self, capability: QtGrpc.InterceptorCapability) -> bool:
    """
    Calls Qt's 'bool
    QGrpcInterceptorEngine::hasHandlerFor(QtGrpc::InterceptorCapability
    capability) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorengine.html#hasHandlerFor

    Parameters
    ----------

    capability : QtGrpc.InterceptorCapability
      Passed on as its number.
    """
    #  bool QGrpcInterceptorEngine::hasHandlerFor(QtGrpc::
    #      InterceptorCapability capability) const
    return self.uglySide.call(
        'ritual_ZNK22QGrpcInterceptorEngine13hasHandlerForEN6QtGrpc21Interc'
        'eptorCapabilityE',
        capability.value,
    )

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

  @overload(QAbstractGrpcChannel)
  def __init__(self, parentChannel: QAbstractGrpcChannel) -> None:
    """
    Notes what was given, for Qt's
    'QGrpcInterceptorEngine::QGrpcInterceptorEngine(const
    QAbstractGrpcChannel &parentChannel)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorengine.html#QGrpcInterceptorEngine

    Parameters
    ----------

    parentChannel : QAbstractGrpcChannel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QGrpcInterceptorEngine::QGrpcInterceptorEngine(const
    #      QAbstractGrpcChannel &parentChannel)
    self._noteCreation(QGrpcInterceptorEngine, lambda: Rituals.callFrom(
        'QtGrpc',
        'ritual_ZN22QGrpcInterceptorEngineC1ERK20QAbstractGrpcChannel',
        self._addressOf(parentChannel),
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

  @overload(QGrpcOperationContext, QProtobufMessage, QGrpcCallOptions)
  def onStart(
      self,
      context: QGrpcOperationContext,
      message: QProtobufMessage,
      callOptions: QGrpcCallOptions,
  ) -> QGrpcStartInterceptor.Continuation:
    """
    Calls Qt's 'QGrpcStartInterceptor::Continuation
    QGrpcInterceptorEngine::onStart(QGrpcOperationContext &context,
    QProtobufMessage &message, QGrpcCallOptions &callOptions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorengine.html#onStart

    Parameters
    ----------

    context : QGrpcOperationContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    message : QProtobufMessage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    callOptions : QGrpcCallOptions
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QGrpcStartInterceptor.Continuation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QGrpcStartInterceptor.Continuation(number)' gives.
    """
    #  QGrpcStartInterceptor::Continuation
    #      QGrpcInterceptorEngine::onStart(QGrpcOperationContext &context,
    #      QProtobufMessage &message, QGrpcCallOptions &callOptions)
    return QGrpcStartInterceptor.Continuation(self.uglySide.call(
        'ritual_ZN22QGrpcInterceptorEngine7onStartER21QGrpcOperationContext'
        'R16QProtobufMessageR16QGrpcCallOptions',
        self._addressOf(context), self._addressOf(message),
        self._addressOf(callOptions),
    ))

  @overload(QGrpcOperationContext, QMultiHash[QByteArray, QByteArray])
  def onInitialMetadata(
      self,
      context: QGrpcOperationContext,
      metadata: QMultiHash[QByteArray, QByteArray],
  ) -> QMultiHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'void
    QGrpcInterceptorEngine::onInitialMetadata(QGrpcOperationContext &context,
    QMultiHash<QByteArray, QByteArray> &metadata)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorengine.html#onInitialMetadata

    Parameters
    ----------

    context : QGrpcOperationContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    metadata : QMultiHash[QByteArray, QByteArray]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QMultiHash[QByteArray, QByteArray]
      What Qt left in 'metadata', in that order.
    """
    #  void QGrpcInterceptorEngine::onInitialMetadata(QGrpcOperationContext
    #      &context, QMultiHash<QByteArray, QByteArray> &metadata)
    self.uglySide.call(
        'ritual_ZN22QGrpcInterceptorEngine17onInitialMetadataER21QGrpcOpera'
        'tionContextR10QMultiHashI10QByteArrayS3_E',
        self._addressOf(context), self._valueOf(metadata),
    )
    return metadata

  @overload(QGrpcOperationContext, QByteArray)
  def onMessageReceived(
      self,
      context: QGrpcOperationContext,
      messageData: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void
    QGrpcInterceptorEngine::onMessageReceived(QGrpcOperationContext &context,
    QByteArray &messageData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorengine.html#onMessageReceived

    Parameters
    ----------

    context : QGrpcOperationContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    messageData : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QGrpcInterceptorEngine::onMessageReceived(QGrpcOperationContext
    #      &context, QByteArray &messageData)
    self.uglySide.call(
        'ritual_ZN22QGrpcInterceptorEngine17onMessageReceivedER21QGrpcOpera'
        'tionContextR10QByteArray',
        self._addressOf(context), self._addressOf(messageData),
    )

  @overload(QGrpcOperationContext, QProtobufMessage)
  def onWriteMessage(
      self,
      context: QGrpcOperationContext,
      message: QProtobufMessage,
  ) -> None:
    """
    Calls Qt's 'void
    QGrpcInterceptorEngine::onWriteMessage(QGrpcOperationContext &context,
    QProtobufMessage &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorengine.html#onWriteMessage

    Parameters
    ----------

    context : QGrpcOperationContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    message : QProtobufMessage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QGrpcInterceptorEngine::onWriteMessage(QGrpcOperationContext
    #      &context, QProtobufMessage &message)
    self.uglySide.call(
        'ritual_ZN22QGrpcInterceptorEngine14onWriteMessageER21QGrpcOperatio'
        'nContextR16QProtobufMessage',
        self._addressOf(context), self._addressOf(message),
    )

  @overload(QGrpcOperationContext)
  def onWritesDone(self, context: QGrpcOperationContext) -> None:
    """
    Calls Qt's 'void
    QGrpcInterceptorEngine::onWritesDone(QGrpcOperationContext &context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorengine.html#onWritesDone

    Parameters
    ----------

    context : QGrpcOperationContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QGrpcInterceptorEngine::onWritesDone(QGrpcOperationContext
    #      &context)
    self.uglySide.call(
        'ritual_ZN22QGrpcInterceptorEngine12onWritesDoneER21QGrpcOperationC'
        'ontext',
        self._addressOf(context),
    )

  @overload(QGrpcOperationContext, QMultiHash[QByteArray, QByteArray])
  def onTrailingMetadata(
      self,
      context: QGrpcOperationContext,
      metadata: QMultiHash[QByteArray, QByteArray],
  ) -> QMultiHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'void
    QGrpcInterceptorEngine::onTrailingMetadata(QGrpcOperationContext
    &context, QMultiHash<QByteArray, QByteArray> &metadata)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorengine.html#onTrailingMetadata

    Parameters
    ----------

    context : QGrpcOperationContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    metadata : QMultiHash[QByteArray, QByteArray]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QMultiHash[QByteArray, QByteArray]
      What Qt left in 'metadata', in that order.
    """
    #  void QGrpcInterceptorEngine::onTrailingMetadata(QGrpcOperationContext
    #      &context, QMultiHash<QByteArray, QByteArray> &metadata)
    self.uglySide.call(
        'ritual_ZN22QGrpcInterceptorEngine18onTrailingMetadataER21QGrpcOper'
        'ationContextR10QMultiHashI10QByteArrayS3_E',
        self._addressOf(context), self._valueOf(metadata),
    )
    return metadata

  @overload(QGrpcOperationContext, QGrpcStatus)
  def onFinished(
      self,
      context: QGrpcOperationContext,
      status: QGrpcStatus,
  ) -> None:
    """
    Calls Qt's 'void QGrpcInterceptorEngine::onFinished(QGrpcOperationContext
    &context, QGrpcStatus &status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorengine.html#onFinished

    Parameters
    ----------

    context : QGrpcOperationContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    status : QGrpcStatus
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QGrpcInterceptorEngine::onFinished(QGrpcOperationContext
    #      &context, QGrpcStatus &status)
    self.uglySide.call(
        'ritual_ZN22QGrpcInterceptorEngine10onFinishedER21QGrpcOperationCon'
        'textR11QGrpcStatus',
        self._addressOf(context), self._addressOf(status),
    )

  @overload(QGrpcOperationContext)
  def onCancel(self, context: QGrpcOperationContext) -> None:
    """
    Calls Qt's 'void QGrpcInterceptorEngine::onCancel(QGrpcOperationContext
    &context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorengine.html#onCancel

    Parameters
    ----------

    context : QGrpcOperationContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QGrpcInterceptorEngine::onCancel(QGrpcOperationContext &context)
    self.uglySide.call(
        'ritual_ZN22QGrpcInterceptorEngine8onCancelER21QGrpcOperationContex'
        't',
        self._addressOf(context),
    )

  @staticmethod
  def addInterceptor(*__, **_) -> Never:
    """
    Qt's 'void QGrpcInterceptorEngine::addInterceptor(QSpan<const
    QtGrpcPrivate::InterceptorCapabilityBinding> bindings)': takes a type
    Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QGrpcInterceptorEngine.addInterceptor' has no cute function yet. "
        "Qt's 'void QGrpcInterceptorEngine::addInterceptor(QSpan<const "
        "QtGrpcPrivate::InterceptorCapabilityBinding> bindings)': takes a "
        "type Python has no way to hand over yet.")

  @staticmethod
  def invoke(*__, **_) -> Never:
    """
    Qt's 'QGrpcInterceptorEngine::invoke': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QGrpcInterceptorEngine.invoke' has no cute function yet. Qt's "
        "'QGrpcInterceptorEngine::invoke': a template: a pattern and no "
        "single function.")

  @staticmethod
  def setInterceptorChain(*__, **_) -> Never:
    """
    Qt's 'void
    QGrpcInterceptorEngine::setInterceptorChain(QGrpcInterceptorChain
    chain)': the compiler refuses its ritual as it would be written here:
    call to deleted constructor of 'QGrpcInterceptorChain'.
    """
    raise NotImplementedError(
        "'QGrpcInterceptorEngine.setInterceptorChain' has no cute function "
        "yet. Qt's 'void "
        "QGrpcInterceptorEngine::setInterceptorChain(QGrpcInterceptorChain "
        "chain)': the compiler refuses its ritual as it would be written "
        "here: call to deleted constructor of 'QGrpcInterceptorChain'.")
