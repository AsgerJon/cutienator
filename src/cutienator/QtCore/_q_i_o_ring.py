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
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QtPrivate, QFileDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QDeadlineTimer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeadlineTimer = WAIT['QDeadlineTimer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QIORing(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIORing: a plain Python object standing in front of
  one C++ QIORing.

  What exists
  -----------

  Every function of Qt's QIORing that has a ritual and that Python can call
  so far, 13 names in all: 'sharedInstance', 'ensureInitialized',
  'supportsOperation', 'submitRequests', 'waitForRequest',
  'submissionQueueSize', 'completionQueueSize', 'initializeIORing',
  'queueRequestInternal', 'setFileErrorResult', 'finishRequestWithError',
  'isResultFailure', 'finalizeReadWriteCompletion'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QIORing that
  Python can read are attributes, 17 in all: 'sqEntries', 'cqEntries',
  'inFlightRequests', 'unstagedRequests', 'stagePending',
  'preparingRequests', 'ongoingSplitOperations', 'submissionQueue',
  'submissionQueueEntries', 'completionQueueEntries', 'sqHead',
  'sqIndexMask', 'cqTail', 'cqIndexMask', 'flushInProgress', 'io_uringFd',
  'eventDescriptor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIORing::~QIORing()': the destructor: Python never removes a C++
    QIORing.
  - Qt's 'ReadWriteStatus QIORing::handleReadCompletion(size_t value,
    QSpan<std::byte> *destinations, void *voidExtra, SetResultFn setResult)':
    takes a type Python has no way to hand over yet.
  - Qt's 'ReadWriteStatus QIORing::handleWriteCompletion(size_t value, const
    QSpan<const std::byte> *sources, void *voidExtra, SetResultFn
    setResult)': takes a type Python has no way to hand over yet.
  - Qt's 'writes the data member void * QIORing::submissionQueue': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member io_uring_sqe *
    QIORing::submissionQueueEntries': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member const io_uring_cqe *
    QIORing::completionQueueEntries': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member const quint32 * QIORing::sqHead': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member const quint32 * QIORing::sqIndexMask': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member const quint32 * QIORing::cqTail': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member const quint32 * QIORing::cqIndexMask': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  16 of the 33 functions Qt declares: 6 a template; 5 cannot be called and
  cannot be called through the meta-object and cannot be copied; 4 forbidden;
  1 Qt's library has no name for it, and its code in Qt's source does not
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
    'completionReady', 'getVectoredOpAddressAndSize', 'handleReadCompletion',
    'handleWriteCompletion', 'invokeOnOp', 'mapFileError', 'prepareRequest',
    'prepareRequests', 'queueRequest', 'verifyFd', 'waitForCompletions',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The enums Qt writes inside QIORing, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class QueuedRequestStatus(CuteNum, scoped=True):
    """
    The enum 'QIORing::QueuedRequestStatus' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Pending = Kee[int](0)
    CompletedImmediately = Kee[int](1)

  class ReadWriteStatus(CuteNum, scoped=True):
    """
    The enum 'QIORing::ReadWriteStatus' of Qt, with the 2 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    MoreToDo = Kee[int](0)
    Finished = Kee[int](1)

  class RequestPrepResult(CuteNum):
    """
    The enum 'QIORing::RequestPrepResult' of Qt, with the 4 names Qt gives in
    it.
    """

    Ok = Kee[int](0)
    QueueFull = Kee[int](1)
    Defer = Kee[int](2)
    RequestCompleted = Kee[int](3)

  #  The classes Qt writes inside QIORing, each a class in here as in C++.

  class GenericRequestType(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QIORing::GenericRequestType: a plain Python object
    standing in front of one C++ QIORing::GenericRequestType.

    What exists
    -----------

    Every function of Qt's QIORing::GenericRequestType that has a ritual and
    that Python can call so far, 5 names in all: 'cleanupExtra', 'reset',
    'operation', 'wasQueued', 'setQueued'. None can be made from Python: one
    comes out of a function of another class that gives one back. The data
    members of Qt's QIORing::GenericRequestType that Python can read are
    attributes, 2 in all: 'extraData', 'queued'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QIORing::GenericRequestType::~GenericRequestType()': the
      destructor: Python never removes a C++ QIORing::GenericRequestType.
    - Qt's 'bool operator==(const GenericRequestType &l, const
      GenericRequestType &r)': an operator between other classes, written
      inside this one.
    - Qt's 'bool operator!=(const GenericRequestType &l, const
      GenericRequestType &r)': an operator between other classes, written
      inside this one.
    - Qt's 'writes the data member void *
      QIORing::GenericRequestType::extraData': a data member of a type Python
      has no way to hand over yet.

    What has no ritual
    ------------------

    10 of the 18 functions Qt declares: 6 a template; 4 forbidden.

    What to expect
    --------------

    - The C++ QIORing::GenericRequestType is created at the first use, not by
      'QIORing::GenericRequestType(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QIORing::GenericRequestType.
    - Each name of Qt's QIORing::GenericRequestType that has no cute function
      yet, '__init__', 'getExtra', 'getOrInitializeExtra',
      'initializeStorage', 'requestData', 'takeRequestData', holds a function
      that raises 'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QtPrivate.Operation, object)
    def cleanupExtra(op: QtPrivate.Operation, extra: object) -> None:
      """
      Calls Qt's 'void QIORing::GenericRequestType::cleanupExtra(Operation
      op, void *extra)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qioring-genericrequesttype.html#cleanupExtra

      Parameters
      ----------

      op : QtPrivate.Operation
        Passed on as its number.

      extra : object
        Memory Qt writes: a writable object with the buffer protocol, as a
        bytearray, a writable memoryview or an array.array, as large as Qt
        needs: Python cannot know how much Qt writes there. Qt is handed
        where it begins. An int is taken as an address and passed on as it
        is, and None as no address.
      """
      #  void QIORing::GenericRequestType::cleanupExtra(Operation op, void
      #      *extra)
      extra = CuteMixin._memoryOf(extra, None, True)
      Rituals.callFrom(
          'QtCore',
          'ritual_ZN7QIORing18GenericRequestType12cleanupExtraEN9QtPrivate9'
          'OperationEPv', op.value, extra[0])

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QIORing::GenericRequestType'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QIORing::GenericRequestType, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    extraData = Field()
    queued = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @extraData.GET
    def _getExtraData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void * QIORing::GenericRequestType::extraData'.
      """
      #  reads the data member void * QIORing::GenericRequestType::extraData
      return self.uglySide.call(
          'ritual_get_7QIORing18GenericRequestType9extraData',
      )

    @queued.GET
    def _getQueued(self) -> bool:
      """
      Reads Qt's data member 'bool QIORing::GenericRequestType::queued'.
      """
      #  reads the data member bool QIORing::GenericRequestType::queued
      return self.uglySide.call(
          'ritual_get_7QIORing18GenericRequestType6queued',
      )

    def operation(self) -> QtPrivate.Operation:
      """
      Calls Qt's 'Operation QIORing::GenericRequestType::operation() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qioring-genericrequesttype.html#operation

      Returns
      -------

      QtPrivate.Operation
        The member standing for the number Qt gave back. For a number Qt
        gives no name it is the member without a name that
        'QtPrivate.Operation(number)' gives.
      """
      #  Operation QIORing::GenericRequestType::operation() const
      return QtPrivate.Operation(self.uglySide.call(
          'ritual_ZNK7QIORing18GenericRequestType9operationEv',
      ))

    def wasQueued(self) -> bool:
      """
      Calls Qt's 'bool QIORing::GenericRequestType::wasQueued() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qioring-genericrequesttype.html#wasQueued
      """
      #  bool QIORing::GenericRequestType::wasQueued() const
      return self.uglySide.call(
          'ritual_ZNK7QIORing18GenericRequestType9wasQueuedEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @queued.SET
    def _setQueued(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QIORing::GenericRequestType::queued'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('queued', value, bool)
      #  writes the data member bool QIORing::GenericRequestType::queued
      self.uglySide.call(
          'ritual_set_7QIORing18GenericRequestType6queued', value,
      )

    @overload(bool)
    def setQueued(self, status: bool) -> None:
      """
      Calls Qt's 'void QIORing::GenericRequestType::setQueued(bool status)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qioring-genericrequesttype.html#setQueued

      Parameters
      ----------

      status : bool
        Passed on as it is.
      """
      #  void QIORing::GenericRequestType::setQueued(bool status)
      self.uglySide.call(
          'ritual_ZN7QIORing18GenericRequestType9setQueuedEb', status,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def __init__(*__, **_) -> Never:
      """
      Qt's 'QIORing::GenericRequestType::GenericRequestType': a template: a
      pattern and no single function.
      """
      raise NotImplementedError(
          "'QIORing.GenericRequestType.__init__' has no cute function yet. "
          "Qt's 'QIORing::GenericRequestType::GenericRequestType': a "
          "template: a pattern and no single function.")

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

    def reset(self) -> None:
      """
      Calls Qt's 'void QIORing::GenericRequestType::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qioring-genericrequesttype.html#reset
      """
      #  void QIORing::GenericRequestType::reset()
      self.uglySide.call('ritual_ZN7QIORing18GenericRequestType5resetEv')

    @staticmethod
    def getExtra(*__, **_) -> Never:
      """
      Qt's 'QIORing::GenericRequestType::getExtra': a template: a pattern and
      no single function.
      """
      raise NotImplementedError(
          "'QIORing.GenericRequestType.getExtra' has no cute function yet. "
          "Qt's 'QIORing::GenericRequestType::getExtra': a template: a "
          "pattern and no single function.")

    @staticmethod
    def getOrInitializeExtra(*__, **_) -> Never:
      """
      Qt's 'QIORing::GenericRequestType::getOrInitializeExtra': a template: a
      pattern and no single function.
      """
      raise NotImplementedError(
          "'QIORing.GenericRequestType.getOrInitializeExtra' has no cute "
          "function yet. Qt's "
          "'QIORing::GenericRequestType::getOrInitializeExtra': a template: "
          "a pattern and no single function.")

    @staticmethod
    def initializeStorage(*__, **_) -> Never:
      """
      Qt's 'QIORing::GenericRequestType::initializeStorage': a template: a
      pattern and no single function.
      """
      raise NotImplementedError(
          "'QIORing.GenericRequestType.initializeStorage' has no cute "
          "function yet. Qt's "
          "'QIORing::GenericRequestType::initializeStorage': a template: a "
          "pattern and no single function.")

    @staticmethod
    def requestData(*__, **_) -> Never:
      """
      Qt's 'QIORing::GenericRequestType::requestData': a template: a pattern
      and no single function.
      """
      raise NotImplementedError(
          "'QIORing.GenericRequestType.requestData' has no cute function "
          "yet. Qt's 'QIORing::GenericRequestType::requestData': a "
          "template: a pattern and no single function.")

    @staticmethod
    def takeRequestData(*__, **_) -> Never:
      """
      Qt's 'QIORing::GenericRequestType::takeRequestData': a template: a
      pattern and no single function.
      """
      raise NotImplementedError(
          "'QIORing.GenericRequestType.takeRequestData' has no cute "
          "function yet. Qt's "
          "'QIORing::GenericRequestType::takeRequestData': a template: a "
          "pattern and no single function.")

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
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN7QIORing14sharedInstanceEv')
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
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN7QIORing17supportsOperationEN9QtPrivate9OperationE',
        op.value)

  @staticmethod
  @overload(GenericRequestType, QFileDevice.FileError)
  def setFileErrorResult(
      req: GenericRequestType,
      error: QFileDevice.FileError,
  ) -> None:
    """
    Calls Qt's 'void QIORing::setFileErrorResult(GenericRequestType &req,
    QFileDevice::FileError error)'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#setFileErrorResult

    Parameters
    ----------

    req : GenericRequestType
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    error : QFileDevice.FileError
      Passed on as its number.
    """
    #  void QIORing::setFileErrorResult(GenericRequestType &req,
    #      QFileDevice::FileError error)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN7QIORing18setFileErrorResultERNS_18GenericRequestTypeEN11'
        'QFileDevice9FileErrorE', CuteMixin._addressOf(req), error.value)

  @staticmethod
  @overload(GenericRequestType, QFileDevice.FileError)
  def finishRequestWithError(
      req: GenericRequestType,
      error: QFileDevice.FileError,
  ) -> None:
    """
    Calls Qt's 'void QIORing::finishRequestWithError(GenericRequestType &req,
    QFileDevice::FileError error)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qioring.html#finishRequestWithError

    Parameters
    ----------

    req : GenericRequestType
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    error : QFileDevice.FileError
      Passed on as its number.
    """
    #  void QIORing::finishRequestWithError(GenericRequestType &req,
    #      QFileDevice::FileError error)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN7QIORing22finishRequestWithErrorERNS_18GenericRequestType'
        'EN11QFileDevice9FileErrorE', CuteMixin._addressOf(req), error.value)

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
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QIORing15isResultFailureEi', result)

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
  submissionQueue = Field()
  submissionQueueEntries = Field()
  completionQueueEntries = Field()
  sqHead = Field()
  sqIndexMask = Field()
  cqTail = Field()
  cqIndexMask = Field()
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

  @submissionQueue.GET
  def _getSubmissionQueue(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QIORing::submissionQueue'.
    """
    #  reads the data member void * QIORing::submissionQueue
    return self.uglySide.call('ritual_get_7QIORing15submissionQueue')

  @submissionQueueEntries.GET
  def _getSubmissionQueueEntries(self) -> Optional[int]:
    """
    Reads Qt's data member 'io_uring_sqe * QIORing::submissionQueueEntries'.
    """
    #  reads the data member io_uring_sqe * QIORing::submissionQueueEntries
    return self.uglySide.call('ritual_get_7QIORing22submissionQueueEntries')

  @completionQueueEntries.GET
  def _getCompletionQueueEntries(self) -> Optional[int]:
    """
    Reads Qt's data member 'const io_uring_cqe *
    QIORing::completionQueueEntries'.
    """
    #  reads the data member const io_uring_cqe *
    #      QIORing::completionQueueEntries
    return self.uglySide.call('ritual_get_7QIORing22completionQueueEntries')

  @sqHead.GET
  def _getSqHead(self) -> Optional[int]:
    """
    Reads Qt's data member 'const quint32 * QIORing::sqHead'.
    """
    #  reads the data member const quint32 * QIORing::sqHead
    return self.uglySide.call('ritual_get_7QIORing6sqHead')

  @sqIndexMask.GET
  def _getSqIndexMask(self) -> Optional[int]:
    """
    Reads Qt's data member 'const quint32 * QIORing::sqIndexMask'.
    """
    #  reads the data member const quint32 * QIORing::sqIndexMask
    return self.uglySide.call('ritual_get_7QIORing11sqIndexMask')

  @cqTail.GET
  def _getCqTail(self) -> Optional[int]:
    """
    Reads Qt's data member 'const quint32 * QIORing::cqTail'.
    """
    #  reads the data member const quint32 * QIORing::cqTail
    return self.uglySide.call('ritual_get_7QIORing6cqTail')

  @cqIndexMask.GET
  def _getCqIndexMask(self) -> Optional[int]:
    """
    Reads Qt's data member 'const quint32 * QIORing::cqIndexMask'.
    """
    #  reads the data member const quint32 * QIORing::cqIndexMask
    return self.uglySide.call('ritual_get_7QIORing11cqIndexMask')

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
    self._noteCreation(QIORing, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QIORingC1Ejj', submissionQueueSize,
        completionQueueSize))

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

  @overload(int, QDeadlineTimer)
  @overload(NoneType, QDeadlineTimer)
  def waitForRequest(
      self,
      handle: Optional[int],
      deadline: QDeadlineTimer,
  ) -> bool:
    """
    Calls Qt's 'bool QIORing::waitForRequest(RequestHandle handle,
    QDeadlineTimer deadline)'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#waitForRequest

    Parameters
    ----------

    handle : Optional[int]
      The address of a 'RequestHandleTag', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    deadline : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool QIORing::waitForRequest(RequestHandle handle, QDeadlineTimer
    #      deadline)
    return self.uglySide.call(
        'ritual_ZN7QIORing14waitForRequestEPNS_16RequestHandleTagE14QDeadli'
        'neTimer',
        handle, self._valueOf(deadline),
    )

  def initializeIORing(self) -> bool:
    """
    Calls Qt's 'bool QIORing::initializeIORing()'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#initializeIORing
    """
    #  bool QIORing::initializeIORing()
    return self.uglySide.call('ritual_ZN7QIORing16initializeIORingEv')

  @overload(GenericRequestType)
  def queueRequestInternal(
      self,
      request: GenericRequestType,
  ) -> QueuedRequestStatus:
    """
    Calls Qt's 'QueuedRequestStatus
    QIORing::queueRequestInternal(GenericRequestType &request)'.

    Qt's own words: https://doc.qt.io/qt-6/qioring.html#queueRequestInternal

    Parameters
    ----------

    request : GenericRequestType
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QueuedRequestStatus
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QueuedRequestStatus(number)' gives.
    """
    #  QueuedRequestStatus QIORing::queueRequestInternal(GenericRequestType
    #      &request)
    return QIORing.QueuedRequestStatus(self.uglySide.call(
        'ritual_ZN7QIORing20queueRequestInternalERNS_18GenericRequestTypeE',
        self._addressOf(request),
    ))

  @overload(GenericRequestType, ReadWriteStatus)
  @overload(NoneType, ReadWriteStatus)
  def finalizeReadWriteCompletion(
      self,
      request: Optional[GenericRequestType],
      rwstatus: ReadWriteStatus,
  ) -> None:
    """
    Calls Qt's 'void QIORing::finalizeReadWriteCompletion(GenericRequestType
    *request, ReadWriteStatus rwstatus)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qioring.html#finalizeReadWriteCompletion

    Parameters
    ----------

    request : Optional[GenericRequestType]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rwstatus : ReadWriteStatus
      Passed on as its number.
    """
    #  void QIORing::finalizeReadWriteCompletion(GenericRequestType *request,
    #      ReadWriteStatus rwstatus)
    self.uglySide.call(
        'ritual_ZN7QIORing27finalizeReadWriteCompletionEPNS_18GenericReques'
        'tTypeENS_15ReadWriteStatusE',
        self._addressOf(request), rwstatus.value,
    )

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
      setResult)': takes a type Python has no way to hand over yet.
    - Qt's 'QIORing::handleReadCompletion': a template: a pattern and no
      single function.
    """
    raise NotImplementedError(
        "'QIORing.handleReadCompletion' has no cute function yet. Qt's "
        "'ReadWriteStatus QIORing::handleReadCompletion(size_t value, "
        "QSpan<std::byte> *destinations, void *voidExtra, SetResultFn "
        "setResult)': takes a type Python has no way to hand over yet. Qt's "
        "'QIORing::handleReadCompletion': a template: a pattern and no "
        "single function.")

  @staticmethod
  def handleWriteCompletion(*__, **_) -> Never:
    """
    - Qt's 'ReadWriteStatus QIORing::handleWriteCompletion(size_t value,
      const QSpan<const std::byte> *sources, void *voidExtra, SetResultFn
      setResult)': takes a type Python has no way to hand over yet.
    - Qt's 'QIORing::handleWriteCompletion': a template: a pattern and no
      single function.
    """
    raise NotImplementedError(
        "'QIORing.handleWriteCompletion' has no cute function yet. Qt's "
        "'ReadWriteStatus QIORing::handleWriteCompletion(size_t value, "
        "const QSpan<const std::byte> *sources, void *voidExtra, "
        "SetResultFn setResult)': takes a type Python has no way to hand "
        "over yet. Qt's 'QIORing::handleWriteCompletion': a template: a "
        "pattern and no single function.")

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
    code in Qt's source does not compile apart from its file: function
    'getVectoredOpAddressAndSize<QSpan<std::byte>>' with deduced return type
    cannot be used before it is defined.
    """
    raise NotImplementedError(
        "'QIORing.prepareRequest' has no cute function yet. Qt's "
        "'RequestPrepResult QIORing::prepareRequest(io_uring_sqe *sqe, "
        "GenericRequestType &request)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "function 'getVectoredOpAddressAndSize<QSpan<std::byte>>' with "
        "deduced return type cannot be used before it is defined.")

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
