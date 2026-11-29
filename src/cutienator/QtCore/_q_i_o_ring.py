"""
QIORing binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qioring_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QIORing to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QIORing(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIORing: a plain Python object standing in front of
  one C++ QIORing.

  What exists
  -----------

  Every function of Qt's QIORing that has a ritual and that Python can call
  so far, 8 names in all: 'sharedInstance', 'ensureInitialized',
  'supportsOperation', 'submitRequests', 'submissionQueueSize',
  'completionQueueSize', 'initializeIORing', 'isResultFailure'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QIORing that Python can read are attributes, 10 in all: 'sqEntries',
  'cqEntries', 'inFlightRequests', 'unstagedRequests', 'stagePending',
  'preparingRequests', 'ongoingSplitOperations', 'flushInProgress',
  'io_uringFd', 'eventDescriptor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIORing::~QIORing()': the destructor: Python never removes a C++
    QIORing.
  - Qt's 'bool QIORing::waitForRequest(RequestHandle handle, QDeadlineTimer
    deadline)': names 'RequestHandleTag', which has no cute class yet.
  - Qt's 'QueuedRequestStatus
    QIORing::queueRequestInternal(GenericRequestType &request)': names
    'QIORing::GenericRequestType', which has no cute class yet.
  - Qt's 'ReadWriteStatus QIORing::handleReadCompletion(size_t value,
    QSpan<std::byte> *destinations, void *voidExtra, SetResultFn setResult)':
    names 'QSpan<std::byte>', which has no cute class yet.
  - Qt's 'ReadWriteStatus QIORing::handleWriteCompletion(size_t value, const
    QSpan<const std::byte> *sources, void *voidExtra, SetResultFn
    setResult)': names 'QSpan<const std::byte>', which has no cute class yet.
  - Qt's 'void QIORing::finalizeReadWriteCompletion(GenericRequestType
    *request, ReadWriteStatus rwstatus)': names
    'QIORing::GenericRequestType', which has no cute class yet.
  - Qt's 'reads the data member void * QIORing::submissionQueue': gives
    'void', which has no cute class yet.
  - Qt's 'reads the data member io_uring_sqe *
    QIORing::submissionQueueEntries': gives 'io_uring_sqe', which has no cute
    class yet.
  - Qt's 'reads the data member const io_uring_cqe *
    QIORing::completionQueueEntries': gives 'io_uring_cqe', which has no cute
    class yet.
  - Qt's 'reads the data member const quint32 * QIORing::sqHead': gives
    'unsigned int', which has no cute class yet.
  - Qt's 'reads the data member const quint32 * QIORing::sqIndexMask': gives
    'unsigned int', which has no cute class yet.
  - Qt's 'reads the data member const quint32 * QIORing::cqTail': gives
    'unsigned int', which has no cute class yet.
  - Qt's 'reads the data member const quint32 * QIORing::cqIndexMask': gives
    'unsigned int', which has no cute class yet.

  What has no ritual
  ------------------

  18 of the 33 functions Qt declares: 6 a template; 5 cannot be called and
  cannot be called through the meta-object and cannot be copied; 4 forbidden;
  3 Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file.

  What to expect
  --------------

  - The C++ QIORing is created at the first use, not by 'QIORing(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QIORing.
  - Each name of Qt's QIORing that has no cute function yet,
    'completionReady', 'finalizeReadWriteCompletion',
    'finishRequestWithError', 'getVectoredOpAddressAndSize',
    'handleReadCompletion', 'handleWriteCompletion', 'invokeOnOp',
    'mapFileError', 'prepareRequest', 'prepareRequests', 'queueRequest',
    'queueRequestInternal', 'setFileErrorResult', 'verifyFd',
    'waitForCompletions', 'waitForRequest', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def sharedInstance() -> Optional[QIORing]:
    """
    Calls Qt's 'QIORing *QIORing::sharedInstance()'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#sharedInstance

    Returns
    -------

    Optional[QIORing]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIORing *QIORing::sharedInstance()
    address = Rituals.call('ritual_ZN7QIORing14sharedInstanceEv')
    return QIORing._cuteAt(address)

  @staticmethod
  @overload(QtPrivate.Operation)
  def supportsOperation(op: QtPrivate.Operation) -> bool:
    """
    Calls Qt's 'bool QIORing::supportsOperation(Operation op)'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#supportsOperation

    Parameters
    ----------

    op : QtPrivate.Operation
      Passed on as its number.
    """
    #  bool QIORing::supportsOperation(Operation op)
    return Rituals.call(
        'ritual_ZN7QIORing17supportsOperationEN9QtPrivate9OperationE',
        op.value,
    )

  @staticmethod
  @overload(int)
  def isResultFailure(result: int) -> bool:
    """
    Calls Qt's 'bool QIORing::isResultFailure(NativeResultType result)'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#isResultFailure

    Parameters
    ----------

    result : int
      Passed on as it is.
    """
    #  bool QIORing::isResultFailure(NativeResultType result)
    return Rituals.call('ritual_ZN7QIORing15isResultFailureEi', result)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIORing'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIORing, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  sqEntries = Field()
  cqEntries = Field()
  inFlightRequests = Field()
  unstagedRequests = Field()
  stagePending = Field()
  preparingRequests = Field()
  ongoingSplitOperations = Field()
  flushInProgress = Field()
  io_uringFd = Field()
  eventDescriptor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sqEntries.GET
  def _getSqEntries(self) -> int:
    """
    Reads Qt's data member 'quint32 QIORing::sqEntries'.
    """
    #  reads the data member quint32 QIORing::sqEntries
    return self.uglySide.call('ritual_get_7QIORing9sqEntries')

  @cqEntries.GET
  def _getCqEntries(self) -> int:
    """
    Reads Qt's data member 'quint32 QIORing::cqEntries'.
    """
    #  reads the data member quint32 QIORing::cqEntries
    return self.uglySide.call('ritual_get_7QIORing9cqEntries')

  @inFlightRequests.GET
  def _getInFlightRequests(self) -> int:
    """
    Reads Qt's data member 'quint32 QIORing::inFlightRequests'.
    """
    #  reads the data member quint32 QIORing::inFlightRequests
    return self.uglySide.call('ritual_get_7QIORing16inFlightRequests')

  @unstagedRequests.GET
  def _getUnstagedRequests(self) -> int:
    """
    Reads Qt's data member 'quint32 QIORing::unstagedRequests'.
    """
    #  reads the data member quint32 QIORing::unstagedRequests
    return self.uglySide.call('ritual_get_7QIORing16unstagedRequests')

  @stagePending.GET
  def _getStagePending(self) -> bool:
    """
    Reads Qt's data member 'bool QIORing::stagePending'.
    """
    #  reads the data member bool QIORing::stagePending
    return self.uglySide.call('ritual_get_7QIORing12stagePending')

  @preparingRequests.GET
  def _getPreparingRequests(self) -> bool:
    """
    Reads Qt's data member 'bool QIORing::preparingRequests'.
    """
    #  reads the data member bool QIORing::preparingRequests
    return self.uglySide.call('ritual_get_7QIORing17preparingRequests')

  @ongoingSplitOperations.GET
  def _getOngoingSplitOperations(self) -> int:
    """
    Reads Qt's data member 'qsizetype QIORing::ongoingSplitOperations'.
    """
    #  reads the data member qsizetype QIORing::ongoingSplitOperations
    return self.uglySide.call('ritual_get_7QIORing22ongoingSplitOperations')

  @flushInProgress.GET
  def _getFlushInProgress(self) -> bool:
    """
    Reads Qt's data member 'bool QIORing::flushInProgress'.
    """
    #  reads the data member bool QIORing::flushInProgress
    return self.uglySide.call('ritual_get_7QIORing15flushInProgress')

  @io_uringFd.GET
  def _getIo_uringFd(self) -> int:
    """
    Reads Qt's data member 'int QIORing::io_uringFd'.
    """
    #  reads the data member int QIORing::io_uringFd
    return self.uglySide.call('ritual_get_7QIORing10io_uringFd')

  @eventDescriptor.GET
  def _getEventDescriptor(self) -> int:
    """
    Reads Qt's data member 'int QIORing::eventDescriptor'.
    """
    #  reads the data member int QIORing::eventDescriptor
    return self.uglySide.call('ritual_get_7QIORing15eventDescriptor')

  def submissionQueueSize(self) -> int:
    """
    Calls Qt's 'quint32 QIORing::submissionQueueSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#submissionQueueSize
    """
    #  quint32 QIORing::submissionQueueSize() const
    return self.uglySide.call('ritual_ZNK7QIORing19submissionQueueSizeEv')

  def completionQueueSize(self) -> int:
    """
    Calls Qt's 'quint32 QIORing::completionQueueSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#completionQueueSize
    """
    #  quint32 QIORing::completionQueueSize() const
    return self.uglySide.call('ritual_ZNK7QIORing19completionQueueSizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sqEntries.SET
  def _setSqEntries(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QIORing::sqEntries'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sqEntries', value, int)
    #  writes the data member quint32 QIORing::sqEntries
    self.uglySide.call('ritual_set_7QIORing9sqEntries', value)

  @cqEntries.SET
  def _setCqEntries(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QIORing::cqEntries'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cqEntries', value, int)
    #  writes the data member quint32 QIORing::cqEntries
    self.uglySide.call('ritual_set_7QIORing9cqEntries', value)

  @inFlightRequests.SET
  def _setInFlightRequests(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QIORing::inFlightRequests'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inFlightRequests', value, int)
    #  writes the data member quint32 QIORing::inFlightRequests
    self.uglySide.call('ritual_set_7QIORing16inFlightRequests', value)

  @unstagedRequests.SET
  def _setUnstagedRequests(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QIORing::unstagedRequests'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unstagedRequests', value, int)
    #  writes the data member quint32 QIORing::unstagedRequests
    self.uglySide.call('ritual_set_7QIORing16unstagedRequests', value)

  @stagePending.SET
  def _setStagePending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QIORing::stagePending'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stagePending', value, bool)
    #  writes the data member bool QIORing::stagePending
    self.uglySide.call('ritual_set_7QIORing12stagePending', value)

  @preparingRequests.SET
  def _setPreparingRequests(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QIORing::preparingRequests'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('preparingRequests', value, bool)
    #  writes the data member bool QIORing::preparingRequests
    self.uglySide.call('ritual_set_7QIORing17preparingRequests', value)

  @ongoingSplitOperations.SET
  def _setOngoingSplitOperations(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QIORing::ongoingSplitOperations'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ongoingSplitOperations', value, int)
    #  writes the data member qsizetype QIORing::ongoingSplitOperations
    self.uglySide.call('ritual_set_7QIORing22ongoingSplitOperations', value)

  @flushInProgress.SET
  def _setFlushInProgress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QIORing::flushInProgress'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('flushInProgress', value, bool)
    #  writes the data member bool QIORing::flushInProgress
    self.uglySide.call('ritual_set_7QIORing15flushInProgress', value)

  @io_uringFd.SET
  def _setIo_uringFd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIORing::io_uringFd'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('io_uringFd', value, int)
    #  writes the data member int QIORing::io_uringFd
    self.uglySide.call('ritual_set_7QIORing10io_uringFd', value)

  @eventDescriptor.SET
  def _setEventDescriptor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIORing::eventDescriptor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('eventDescriptor', value, int)
    #  writes the data member int QIORing::eventDescriptor
    self.uglySide.call('ritual_set_7QIORing15eventDescriptor', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  @overload(int, int)
  def __init__(
      self,
      submissionQueueSize: int = 128,
      completionQueueSize: int = 256,
  ) -> None:
    """
    Notes what was given, for Qt's 'QIORing::QIORing(quint32
    submissionQueueSize, quint32 completionQueueSize)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#QIORing

    Parameters
    ----------

    submissionQueueSize : int
      Passed on as it is. May be left out, as in Qt: it is then 128.

    completionQueueSize : int
      Passed on as it is. May be left out, as in Qt: it is then 256.
    """
    #  QIORing::QIORing(quint32 submissionQueueSize, quint32
    #      completionQueueSize)
    self._noteCreation(QIORing, lambda: Rituals.call(
        'ritual_ZN7QIORingC1Ejj', submissionQueueSize, completionQueueSize,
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

  def ensureInitialized(self) -> bool:
    """
    Calls Qt's 'bool QIORing::ensureInitialized()'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#ensureInitialized
    """
    #  bool QIORing::ensureInitialized()
    return self.uglySide.call('ritual_ZN7QIORing17ensureInitializedEv')

  def submitRequests(self) -> None:
    """
    Calls Qt's 'void QIORing::submitRequests()'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#submitRequests
    """
    #  void QIORing::submitRequests()
    self.uglySide.call('ritual_ZN7QIORing14submitRequestsEv')

  def initializeIORing(self) -> bool:
    """
    Calls Qt's 'bool QIORing::initializeIORing()'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#initializeIORing
    """
    #  bool QIORing::initializeIORing()
    return self.uglySide.call('ritual_ZN7QIORing16initializeIORingEv')

  @staticmethod
  def completionReady(*__, **_) -> Never:
    """
    Qt's 'void QIORing::completionReady()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QIORing.completionReady' has no cute function yet. Qt's 'void "
        "QIORing::completionReady()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def finalizeReadWriteCompletion(*__, **_) -> Never:
    """
    Qt's 'void QIORing::finalizeReadWriteCompletion(GenericRequestType
    *request, ReadWriteStatus rwstatus)': names
    'QIORing::GenericRequestType', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QIORing.finalizeReadWriteCompletion' has no cute function yet. "
        "Qt's 'void QIORing::finalizeReadWriteCompletion(GenericRequestType "
        "*request, ReadWriteStatus rwstatus)': names "
        "'QIORing::GenericRequestType', which has no cute class yet.")

  @staticmethod
  def finishRequestWithError(*__, **_) -> Never:
    """
    Qt's 'void QIORing::finishRequestWithError(GenericRequestType &req,
    QFileDevice::FileError error)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: no member named
    'HasResultMember' in namespace 'QtPrivate'.
    """
    raise NotImplementedError(
        "'QIORing.finishRequestWithError' has no cute function yet. Qt's "
        "'void QIORing::finishRequestWithError(GenericRequestType &req, "
        "QFileDevice::FileError error)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "no member named 'HasResultMember' in namespace 'QtPrivate'.")

  @staticmethod
  def getVectoredOpAddressAndSize(*__, **_) -> Never:
    """
    Qt's 'QIORing::getVectoredOpAddressAndSize': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QIORing.getVectoredOpAddressAndSize' has no cute function yet. "
        "Qt's 'QIORing::getVectoredOpAddressAndSize': a template: a pattern "
        "and no single function.")

  @staticmethod
  def handleReadCompletion(*__, **_) -> Never:
    """
    - Qt's 'ReadWriteStatus QIORing::handleReadCompletion(size_t value,
      QSpan<std::byte> *destinations, void *voidExtra, SetResultFn
      setResult)': names 'QSpan<std::byte>', which has no cute class yet.
    - Qt's 'QIORing::handleReadCompletion': a template: a pattern and no
      single function.
    """
    raise NotImplementedError(
        "'QIORing.handleReadCompletion' has no cute function yet. Qt's "
        "'ReadWriteStatus QIORing::handleReadCompletion(size_t value, "
        "QSpan<std::byte> *destinations, void *voidExtra, SetResultFn "
        "setResult)': names 'QSpan<std::byte>', which has no cute class "
        "yet. Qt's 'QIORing::handleReadCompletion': a template: a pattern "
        "and no single function.")

  @staticmethod
  def handleWriteCompletion(*__, **_) -> Never:
    """
    - Qt's 'ReadWriteStatus QIORing::handleWriteCompletion(size_t value,
      const QSpan<const std::byte> *sources, void *voidExtra, SetResultFn
      setResult)': names 'QSpan<const std::byte>', which has no cute class
      yet.
    - Qt's 'QIORing::handleWriteCompletion': a template: a pattern and no
      single function.
    """
    raise NotImplementedError(
        "'QIORing.handleWriteCompletion' has no cute function yet. Qt's "
        "'ReadWriteStatus QIORing::handleWriteCompletion(size_t value, "
        "const QSpan<const std::byte> *sources, void *voidExtra, "
        "SetResultFn setResult)': names 'QSpan<const std::byte>', which has "
        "no cute class yet. Qt's 'QIORing::handleWriteCompletion': a "
        "template: a pattern and no single function.")

  @staticmethod
  def invokeOnOp(*__, **_) -> Never:
    """
    Qt's 'QIORing::invokeOnOp': a template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QIORing.invokeOnOp' has no cute function yet. Qt's "
        "'QIORing::invokeOnOp': a template: a pattern and no single "
        "function.")

  @staticmethod
  def mapFileError(*__, **_) -> Never:
    """
    Qt's 'QFileDevice::FileError QIORing::mapFileError(NativeResultType
    result, QFileDevice::FileError defaultValue)': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QIORing.mapFileError' has no cute function yet. Qt's "
        "'QFileDevice::FileError QIORing::mapFileError(NativeResultType "
        "result, QFileDevice::FileError defaultValue)': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def prepareRequest(*__, **_) -> Never:
    """
    Qt's 'RequestPrepResult QIORing::prepareRequest(io_uring_sqe *sqe,
    GenericRequestType &request)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'maxReadWriteLen'.
    """
    raise NotImplementedError(
        "'QIORing.prepareRequest' has no cute function yet. Qt's "
        "'RequestPrepResult QIORing::prepareRequest(io_uring_sqe *sqe, "
        "GenericRequestType &request)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'maxReadWriteLen'.")

  @staticmethod
  def prepareRequests(*__, **_) -> Never:
    """
    Qt's 'void QIORing::prepareRequests()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QIORing.prepareRequests' has no cute function yet. Qt's 'void "
        "QIORing::prepareRequests()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def queueRequest(*__, **_) -> Never:
    """
    Qt's 'QIORing::queueRequest': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QIORing.queueRequest' has no cute function yet. Qt's "
        "'QIORing::queueRequest': a template: a pattern and no single "
        "function.")

  @staticmethod
  def queueRequestInternal(*__, **_) -> Never:
    """
    Qt's 'QueuedRequestStatus
    QIORing::queueRequestInternal(GenericRequestType &request)': names
    'QIORing::GenericRequestType', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QIORing.queueRequestInternal' has no cute function yet. Qt's "
        "'QueuedRequestStatus "
        "QIORing::queueRequestInternal(GenericRequestType &request)': names "
        "'QIORing::GenericRequestType', which has no cute class yet.")

  @staticmethod
  def setFileErrorResult(*__, **_) -> Never:
    """
    - Qt's 'QIORing::setFileErrorResult': a template: a pattern and no single
      function.
    - Qt's 'void QIORing::setFileErrorResult(GenericRequestType &req,
      QFileDevice::FileError error)': Qt's library has no name for it, and
      its code in Qt's source does not compile apart from its file: no member
      named 'HasResultMember' in namespace 'QtPrivate'.
    """
    raise NotImplementedError(
        "'QIORing.setFileErrorResult' has no cute function yet. Qt's "
        "'QIORing::setFileErrorResult': a template: a pattern and no single "
        "function. Qt's 'void "
        "QIORing::setFileErrorResult(GenericRequestType &req, "
        "QFileDevice::FileError error)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "no member named 'HasResultMember' in namespace 'QtPrivate'.")

  @staticmethod
  def verifyFd(*__, **_) -> Never:
    """
    Qt's 'bool QIORing::verifyFd(GenericRequestType &req)': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QIORing.verifyFd' has no cute function yet. Qt's 'bool "
        "QIORing::verifyFd(GenericRequestType &req)': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def waitForCompletions(*__, **_) -> Never:
    """
    Qt's 'bool QIORing::waitForCompletions(QDeadlineTimer deadline)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QIORing.waitForCompletions' has no cute function yet. Qt's 'bool "
        "QIORing::waitForCompletions(QDeadlineTimer deadline)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def waitForRequest(*__, **_) -> Never:
    """
    Qt's 'bool QIORing::waitForRequest(RequestHandle handle, QDeadlineTimer
    deadline)': names 'RequestHandleTag', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QIORing.waitForRequest' has no cute function yet. Qt's 'bool "
        "QIORing::waitForRequest(RequestHandle handle, QDeadlineTimer "
        "deadline)': names 'RequestHandleTag', which has no cute class yet.")
