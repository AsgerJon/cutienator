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
  from . import QGrpcCallOptions, QGrpcOperation
  from . import QGrpcOperationContextPrivate, QGrpcStatus
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractProtobufSerializer = WAIT['QAbstractProtobufSerializer']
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

  #  The classes Qt writes inside QGrpcOperationContext, each a class in here
  #  as in C++.

  class PrivateConstructor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGrpcOperationContext::PrivateConstructor: a plain
    Python object standing in front of one C++
    QGrpcOperationContext::PrivateConstructor.

    C++ hands a QGrpcOperationContext::PrivateConstructor around as a copy,
    so every C++ QGrpcOperationContext::PrivateConstructor behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QGrpcOperationContext::PrivateConstructor yet. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QGrpcOperationContext::PrivateConstructor::~PrivateConstructor()': the
      destructor: Python removes its C++
      QGrpcOperationContext::PrivateConstructor by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QGrpcOperationContext::PrivateConstructor is created at the
      first use, not by 'QGrpcOperationContext::PrivateConstructor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGrpcOperationContext::PrivateConstructor back
      gives a copy the ritual made for Python, in a new cute
      QGrpcOperationContext::PrivateConstructor.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGrpcOperationContext::PrivateConstructor'

    #  Qt's '~QGrpcOperationContext::PrivateConstructor()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QGrpcOperationContext::PrivateConstructor behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN21QGrpcOperationContext18PrivateConstructorD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PrivateConstructor:
      """
      Gives a new QGrpcOperationContext::PrivateConstructor made by Qt's copy
      constructor: a C++ QGrpcOperationContext::PrivateConstructor of its
      own, which Python owns, holding what this one holds.
      """
      return QGrpcOperationContext.PrivateConstructor(self)

    def __deepcopy__(self, memo: dict) -> PrivateConstructor:
      """As '__copy__': C++ copies a QGrpcOperationContext::PrivateConstructor whole."""
      return QGrpcOperationContext.PrivateConstructor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGrpcOperationContext::PrivateConstructor::PrivateConstructor()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgrpcoperationcontext-privateconstructor.html
      """
      #  QGrpcOperationContext::PrivateConstructor::PrivateConstructor()
      self._noteCreation(
          QGrpcOperationContext.PrivateConstructor, lambda: Rituals.callFrom(
              'QtGrpc',
              'ritual_ZN21QGrpcOperationContext18PrivateConstructorC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QGrpcOperationContext.PrivateConstructor,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QGrpcOperationContext::PrivateConstructor::PrivateConstructor(const
      QGrpcOperationContext::PrivateConstructor &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgrpcoperationcontext-privateconstructor.html

      Parameters
      ----------

      other : QGrpcOperationContext.PrivateConstructor
        Passed on as a value: Qt reads the C++
        QGrpcOperationContext::PrivateConstructor, which stays Python's own.
      """
      #  QGrpcOperationContext::PrivateConstructor::PrivateConstructor(const
      #      QGrpcOperationContext::PrivateConstructor &other)
      self._noteCreation(
          QGrpcOperationContext.PrivateConstructor, lambda: Rituals.callFrom(
              'QtGrpc',
              'ritual_ZN21QGrpcOperationContext18PrivateConstructorC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  def operation(self) -> Optional[QGrpcOperation]:
    """
    Calls Qt's 'const QGrpcOperation &QGrpcOperationContext::operation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#operation

    Returns
    -------

    Optional[QGrpcOperation]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  const QGrpcOperation &QGrpcOperationContext::operation() const
    address = self.uglySide.call(
        'ritual_ZNKR21QGrpcOperationContext9operationEv',
    )
    from . import QGrpcOperation
    return QGrpcOperation._cuteAt(address)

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

  @overload(
      WAIT['QtGrpc.RpcDescriptor'], QGrpcCallOptions,
      QAbstractProtobufSerializer, QGrpcOperation, PrivateConstructor,
  )
  @overload(
      WAIT['QtGrpc.RpcDescriptor'], QGrpcCallOptions,
      QAbstractProtobufSerializer, NoneType, PrivateConstructor,
  )
  @overload(
      WAIT['QtGrpc.RpcDescriptor'], QGrpcCallOptions, NoneType,
      QGrpcOperation, PrivateConstructor,
  )
  @overload(
      WAIT['QtGrpc.RpcDescriptor'], QGrpcCallOptions, NoneType, NoneType,
      PrivateConstructor,
  )
  def __init__(
      self,
      description: QtGrpc.RpcDescriptor,
      options: QGrpcCallOptions,
      serializer: Optional[QAbstractProtobufSerializer],
      parent: Optional[QGrpcOperation],
      a4: PrivateConstructor,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGrpcOperationContext::QGrpcOperationContext(QtGrpc::RpcDescriptor
    description, const QGrpcCallOptions &options,
    std::shared_ptr<QAbstractProtobufSerializer> serializer, QGrpcOperation
    *parent, PrivateConstructor a4)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationcontext.html#QGrpcOperationContext

    Parameters
    ----------

    description : QtGrpc.RpcDescriptor
      Passed on as a value: Qt reads the C++ QtGrpc::RpcDescriptor, which
      stays Python's own.

    options : QGrpcCallOptions
      Passed on as a value: Qt reads the C++ QGrpcCallOptions, which stays
      Python's own.

    serializer : Optional[QAbstractProtobufSerializer]
      Passed on as a std::shared_ptr<QAbstractProtobufSerializer> Qt shares
      the object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    parent : Optional[QGrpcOperation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a4 : PrivateConstructor
      Passed on as a value: Qt reads the C++
      QGrpcOperationContext::PrivateConstructor, which stays Python's own.
    """
    #  QGrpcOperationContext::QGrpcOperationContext(QtGrpc::RpcDescriptor
    #      description, const QGrpcCallOptions &options,
    #      std::shared_ptr<QAbstractProtobufSerializer> serializer,
    #      QGrpcOperation *parent, PrivateConstructor a4)
    self._noteCreation(QGrpcOperationContext, lambda: Rituals.callFrom(
        'QtGrpc',
        'ritual_ZN21QGrpcOperationContextC1EN6QtGrpc13RpcDescriptorERK16QGr'
        'pcCallOptionsSt10shared_ptrI27QAbstractProtobufSerializerEP14QGrpc'
        'OperationNS_18PrivateConstructorE',
        self._valueOf(description), self._valueOf(options),
        self._sharedOf(serializer, 'QtGrpc',
        'QGrpcOperationContext__ssp_QAbstractProtobufSerializer'),
        self._addressOf(parent), self._valueOf(a4),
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

  def d_func(self) -> Optional[QGrpcOperationContextPrivate]:
    """
    Calls Qt's 'QGrpcOperationContextPrivate
    *QGrpcOperationContext::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperationcontext.html#d_func

    Returns
    -------

    Optional[QGrpcOperationContextPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGrpcOperationContextPrivate *QGrpcOperationContext::d_func()
    address = self.uglySide.call('ritual_ZN21QGrpcOperationContext6d_funcEv')
    from . import QGrpcOperationContextPrivate
    return QGrpcOperationContextPrivate._cuteAt(address)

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
