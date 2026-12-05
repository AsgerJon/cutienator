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
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGrpcInterceptionContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcInterceptionContext: a plain Python object
  standing in front of one C++ QGrpcInterceptionContext.

  What exists
  -----------

  Every function of Qt's QGrpcInterceptionContext that has a ritual and that
  Python can call so far, 5 names in all: 'version', 'channel', 'descriptor',
  'callOptions', 'operationId'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QGrpcInterceptionContext that Python
  can read are attributes, 3 in all: 'm_version', 'm_channel',
  'm_operationContext'; see the section 'NAMESPACE'.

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
  #  The data members of Qt's QGrpcInterceptionContext, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_version = Field()
  m_channel = Field()
  m_operationContext = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_version.GET
  def _getM_version(self) -> int:
    """
    Reads Qt's data member 'quint32 QGrpcInterceptionContext::m_version'.
    """
    #  reads the data member const quint32
    #      QGrpcInterceptionContext::m_version
    return self.uglySide.call(
        'ritual_get_24QGrpcInterceptionContext9m_version',
    )

  @m_channel.GET
  def _getM_channel(self) -> Optional[QAbstractGrpcChannel]:
    """
    Reads Qt's data member 'const QAbstractGrpcChannel *
    QGrpcInterceptionContext::m_channel'.
    """
    #  reads the data member const QAbstractGrpcChannel *
    #      QGrpcInterceptionContext::m_channel
    address = self.uglySide.call(
        'ritual_get_24QGrpcInterceptionContext9m_channel',
    )
    from . import QAbstractGrpcChannel
    return QAbstractGrpcChannel._cuteAt(address)

  @m_operationContext.GET
  def _getM_operationContext(self) -> Optional[QGrpcOperationContext]:
    """
    Reads Qt's data member 'QGrpcOperationContext *
    QGrpcInterceptionContext::m_operationContext'.
    """
    #  reads the data member QGrpcOperationContext *
    #      QGrpcInterceptionContext::m_operationContext
    address = self.uglySide.call(
        'ritual_get_24QGrpcInterceptionContext18m_operationContext',
    )
    from . import QGrpcOperationContext
    return QGrpcOperationContext._cuteAt(address)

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

  @m_channel.SET
  def _setM_channel(self, value: QAbstractGrpcChannel) -> None:
    """
    Writes Qt's data member 'const QAbstractGrpcChannel *
    QGrpcInterceptionContext::m_channel'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QAbstractGrpcChannel
    if not isinstance(value, (QAbstractGrpcChannel, NoneType)):
      raise TypeException('m_channel', value, QAbstractGrpcChannel, NoneType)
    #  writes the data member const QAbstractGrpcChannel *
    #      QGrpcInterceptionContext::m_channel
    self.uglySide.call(
        'ritual_set_24QGrpcInterceptionContext9m_channel',
        self._addressOf(value),
    )

  @m_operationContext.SET
  def _setM_operationContext(self, value: QGrpcOperationContext) -> None:
    """
    Writes Qt's data member 'QGrpcOperationContext *
    QGrpcInterceptionContext::m_operationContext'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGrpcOperationContext
    if not isinstance(value, (QGrpcOperationContext, NoneType)):
      raise TypeException(
          'm_operationContext', value, QGrpcOperationContext, NoneType)
    #  writes the data member QGrpcOperationContext *
    #      QGrpcInterceptionContext::m_operationContext
    self.uglySide.call(
        'ritual_set_24QGrpcInterceptionContext18m_operationContext',
        self._addressOf(value),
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
    self._noteCreation(QGrpcInterceptionContext, lambda: Rituals.callFrom(
        'QtGrpc',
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
