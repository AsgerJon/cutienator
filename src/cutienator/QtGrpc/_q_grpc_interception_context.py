"""
QGrpcInterceptionContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QtGrpc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAbstractGrpcChannel, QGrpcCallOptions, QGrpcOperationContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractGrpcChannel = WAIT['QAbstractGrpcChannel']
  QGrpcOperationContext = WAIT['QGrpcOperationContext']


class QGrpcInterceptionContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcInterceptionContext: a plain Python object
  standing in front of one C++ QGrpcInterceptionContext.

  What exists
  -----------

  Every function of Qt's QGrpcInterceptionContext that has a ritual and that
  Python can call so far, 5 names in all: 'version', 'channel', 'descriptor',
  'callOptions', 'operationId'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGrpcInterceptionContext::~QGrpcInterceptionContext()': the
    destructor: Python never removes a C++ QGrpcInterceptionContext.

  What has no ritual
  ------------------

  11 of the 18 functions Qt declares: 11 forbidden.

  What to expect
  --------------

  - The C++ QGrpcInterceptionContext is created at the first use, not by
    'QGrpcInterceptionContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcInterceptionContext.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcInterceptionContext'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def version(self) -> int:
    """
    Calls Qt's 'quint32 QGrpcInterceptionContext::version() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptioncontext.html#version
    """
    #  quint32 QGrpcInterceptionContext::version() const
    return self.uglySide.call(
        'ritual_ZNK24QGrpcInterceptionContext7versionEv',
    )

  def channel(self) -> Optional[QAbstractGrpcChannel]:
    """
    Calls Qt's 'const QAbstractGrpcChannel
    &QGrpcInterceptionContext::channel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptioncontext.html#channel

    Returns
    -------

    Optional[QAbstractGrpcChannel]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  const QAbstractGrpcChannel &QGrpcInterceptionContext::channel() const
    address = self.uglySide.call(
        'ritual_ZNKR24QGrpcInterceptionContext7channelEv',
    )
    from . import QAbstractGrpcChannel
    return QAbstractGrpcChannel._cuteAt(address)

  def descriptor(self) -> QtGrpc.RpcDescriptor:
    """
    Calls Qt's 'QtGrpc::RpcDescriptor QGrpcInterceptionContext::descriptor()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptioncontext.html#descriptor

    Returns
    -------

    QtGrpc.RpcDescriptor
      A new cute QtGrpc::RpcDescriptor around the copy Qt gave back. Python
      owns it.
    """
    #  QtGrpc::RpcDescriptor QGrpcInterceptionContext::descriptor() const
    address = self.uglySide.call(
        'ritual_ZNK24QGrpcInterceptionContext10descriptorEv',
    )
    return QtGrpc.RpcDescriptor._cuteOwning(address)

  def callOptions(self) -> QGrpcCallOptions:
    """
    Calls Qt's 'const QGrpcCallOptions
    &QGrpcInterceptionContext::callOptions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptioncontext.html#callOptions

    Returns
    -------

    QGrpcCallOptions
      A new cute QGrpcCallOptions around the copy Qt gave back. Python owns
      it.
    """
    #  const QGrpcCallOptions &QGrpcInterceptionContext::callOptions() const
    address = self.uglySide.call(
        'ritual_ZNKR24QGrpcInterceptionContext11callOptionsEv',
    )
    from . import QGrpcCallOptions
    return QGrpcCallOptions._cuteOwning(address)

  def operationId(self) -> int:
    """
    Calls Qt's 'quint64 QGrpcInterceptionContext::operationId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptioncontext.html#operationId
    """
    #  quint64 QGrpcInterceptionContext::operationId() const
    return self.uglySide.call(
        'ritual_ZNK24QGrpcInterceptionContext11operationIdEv',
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

  @overload(QAbstractGrpcChannel, QGrpcOperationContext)
  def __init__(
      self,
      channel: QAbstractGrpcChannel,
      context: QGrpcOperationContext,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGrpcInterceptionContext::QGrpcInterceptionContext(const
    QAbstractGrpcChannel &channel, QGrpcOperationContext &context)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptioncontext.html

    Parameters
    ----------

    channel : QAbstractGrpcChannel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    context : QGrpcOperationContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QGrpcInterceptionContext::QGrpcInterceptionContext(const
    #      QAbstractGrpcChannel &channel, QGrpcOperationContext &context)
    self._noteCreation(QGrpcInterceptionContext, lambda: Rituals.call(
        'ritual_ZN24QGrpcInterceptionContextC1ERK20QAbstractGrpcChannelR21Q'
        'GrpcOperationContext',
        self._addressOf(channel), self._addressOf(context),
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
