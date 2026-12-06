"""
QGrpcOperationContextPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/6.12.0/QtGrpc/private/qgrpcoperationcontext_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGrpcOperationContextPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QHash, QMultiHash, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QGrpcOperationContext


class QGrpcOperationContextPrivate(QObjectPrivate):
  """
  The cute side of Qt's QGrpcOperationContextPrivate: a plain Python object
  standing in front of one C++ QGrpcOperationContextPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QGrpcOperationContextPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QGrpcOperationContextPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QGrpcOperationContextPrivate that Python can read
  are attributes, 8 in all: 'descriptor', 'options', 'serializer',
  'responseMetaType', 'serverInitialMetadata', 'deprServerInitialMetadata',
  'serverTrailingMetadata', 'operationId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGrpcOperationContext *QGrpcOperationContextPrivate::q_func()
    const': takes in Python what 'QGrpcOperationContext
    *QGrpcOperationContextPrivate::q_func()' takes.
  - Qt's 'QGrpcOperationContextPrivate::QGrpcOperationContextPrivate(QtGrpc::
    RpcDescriptor &&descriptor_, QGrpcCallOptions options_,
    std::shared_ptr<QAbstractProtobufSerializer> &&serializer_, quint64
    operationId_)': takes a type Python has no way to hand over yet.
  - Qt's 'writes the data member std::shared_ptr<QAbstractProtobufSerializer>
    QGrpcOperationContextPrivate::serializer': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QGrpcOperationContextPrivate is created at the first use, not by
    'QGrpcOperationContextPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcOperationContextPrivate.
  - Each name of Qt's QGrpcOperationContextPrivate that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcOperationContextPrivate'

  #  A C++ QGrpcOperationContextPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGrpcOperationContextPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGrpcOperationContextPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  descriptor = Field()
  options = Field()
  serializer = Field()
  responseMetaType = Field()
  serverInitialMetadata = Field()
  deprServerInitialMetadata = Field()
  serverTrailingMetadata = Field()
  operationId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @descriptor.GET
  def _getDescriptor(self) -> QtGrpc.RpcDescriptor:
    """
    Reads Qt's data member 'QtGrpc::RpcDescriptor
    QGrpcOperationContextPrivate::descriptor' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGrpcOperationContextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QtGrpc::RpcDescriptor
    #      QGrpcOperationContextPrivate::descriptor
    address = self.uglySide.call(
        'ritual_get_28QGrpcOperationContextPrivate10descriptor',
    )
    return QtGrpc.RpcDescriptor._cuteInside(address, self)

  @options.GET
  def _getOptions(self) -> QGrpcCallOptions:
    """
    Reads Qt's data member 'QGrpcCallOptions
    QGrpcOperationContextPrivate::options' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGrpcOperationContextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QGrpcCallOptions
    #      QGrpcOperationContextPrivate::options
    address = self.uglySide.call(
        'ritual_get_28QGrpcOperationContextPrivate7options',
    )
    from . import QGrpcCallOptions
    return QGrpcCallOptions._cuteInside(address, self)

  @serializer.GET
  def _getSerializer(self) -> Optional[QAbstractProtobufSerializer]:
    """
    Reads Qt's data member 'std::shared_ptr<QAbstractProtobufSerializer>
    QGrpcOperationContextPrivate::serializer'.
    """
    #  reads the data member std::shared_ptr<QAbstractProtobufSerializer>
    #      QGrpcOperationContextPrivate::serializer
    address = self.uglySide.call(
        'ritual_get_28QGrpcOperationContextPrivate10serializer',
    )
    from ..QtProtobuf import QAbstractProtobufSerializer
    return QAbstractProtobufSerializer._cuteShared(
        address,
        'QtGrpc',
        'QGrpcOperationContextPrivate__ssp_QAbstractProtobufSerializer')

  @responseMetaType.GET
  def _getResponseMetaType(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType
    QGrpcOperationContextPrivate::responseMetaType' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGrpcOperationContextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMetaType
    #      QGrpcOperationContextPrivate::responseMetaType
    address = self.uglySide.call(
        'ritual_get_28QGrpcOperationContextPrivate16responseMetaType',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @serverInitialMetadata.GET
  def _getServerInitialMetadata(self) -> QMultiHash[QByteArray, QByteArray]:
    """
    Reads Qt's data member 'QMultiHash<QByteArray, QByteArray>
    QGrpcOperationContextPrivate::serverInitialMetadata' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGrpcOperationContextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMultiHash<QByteArray, QByteArray>
    #      QGrpcOperationContextPrivate::serverInitialMetadata
    address = self.uglySide.call(
        'ritual_get_28QGrpcOperationContextPrivate21serverInitialMetadata',
    )
    from ..QtCore import QByteArray
    return QMultiHash[QByteArray, QByteArray]._cuteInside(address, self)

  @deprServerInitialMetadata.GET
  def _getDeprServerInitialMetadata(self) -> QHash[QByteArray, QByteArray]:
    """
    Reads Qt's data member 'QHash<QByteArray, QByteArray>
    QGrpcOperationContextPrivate::deprServerInitialMetadata' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QGrpcOperationContextPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHash<QByteArray, QByteArray>
    #      QGrpcOperationContextPrivate::deprServerInitialMetadata
    address = self.uglySide.call(
        'ritual_get_28QGrpcOperationContextPrivate25deprServerInitialMetada'
        'ta',
    )
    from ..QtCore import QByteArray
    return QHash[QByteArray, QByteArray]._cuteInside(address, self)

  @serverTrailingMetadata.GET
  def _getServerTrailingMetadata(self) -> QMultiHash[QByteArray, QByteArray]:
    """
    Reads Qt's data member 'QMultiHash<QByteArray, QByteArray>
    QGrpcOperationContextPrivate::serverTrailingMetadata' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGrpcOperationContextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMultiHash<QByteArray, QByteArray>
    #      QGrpcOperationContextPrivate::serverTrailingMetadata
    address = self.uglySide.call(
        'ritual_get_28QGrpcOperationContextPrivate22serverTrailingMetadata',
    )
    from ..QtCore import QByteArray
    return QMultiHash[QByteArray, QByteArray]._cuteInside(address, self)

  @operationId.GET
  def _getOperationId(self) -> int:
    """
    Reads Qt's data member 'quint64
    QGrpcOperationContextPrivate::operationId'.
    """
    #  reads the data member const quint64
    #      QGrpcOperationContextPrivate::operationId
    return self.uglySide.call(
        'ritual_get_28QGrpcOperationContextPrivate11operationId',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @descriptor.SET
  def _setDescriptor(self, value: QtGrpc.RpcDescriptor) -> None:
    """
    Writes Qt's data member 'QtGrpc::RpcDescriptor
    QGrpcOperationContextPrivate::descriptor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtGrpc.RpcDescriptor):
      raise TypeException('descriptor', value, QtGrpc.RpcDescriptor)
    #  writes the data member QtGrpc::RpcDescriptor
    #      QGrpcOperationContextPrivate::descriptor
    self.uglySide.call(
        'ritual_set_28QGrpcOperationContextPrivate10descriptor',
        self._valueOf(value),
    )

  @options.SET
  def _setOptions(self, value: QGrpcCallOptions) -> None:
    """
    Writes Qt's data member 'QGrpcCallOptions
    QGrpcOperationContextPrivate::options'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGrpcCallOptions
    if not isinstance(value, QGrpcCallOptions):
      raise TypeException('options', value, QGrpcCallOptions)
    #  writes the data member QGrpcCallOptions
    #      QGrpcOperationContextPrivate::options
    self.uglySide.call(
        'ritual_set_28QGrpcOperationContextPrivate7options',
        self._valueOf(value),
    )

  @responseMetaType.SET
  def _setResponseMetaType(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QGrpcOperationContextPrivate::responseMetaType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('responseMetaType', value, QMetaType)
    #  writes the data member QMetaType
    #      QGrpcOperationContextPrivate::responseMetaType
    self.uglySide.call(
        'ritual_set_28QGrpcOperationContextPrivate16responseMetaType',
        self._valueOf(value),
    )

  @serverInitialMetadata.SET
  def _setServerInitialMetadata(
      self,
      value: QMultiHash[QByteArray, QByteArray],
  ) -> None:
    """
    Writes Qt's data member 'QMultiHash<QByteArray, QByteArray>
    QGrpcOperationContextPrivate::serverInitialMetadata'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QMultiHash[QByteArray, QByteArray](value)
    if not isinstance(value, QMultiHash[QByteArray, QByteArray]):
      raise TypeException(
          'serverInitialMetadata', value, QMultiHash[QByteArray, QByteArray])
    #  writes the data member QMultiHash<QByteArray, QByteArray>
    #      QGrpcOperationContextPrivate::serverInitialMetadata
    self.uglySide.call(
        'ritual_set_28QGrpcOperationContextPrivate21serverInitialMetadata',
        self._valueOf(value),
    )

  @deprServerInitialMetadata.SET
  def _setDeprServerInitialMetadata(
      self,
      value: QHash[QByteArray, QByteArray],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QByteArray, QByteArray>
    QGrpcOperationContextPrivate::deprServerInitialMetadata'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, QByteArray](value)
    if not isinstance(value, QHash[QByteArray, QByteArray]):
      raise TypeException(
          'deprServerInitialMetadata', value, QHash[QByteArray, QByteArray])
    #  writes the data member QHash<QByteArray, QByteArray>
    #      QGrpcOperationContextPrivate::deprServerInitialMetadata
    self.uglySide.call(
        'ritual_set_28QGrpcOperationContextPrivate25deprServerInitialMetada'
        'ta',
        self._valueOf(value),
    )

  @serverTrailingMetadata.SET
  def _setServerTrailingMetadata(
      self,
      value: QMultiHash[QByteArray, QByteArray],
  ) -> None:
    """
    Writes Qt's data member 'QMultiHash<QByteArray, QByteArray>
    QGrpcOperationContextPrivate::serverTrailingMetadata'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QMultiHash[QByteArray, QByteArray](value)
    if not isinstance(value, QMultiHash[QByteArray, QByteArray]):
      raise TypeException(
          'serverTrailingMetadata', value, QMultiHash[QByteArray, QByteArray])
    #  writes the data member QMultiHash<QByteArray, QByteArray>
    #      QGrpcOperationContextPrivate::serverTrailingMetadata
    self.uglySide.call(
        'ritual_set_28QGrpcOperationContextPrivate22serverTrailingMetadata',
        self._valueOf(value),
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
    Qt's 'QGrpcOperationContextPrivate::QGrpcOperationContextPrivate(QtGrpc::
    RpcDescriptor &&descriptor_, QGrpcCallOptions options_,
    std::shared_ptr<QAbstractProtobufSerializer> &&serializer_, quint64
    operationId_)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QGrpcOperationContextPrivate.__init__' has no cute function yet. "
        "Qt's "
        "'QGrpcOperationContextPrivate::QGrpcOperationContextPrivate(QtGrpc:"
        ":RpcDescriptor &&descriptor_, QGrpcCallOptions options_, "
        "std::shared_ptr<QAbstractProtobufSerializer> &&serializer_, "
        "quint64 operationId_)': takes a type Python has no way to hand "
        "over yet.")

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

  def q_func(self) -> Optional[QGrpcOperationContext]:
    """
    Calls Qt's 'QGrpcOperationContext
    *QGrpcOperationContextPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontextprivate.html#q_func

    Returns
    -------

    Optional[QGrpcOperationContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGrpcOperationContext *QGrpcOperationContextPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QGrpcOperationContextPrivate6q_funcEv',
    )
    from . import QGrpcOperationContext
    return QGrpcOperationContext._cuteAt(address)
