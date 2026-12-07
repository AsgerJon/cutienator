"""
QFutureInterfaceBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qfutureinterface.h, Qt 6.12.0. Changes made here are lost, save
#  '_keepForContinuation', 'setContinuation', written by hand on
#  2026-12-06, and 'get', written by hand on 2026-12-07 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional, Tuple

  from . import (QException, QFutureInterfaceBasePrivate, QMutex, QObject,
                 QRunnable, QThreadPool, QVariant)
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QException = WAIT['QException']
  QRunnable = WAIT['QRunnable']
  QThreadPool = WAIT['QThreadPool']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFutureInterfaceBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFutureInterfaceBase: a plain Python object standing
  in front of one C++ QFutureInterfaceBase.

  C++ hands a QFutureInterfaceBase around as a copy, so every C++
  QFutureInterfaceBase behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFutureInterfaceBase that has a ritual and that
  Python can call so far, 67 names in all: 'reportStarted', 'reportFinished',
  'reportCanceled', 'reportException', 'reportResultsReady', 'setRunnable',
  'setThreadPool', 'threadPool', 'setFilterMode', 'setProgressRange',
  'progressMinimum', 'progressMaximum', 'isProgressUpdateNeeded',
  'setProgressValue', 'progressValue', 'setProgressValueAndText',
  'progressText', 'setExpectedResultCount', 'expectedResultCount',
  'resultCount', 'queryState', 'isRunning', 'isStarted', 'isCanceled',
  'isFinished', 'isPaused', 'setPaused', 'togglePaused', 'isSuspending',
  'isSuspended', 'isThrottled', 'isResultReadyAt', 'isValid', 'loadState',
  'cancel', 'cancelAndFinish', 'cancelChain',
  'setAddResultsIfCanceledEnabled', 'isAddResultsIfCanceledEnabled',
  'setSuspended', 'toggleSuspended', 'reportSuspended', 'setThrottled',
  'waitForFinished', 'waitForNextResult', 'waitForResult', 'waitForResume',
  'suspendIfRequested', 'mutex', 'hasException', 'exceptionStore',
  'resultStoreBase', '__eq__', '__ne__', 'swap', 'isChainCanceled', 'refT',
  'derefT', 'reset', 'rethrowPossibleException', 'setContinuation',
  'cleanContinuation', 'runContinuation', 'setLaunchAsync', 'launchAsync',
  'isRunningOrPending', 'get'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QFutureInterfaceBase that Python can
  read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFutureInterfaceBase::QFutureInterfaceBase(QFutureInterfaceBase
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QFutureInterfaceBase &QFutureInterfaceBase::operator=(const
    QFutureInterfaceBase &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QFutureInterfaceBase
    &QFutureInterfaceBase::operator=(QFutureInterfaceBase &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QFutureInterfaceBase::~QFutureInterfaceBase()': the destructor:
    Python removes its C++ QFutureInterfaceBase by it, and has no other use
    for it.
  - Qt's 'void QFutureInterfaceBase::reportException(std::exception_ptr e)':
    takes a type Python has no way to hand over yet.
  - Qt's 'const QtPrivate::ResultStoreBase
    &QFutureInterfaceBase::resultStoreBase() const': takes in Python what
    'QtPrivate::ResultStoreBase &QFutureInterfaceBase::resultStoreBase()'
    takes.

  What has no ritual
  ------------------

  1 of the 78 functions Qt declares: 1 a template, 'get', which is
  written by hand all the same, on the ritual of Qt's copy constructor.

  What to expect
  --------------

  - The C++ QFutureInterfaceBase is created at the first use, not by
    'QFutureInterfaceBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFutureInterfaceBase back gives a copy the ritual
    made for Python, in a new cute QFutureInterfaceBase.
  - Qt's functions taking a callback, both forms of 'setContinuation', are
    written by hand, on rituals written by hand: any callable of Python,
    held as long as Qt keeps it, called with the future that finished (a
    cute QFutureInterfaceBase), or with nothing in the form with a
    context; what it raises is raised where Python next comes back from
    Qt.
  - Qt's function template 'get' takes a cute 'QFuture' of any type, and
    gives a copy of its state, a new cute QFutureInterfaceBase.
  """

  #  The enums Qt writes inside QFutureInterfaceBase, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class CancelMode(CuteNum, scoped=True):
    """
    The enum 'QFutureInterfaceBase::CancelMode' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    CancelOnly = Kee[int](0)
    CancelAndFinish = Kee[int](1)

  class ContinuationType(CuteNum, scoped=True):
    """
    The enum 'QFutureInterfaceBase::ContinuationType' of Qt, with the 4 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Unknown = Kee[int](0)
    Then = Kee[int](1)
    OnFailed = Kee[int](2)
    OnCanceled = Kee[int](3)

  class State(CuteNum):
    """
    The enum 'QFutureInterfaceBase::State' of Qt, with the 9 names Qt gives
    in it.
    """

    NoState = Kee[int](0)
    Running = Kee[int](1)
    Started = Kee[int](2)
    Finished = Kee[int](4)
    Canceled = Kee[int](8)
    Suspending = Kee[int](16)
    Suspended = Kee[int](32)
    Throttled = Kee[int](64)
    Pending = Kee[int](128)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFutureInterfaceBase'

  #  What C++ makes a QFutureInterfaceBase of, unasked, where a
  #  QFutureInterfaceBase is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QFutureInterfaceBase is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QFutureInterfaceBase.State',)

  #  Qt's '~QFutureInterfaceBase()'. Naming it makes this a value class:
  #  Python owns every C++ QFutureInterfaceBase behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QFutureInterfaceBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFutureInterfaceBase, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QFutureInterfaceBasePrivate]:
    """
    Reads Qt's data member 'QFutureInterfaceBasePrivate *
    QFutureInterfaceBase::d'.
    """
    #  reads the data member QFutureInterfaceBasePrivate *
    #      QFutureInterfaceBase::d
    address = self.uglySide.call('ritual_get_20QFutureInterfaceBase1d')
    from . import QFutureInterfaceBasePrivate
    return QFutureInterfaceBasePrivate._cuteAt(address)

  def threadPool(self) -> Optional[QThreadPool]:
    """
    Calls Qt's 'QThreadPool *QFutureInterfaceBase::threadPool() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#threadPool

    Returns
    -------

    Optional[QThreadPool]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QThreadPool *QFutureInterfaceBase::threadPool() const
    address = self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase10threadPoolEv',
    )
    from . import QThreadPool
    return QThreadPool._cuteAt(address)

  def progressMinimum(self) -> int:
    """
    Calls Qt's 'int QFutureInterfaceBase::progressMinimum() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#progressMinimum
    """
    #  int QFutureInterfaceBase::progressMinimum() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase15progressMinimumEv',
    )

  def progressMaximum(self) -> int:
    """
    Calls Qt's 'int QFutureInterfaceBase::progressMaximum() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#progressMaximum
    """
    #  int QFutureInterfaceBase::progressMaximum() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase15progressMaximumEv',
    )

  def isProgressUpdateNeeded(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isProgressUpdateNeeded() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#isProgressUpdateNeeded
    """
    #  bool QFutureInterfaceBase::isProgressUpdateNeeded() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase22isProgressUpdateNeededEv',
    )

  def progressValue(self) -> int:
    """
    Calls Qt's 'int QFutureInterfaceBase::progressValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#progressValue
    """
    #  int QFutureInterfaceBase::progressValue() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase13progressValueEv',
    )

  def progressText(self) -> str:
    """
    Calls Qt's 'QString QFutureInterfaceBase::progressText() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#progressText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFutureInterfaceBase::progressText() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase12progressTextEv',
    )

  def resultCount(self) -> int:
    """
    Calls Qt's 'int QFutureInterfaceBase::resultCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#resultCount
    """
    #  int QFutureInterfaceBase::resultCount() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase11resultCountEv',
    )

  @overload(State)
  def queryState(self, state: State) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::queryState(State state) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#queryState

    Parameters
    ----------

    state : State
      Passed on as its number.
    """
    #  bool QFutureInterfaceBase::queryState(State state) const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase10queryStateENS_5StateE',
        state.value,
    )

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isRunning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#isRunning
    """
    #  bool QFutureInterfaceBase::isRunning() const
    return self.uglySide.call('ritual_ZNK20QFutureInterfaceBase9isRunningEv')

  def isStarted(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isStarted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#isStarted
    """
    #  bool QFutureInterfaceBase::isStarted() const
    return self.uglySide.call('ritual_ZNK20QFutureInterfaceBase9isStartedEv')

  def isCanceled(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isCanceled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#isCanceled
    """
    #  bool QFutureInterfaceBase::isCanceled() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase10isCanceledEv',
    )

  def isFinished(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isFinished() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#isFinished
    """
    #  bool QFutureInterfaceBase::isFinished() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase10isFinishedEv',
    )

  def isPaused(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isPaused() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfutureinterfacebase.html#isPaused
    """
    #  bool QFutureInterfaceBase::isPaused() const
    return self.uglySide.call('ritual_ZNK20QFutureInterfaceBase8isPausedEv')

  def isSuspending(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isSuspending() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#isSuspending
    """
    #  bool QFutureInterfaceBase::isSuspending() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase12isSuspendingEv',
    )

  def isSuspended(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isSuspended() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#isSuspended
    """
    #  bool QFutureInterfaceBase::isSuspended() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase11isSuspendedEv',
    )

  def isThrottled(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isThrottled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#isThrottled
    """
    #  bool QFutureInterfaceBase::isThrottled() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase11isThrottledEv',
    )

  @overload(int)
  def isResultReadyAt(self, index: int) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isResultReadyAt(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#isResultReadyAt

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QFutureInterfaceBase::isResultReadyAt(int index) const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase15isResultReadyAtEi', index,
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfutureinterfacebase.html#isValid
    """
    #  bool QFutureInterfaceBase::isValid() const
    return self.uglySide.call('ritual_ZNK20QFutureInterfaceBase7isValidEv')

  def loadState(self) -> int:
    """
    Calls Qt's 'int QFutureInterfaceBase::loadState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#loadState
    """
    #  int QFutureInterfaceBase::loadState() const
    return self.uglySide.call('ritual_ZNK20QFutureInterfaceBase9loadStateEv')

  def isAddResultsIfCanceledEnabled(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isAddResultsIfCanceledEnabled()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html
    """
    #  bool QFutureInterfaceBase::isAddResultsIfCanceledEnabled() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase29isAddResultsIfCanceledEnabledEv',
    )

  def mutex(self) -> Optional[QMutex]:
    """
    Calls Qt's 'QMutex &QFutureInterfaceBase::mutex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfutureinterfacebase.html#mutex

    Returns
    -------

    Optional[QMutex]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QMutex &QFutureInterfaceBase::mutex() const
    address = self.uglySide.call('ritual_ZNK20QFutureInterfaceBase5mutexEv')
    from . import QMutex
    return QMutex._cuteAt(address)

  def hasException(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::hasException() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#hasException
    """
    #  bool QFutureInterfaceBase::hasException() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase12hasExceptionEv',
    )

  def isChainCanceled(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isChainCanceled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#isChainCanceled
    """
    #  bool QFutureInterfaceBase::isChainCanceled() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase15isChainCanceledEv',
    )

  def refT(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::refT() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfutureinterfacebase.html#refT
    """
    #  bool QFutureInterfaceBase::refT() const
    return self.uglySide.call('ritual_ZNK20QFutureInterfaceBase4refTEv')

  def derefT(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::derefT() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfutureinterfacebase.html#derefT
    """
    #  bool QFutureInterfaceBase::derefT() const
    return self.uglySide.call('ritual_ZNK20QFutureInterfaceBase6derefTEv')

  def launchAsync(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::launchAsync() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#launchAsync
    """
    #  bool QFutureInterfaceBase::launchAsync() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase11launchAsyncEv',
    )

  def isRunningOrPending(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::isRunningOrPending() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#isRunningOrPending
    """
    #  bool QFutureInterfaceBase::isRunningOrPending() const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBase18isRunningOrPendingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QFutureInterfaceBasePrivate) -> None:
    """
    Writes Qt's data member 'QFutureInterfaceBasePrivate *
    QFutureInterfaceBase::d'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QFutureInterfaceBasePrivate
    if not isinstance(value, (QFutureInterfaceBasePrivate, NoneType)):
      raise TypeException('d', value, QFutureInterfaceBasePrivate, NoneType)
    #  writes the data member QFutureInterfaceBasePrivate *
    #      QFutureInterfaceBase::d
    self.uglySide.call(
        'ritual_set_20QFutureInterfaceBase1d', self._addressOf(value),
    )

  @overload(QRunnable)
  @overload(NoneType)
  def setRunnable(self, runnable: Optional[QRunnable]) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::setRunnable(QRunnable *runnable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setRunnable

    Parameters
    ----------

    runnable : Optional[QRunnable]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFutureInterfaceBase::setRunnable(QRunnable *runnable)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase11setRunnableEP9QRunnable',
        self._addressOf(runnable, 'QRunnable'),
    )

  @overload(QThreadPool)
  @overload(NoneType)
  def setThreadPool(self, pool: Optional[QThreadPool]) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::setThreadPool(QThreadPool *pool)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setThreadPool

    Parameters
    ----------

    pool : Optional[QThreadPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFutureInterfaceBase::setThreadPool(QThreadPool *pool)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase13setThreadPoolEP11QThreadPool',
        self._addressOf(pool),
    )

  @overload(bool)
  def setFilterMode(self, enable: bool) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::setFilterMode(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setFilterMode

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QFutureInterfaceBase::setFilterMode(bool enable)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase13setFilterModeEb', enable,
    )

  @overload(int, int)
  def setProgressRange(self, minimum: int, maximum: int) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::setProgressRange(int minimum, int
    maximum)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setProgressRange

    Parameters
    ----------

    minimum : int
      Passed on as it is.

    maximum : int
      Passed on as it is.
    """
    #  void QFutureInterfaceBase::setProgressRange(int minimum, int maximum)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase16setProgressRangeEii',
        minimum, maximum,
    )

  @overload(int)
  def setProgressValue(self, progressValue: int) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::setProgressValue(int
    progressValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setProgressValue

    Parameters
    ----------

    progressValue : int
      Passed on as it is.
    """
    #  void QFutureInterfaceBase::setProgressValue(int progressValue)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase16setProgressValueEi', progressValue,
    )

  @overload(int, str)
  def setProgressValueAndText(
      self,
      progressValue: int,
      progressText: str,
  ) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::setProgressValueAndText(int
    progressValue, const QString &progressText)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setProgressValueAndText

    Parameters
    ----------

    progressValue : int
      Passed on as it is.

    progressText : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFutureInterfaceBase::setProgressValueAndText(int progressValue,
    #      const QString &progressText)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase23setProgressValueAndTextEiRK7QStri'
        'ng',
        progressValue, progressText,
    )

  @overload(int)
  def setExpectedResultCount(self, resultCount: int) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::setExpectedResultCount(int
    resultCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setExpectedResultCount

    Parameters
    ----------

    resultCount : int
      Passed on as it is.
    """
    #  void QFutureInterfaceBase::setExpectedResultCount(int resultCount)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase22setExpectedResultCountEi',
        resultCount,
    )

  @overload(bool)
  def setPaused(self, paused: bool) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::setPaused(bool paused)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setPaused

    Parameters
    ----------

    paused : bool
      Passed on as it is.
    """
    #  void QFutureInterfaceBase::setPaused(bool paused)
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase9setPausedEb', paused)

  @overload(bool)
  def setAddResultsIfCanceledEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void
    QFutureInterfaceBase::setAddResultsIfCanceledEnabled(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QFutureInterfaceBase::setAddResultsIfCanceledEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase30setAddResultsIfCanceledEnabledEb',
        enable,
    )

  @overload(bool)
  def setSuspended(self, suspend: bool) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::setSuspended(bool suspend)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setSuspended

    Parameters
    ----------

    suspend : bool
      Passed on as it is.
    """
    #  void QFutureInterfaceBase::setSuspended(bool suspend)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase12setSuspendedEb', suspend,
    )

  @overload(bool)
  def setThrottled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::setThrottled(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setThrottled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QFutureInterfaceBase::setThrottled(bool enable)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase12setThrottledEb', enable,
    )

  @overload(bool)
  def setLaunchAsync(self, value: bool) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::setLaunchAsync(bool value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setLaunchAsync

    Parameters
    ----------

    value : bool
      Passed on as it is.
    """
    #  void QFutureInterfaceBase::setLaunchAsync(bool value)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase14setLaunchAsyncEb', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFutureInterfaceBase:
    """
    Gives a new QFutureInterfaceBase made by Qt's copy constructor: a C++
    QFutureInterfaceBase of its own, which Python owns, holding what this one
    holds.
    """
    return QFutureInterfaceBase(self)

  def __deepcopy__(self, memo: dict) -> QFutureInterfaceBase:
    """As '__copy__': C++ copies a QFutureInterfaceBase whole."""
    return QFutureInterfaceBase(self)

  @overload(THIS)
  def __eq__(self, other: QFutureInterfaceBase) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::operator==(const
    QFutureInterfaceBase &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#operator==

    Parameters
    ----------

    other : QFutureInterfaceBase
      Passed on as a value: Qt reads the C++ QFutureInterfaceBase, which
      stays Python's own.
    """
    #  bool QFutureInterfaceBase::operator==(const QFutureInterfaceBase
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBaseeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QFutureInterfaceBase) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::operator!=(const
    QFutureInterfaceBase &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#operator!=

    Parameters
    ----------

    other : QFutureInterfaceBase
      Passed on as a value: Qt reads the C++ QFutureInterfaceBase, which
      stays Python's own.
    """
    #  bool QFutureInterfaceBase::operator!=(const QFutureInterfaceBase
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK20QFutureInterfaceBaseneERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(State)
  def __init__(self, initialState: State = State.NoState) -> None:
    """
    Notes what was given, for Qt's
    'QFutureInterfaceBase::QFutureInterfaceBase(State initialState)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#QFutureInterfaceBase

    Parameters
    ----------

    initialState : State
      Passed on as its number. May be left out, as in Qt: it is then
      State.NoState.
    """
    #  QFutureInterfaceBase::QFutureInterfaceBase(State initialState)
    self._noteCreation(QFutureInterfaceBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QFutureInterfaceBaseC1ENS_5StateE',
        initialState.value,
    ))

  @overload(THIS)
  def __init__(self, other: QFutureInterfaceBase) -> None:
    """
    Notes what was given, for Qt's
    'QFutureInterfaceBase::QFutureInterfaceBase(const QFutureInterfaceBase
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#QFutureInterfaceBase

    Parameters
    ----------

    other : QFutureInterfaceBase
      Passed on as a value: Qt reads the C++ QFutureInterfaceBase, which
      stays Python's own.
    """
    #  QFutureInterfaceBase::QFutureInterfaceBase(const QFutureInterfaceBase
    #      &other)
    self._noteCreation(QFutureInterfaceBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QFutureInterfaceBaseC1ERKS_',
        self._valueOf(other),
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

  def reportStarted(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::reportStarted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#reportStarted
    """
    #  void QFutureInterfaceBase::reportStarted()
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase13reportStartedEv')

  def reportFinished(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::reportFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#reportFinished
    """
    #  void QFutureInterfaceBase::reportFinished()
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase14reportFinishedEv')

  def reportCanceled(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::reportCanceled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#reportCanceled
    """
    #  void QFutureInterfaceBase::reportCanceled()
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase14reportCanceledEv')

  @overload(QException)
  def reportException(self, e: QException) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::reportException(const QException
    &e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#reportException

    Parameters
    ----------

    e : QException
      Passed on as a value: Qt reads the C++ QException, which stays Python's
      own.
    """
    #  void QFutureInterfaceBase::reportException(const QException &e)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase15reportExceptionERK10QException',
        self._valueOf(e),
    )

  @overload(int, int)
  def reportResultsReady(self, beginIndex: int, endIndex: int) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::reportResultsReady(int beginIndex,
    int endIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#reportResultsReady

    Parameters
    ----------

    beginIndex : int
      Passed on as it is.

    endIndex : int
      Passed on as it is.
    """
    #  void QFutureInterfaceBase::reportResultsReady(int beginIndex, int
    #      endIndex)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase18reportResultsReadyEii',
        beginIndex, endIndex,
    )

  def expectedResultCount(self) -> int:
    """
    Calls Qt's 'int QFutureInterfaceBase::expectedResultCount()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#expectedResultCount
    """
    #  int QFutureInterfaceBase::expectedResultCount()
    return self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase19expectedResultCountEv',
    )

  def togglePaused(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::togglePaused()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#togglePaused
    """
    #  void QFutureInterfaceBase::togglePaused()
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase12togglePausedEv')

  @overload()
  def cancel(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::cancel()'.

    Qt's own words: https://doc.qt.io/qt-6/qfutureinterfacebase.html#cancel
    """
    #  void QFutureInterfaceBase::cancel()
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase6cancelEv')

  @overload(CancelMode)
  def cancel(self, mode: CancelMode) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::cancel(CancelMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qfutureinterfacebase.html#cancel

    Parameters
    ----------

    mode : CancelMode
      Passed on as its number.
    """
    #  void QFutureInterfaceBase::cancel(CancelMode mode)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase6cancelENS_10CancelModeE',
        mode.value,
    )

  def cancelAndFinish(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::cancelAndFinish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#cancelAndFinish
    """
    #  void QFutureInterfaceBase::cancelAndFinish()
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase15cancelAndFinishEv')

  @overload()
  def cancelChain(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::cancelChain()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#cancelChain
    """
    #  void QFutureInterfaceBase::cancelChain()
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase11cancelChainEv')

  @overload(CancelMode)
  def cancelChain(self, mode: CancelMode) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::cancelChain(CancelMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#cancelChain

    Parameters
    ----------

    mode : CancelMode
      Passed on as its number.
    """
    #  void QFutureInterfaceBase::cancelChain(CancelMode mode)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase11cancelChainENS_10CancelModeE',
        mode.value,
    )

  def toggleSuspended(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::toggleSuspended()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#toggleSuspended
    """
    #  void QFutureInterfaceBase::toggleSuspended()
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase15toggleSuspendedEv')

  def reportSuspended(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::reportSuspended() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#reportSuspended
    """
    #  void QFutureInterfaceBase::reportSuspended() const
    self.uglySide.call('ritual_ZNK20QFutureInterfaceBase15reportSuspendedEv')

  def waitForFinished(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::waitForFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#waitForFinished
    """
    #  void QFutureInterfaceBase::waitForFinished()
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase15waitForFinishedEv')

  def waitForNextResult(self) -> bool:
    """
    Calls Qt's 'bool QFutureInterfaceBase::waitForNextResult()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#waitForNextResult
    """
    #  bool QFutureInterfaceBase::waitForNextResult()
    return self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase17waitForNextResultEv',
    )

  @overload(int)
  def waitForResult(self, resultIndex: int) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::waitForResult(int resultIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#waitForResult

    Parameters
    ----------

    resultIndex : int
      Passed on as it is.
    """
    #  void QFutureInterfaceBase::waitForResult(int resultIndex)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase13waitForResultEi', resultIndex,
    )

  def waitForResume(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::waitForResume()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#waitForResume
    """
    #  void QFutureInterfaceBase::waitForResume()
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase13waitForResumeEv')

  def suspendIfRequested(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::suspendIfRequested()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#suspendIfRequested
    """
    #  void QFutureInterfaceBase::suspendIfRequested()
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase18suspendIfRequestedEv',
    )

  def exceptionStore(self) -> Optional[QtPrivate.ExceptionStore]:
    """
    Calls Qt's 'QtPrivate::ExceptionStore
    &QFutureInterfaceBase::exceptionStore()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#exceptionStore

    Returns
    -------

    Optional[QtPrivate.ExceptionStore]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QtPrivate::ExceptionStore &QFutureInterfaceBase::exceptionStore()
    address = self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase14exceptionStoreEv',
    )
    return QtPrivate.ExceptionStore._cuteAt(address)

  def resultStoreBase(self) -> Optional[QtPrivate.ResultStoreBase]:
    """
    Calls Qt's 'QtPrivate::ResultStoreBase
    &QFutureInterfaceBase::resultStoreBase()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#resultStoreBase

    Returns
    -------

    Optional[QtPrivate.ResultStoreBase]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QtPrivate::ResultStoreBase &QFutureInterfaceBase::resultStoreBase()
    address = self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase15resultStoreBaseEv',
    )
    return QtPrivate.ResultStoreBase._cuteAt(address)

  @overload(THIS)
  def swap(self, other: QFutureInterfaceBase) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::swap(QFutureInterfaceBase
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qfutureinterfacebase.html#swap

    Parameters
    ----------

    other : QFutureInterfaceBase
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QFutureInterfaceBase::swap(QFutureInterfaceBase &other)
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase4swapERS_', self._addressOf(other),
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qfutureinterfacebase.html#reset
    """
    #  void QFutureInterfaceBase::reset()
    self.uglySide.call('ritual_ZN20QFutureInterfaceBase5resetEv')

  def rethrowPossibleException(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::rethrowPossibleException()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#rethrowPossibleException
    """
    #  void QFutureInterfaceBase::rethrowPossibleException()
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase24rethrowPossibleExceptionEv',
    )

  def cleanContinuation(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::cleanContinuation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#cleanContinuation
    """
    #  void QFutureInterfaceBase::cleanContinuation()
    self.uglySide.call(
        'ritual_ZN20QFutureInterfaceBase17cleanContinuationEv',
    )

  def runContinuation(self) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBase::runContinuation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#runContinuation
    """
    #  void QFutureInterfaceBase::runContinuation() const
    self.uglySide.call('ritual_ZNK20QFutureInterfaceBase15runContinuationEv')

  @staticmethod
  @overload(WAIT['QFuture'])
  def get(future: QFuture) -> QFutureInterfaceBase:
    """
    Calls Qt's 'template <typename T> static QFutureInterfaceBase
    QFutureInterfaceBase::get(const QFuture<T> &future)', a function
    template, for the T of 'future': a QFuture of any type, whose type it
    tells itself. Qt gives 'future.d', the state of the future, as a copy,
    which shares it. Written by hand on 2026-12-07, on Qt's copy
    constructor of QFutureInterfaceBase: the cute QFuture holds a copy of
    the state already, made by Qt's 'get' for its T, and the copy given is
    made of that one.

    Qt's own words: https://doc.qt.io/qt-6/qfutureinterfacebase.html#get

    Parameters
    ----------

    future : QFuture
      The future, of any type.

    Returns
    -------

    QFutureInterfaceBase
      A new cute QFutureInterfaceBase around the copy, which Python owns.
    """
    #  template <typename T> static QFutureInterfaceBase
    #      QFutureInterfaceBase::get(const QFuture<T> &future)
    #      { return future.d; }
    state = future._futureState()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN20QFutureInterfaceBaseC1ERKS_',
        state.uglySide.getAddress(),
    )
    return QFutureInterfaceBase._cuteOwning(address)

  @overload(object, object, ContinuationType)
  def setContinuation(
      self,
      func: Callable[[QFutureInterfaceBase], Any],
      continuationFutureData: Optional[QFutureInterfaceBasePrivate],
      type: ContinuationType,
  ) -> None:
    """
    Has a function of Python run once this future has finished, as Qt's
    'void QFutureInterfaceBase::setContinuation(std::function<void (const
    QFutureInterfaceBase &)> func, void *continuationFutureData,
    ContinuationType type)' does with a function of C++:
    'future.setContinuation(function, None,
    QFutureInterfaceBase.ContinuationType.Then)'. Written by hand: a
    ritual written by hand hands Qt a functor of C++ that calls the
    function of Python.

    Qt calls the function with the future that finished, a cute
    QFutureInterfaceBase Python owns standing for it (C++ copies of a
    QFutureInterfaceBase share the one future), from 'runContinuation'
    in the thread that runs that, or at once, here, where the future has
    finished already. What it raises is kept by 'Rituals.keepException'
    and raised where Python next comes back from Qt. Qt keeps the
    function until 'cleanContinuation', until another one is set (Qt
    warns then), or until the last QFutureInterfaceBase of the future
    goes, and Python holds it exactly as long.

    'continuationFutureData' is the data of the future the function
    goes on to, Qt's 'd' of it, which Qt links to this one so that
    'cancelChain' reaches it, and 'type' says what kind of step it is;
    None links none.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setContinuation

    Parameters
    ----------

    func : Callable[[QFutureInterfaceBase], Any]
      The function, called with one argument. What it gives back is not
      used.

    continuationFutureData : Optional[QFutureInterfaceBasePrivate]
      The data of the future that goes on from here, as the 'd' of its
      QFutureInterfaceBase; or None, C++'s nullptr, for none.

    type : ContinuationType
      Passed on as its number. Qt asserts it is not 'Unknown' where
      'continuationFutureData' is given.

    Raises
    ------

    TypeException
      'func' cannot be called, or 'continuationFutureData' is neither
      None nor a QFutureInterfaceBasePrivate. Nothing reaches C++ then.

    TypeError
      'func' cannot be called with one argument. Nothing reaches C++
      then.

    ValueError
      'type' is 'Unknown' and 'continuationFutureData' is given, which Qt
      asserts is not so. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from . import QFutureInterfaceBasePrivate as Data
    if continuationFutureData is not None and not isinstance(
        continuationFutureData, Data):
      #  Checked here and not by the signature: the class is brought in
      #  by reading 'd', which a call reads after it has found this name.
      raise TypeException(
          'continuationFutureData', continuationFutureData, Data)
    unknown = QFutureInterfaceBase.ContinuationType.Unknown
    if continuationFutureData is not None and type is unknown:
      infoSpec = """Qt's 'QFutureInterfaceBase::setContinuation' asserts
      that the type of a continuation linked to the data of a future is
      not 'Unknown': 'Make sure to provide a correct continuation
      type!'."""
      raise ValueError(' '.join(infoSpec.split()))
    data = None
    if continuationFutureData is not None:
      data = CuteMixin._valueOf(continuationFutureData)
    call, drop, key = QFutureInterfaceBase._keepForContinuation(func, 1)
    try:
      #  void QFutureInterfaceBase::setContinuation(std::function<void
      #      (const QFutureInterfaceBase &)> func, void
      #      *continuationFutureData, ContinuationType type)
      self.uglySide.call(
          'ritual_cute_future_set_continuation', call,
          ctypes.cast(drop, ctypes.c_void_p).value, key, data, type.value,
      )
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      drop(key)
      raise

  @overload(WAIT['QObject'], object, WAIT['QVariant'], ContinuationType)
  def setContinuation(
      self,
      context: QObject,
      func: Callable[[], Any],
      continuationFuture: QVariant,
      type: ContinuationType,
  ) -> None:
    """
    Has a function of Python run in the thread of 'context' once this
    future has finished, as Qt's 'void
    QFutureInterfaceBase::setContinuation(const QObject *context,
    std::function<void ()> func, const QVariant &continuationFuture,
    ContinuationType type)' does with a function of C++:
    'future.setContinuation(window, function, QVariant(),
    QFutureInterfaceBase.ContinuationType.Then)'. Written by hand: a
    ritual written by hand hands Qt a functor of C++ that calls the
    function of Python.

    Qt calls the function with nothing, by a signal it connects to
    'context': at once where the future finishes in the thread of
    'context' (or has finished already), else from the loop of events of
    that thread. Not at all where 'context' is gone by then. What it
    raises is kept by 'Rituals.keepException' and raised where Python
    next comes back from Qt. Qt lets go of the function after the call,
    or when 'context' goes, and Python holds it exactly as long.

    'continuationFuture' holds the future the function goes on to, a
    QFutureInterface of some type, which Qt keeps as long as the
    function and links to this one as for the other form; an empty
    QVariant links none.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebase.html#setContinuation

    Parameters
    ----------

    context : QObject
      The object whose thread runs the function. Qt asserts there is
      one: None is refused.

    func : Callable[[], Any]
      The function, called with nothing. What it gives back is not
      used.

    continuationFuture : QVariant
      An empty QVariant, or one holding a QFutureInterface.

    type : ContinuationType
      Passed on as its number. Qt asserts it is not 'Unknown' where
      'continuationFuture' holds a future.

    Raises
    ------

    TypeException
      'func' cannot be called.

    TypeError
      'func' cannot be called with nothing, or 'continuationFuture'
      holds something other than a QFutureInterface, which Qt asserts is
      not so. Nothing reaches C++ then.

    ValueError
      'type' is 'Unknown' and 'continuationFuture' holds a future, which
      Qt asserts is not so. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    if continuationFuture.isValid():
      typeName = continuationFuture.typeName() or ''
      if not typeName.startswith('QFutureInterface'):
        infoSpec = """Qt's 'QFutureInterfaceBase::setContinuation' takes
        a QVariant holding a QFutureInterface, or an empty one, and
        reads what it holds as one: a QVariant holding a '%s' is
        refused."""
        raise TypeError(' '.join((infoSpec % typeName).split()))
      if type is QFutureInterfaceBase.ContinuationType.Unknown:
        infoSpec = """Qt's 'QFutureInterfaceBase::setContinuation' asserts
        that the type of a continuation linked to a future is not
        'Unknown': 'Make sure to provide a correct continuation
        type!'."""
        raise ValueError(' '.join(infoSpec.split()))
    call, drop, key = QFutureInterfaceBase._keepForContinuation(func, 0)
    try:
      #  void QFutureInterfaceBase::setContinuation(const QObject
      #      *context, std::function<void ()> func, const QVariant
      #      &continuationFuture, ContinuationType type)
      self.uglySide.call(
          'ritual_cute_future_set_continuation_context',
          self._addressOf(context), call,
          ctypes.cast(drop, ctypes.c_void_p).value, key,
          self._valueOf(continuationFuture), type.value,
      )
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      drop(key)
      raise

  @staticmethod
  def _keepForContinuation(
      func: Callable[..., Any],
      count: int,
  ) -> Tuple[int, Any, int]:
    """Holds a function of Python for a continuation Qt keeps, under a
    new key, and gives what the hand rituals of 'setContinuation' take
    for it: the address of the function of C that Qt's functor calls
    (with the future that finished where 'count' is 1, with nothing
    where it is 0), the function of C that lets go of it, and the key.
    Refuses, with TypeException, a function that cannot be called, and
    with TypeError one that cannot be called with 'count' arguments.
    The state is made once and kept by the module, as C++ holds only
    addresses. Written by hand on 2026-12-06."""
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import inspect
    import itertools
    from collections.abc import Callable as CallableType
    if not callable(func):
      raise TypeException('func', func, CallableType)
    try:
      signature = inspect.signature(func)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is taken as it
      #  is.
      signature = None
    if signature is not None:
      try:
        signature.bind(*((None,) * count))
      except TypeError as typeError:
        infoSpec = """Qt's 'QFutureInterfaceBase::setContinuation' calls
        its function with %d argument(s), and %r cannot be called so:
        %s."""
        info = infoSpec % (count, func, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    state = globals().get('__continuation_functions__', None)
    if state is None:
      waiting = dict()

      def callWithFuture(key: int, address: int) -> None:
        """Runs the function under 'key' for Qt, with a cute copy of the
        future at 'address' that finished."""
        try:
          copied = Rituals.callFrom(
              'QtCore', 'ritual_ZN20QFutureInterfaceBaseC1ERKS_', address)
          waiting[key](QFutureInterfaceBase._cuteOwning(copied))
        except BaseException as exception:
          Rituals.keepException(exception)

      def callAlone(key: int) -> None:
        """Runs the function under 'key' for Qt, with nothing."""
        try:
          waiting[key]()
        except BaseException as exception:
          Rituals.keepException(exception)

      def drop(key: int) -> None:
        """Lets go of the function of a functor Qt removes."""
        waiting.pop(key, None)

      withShape = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)
      aloneShape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      state = (waiting, aloneShape(callAlone), withShape(callWithFuture),
               aloneShape(drop), itertools.count(1))
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__continuation_functions__', state)
    waiting, callAlone, callWithFuture, drop, keys = state
    key = next(keys)
    waiting[key] = func
    call = (callAlone, callWithFuture)[count]
    return ctypes.cast(call, ctypes.c_void_p).value, drop, key
