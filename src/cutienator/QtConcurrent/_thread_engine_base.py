"""
QtConcurrent::ThreadEngineBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtConcurrent/qtconcurrentthreadengine.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', '__virtual_functions__' (with
#  'asynchronousFinish'), 'asynchronousFinish', written by hand on
#  2026-12-12, and '_needPool', 'startThread', 'run', written by hand on
#  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt. Taken out
#  by hand on 2026-12-12: '__virtual_left_out__', which held the function
#  asynchronousFinish alone, now among the virtual functions.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException
from ..cute import AbstractCute, WAIT
from ..occult import Rituals

from ..QtCore import QRunnable
from .. import QtConcurrent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional
  from ..QtCore import QThreadPool
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QThreadPool = WAIT['QThreadPool']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ThreadEngineBase(QRunnable):
  """
  The cute side of Qt's QtConcurrent::ThreadEngineBase: a plain Python object
  standing in front of one C++ QtConcurrent::ThreadEngineBase.

  It is built on the cute 'QRunnable', as Qt's QtConcurrent::ThreadEngineBase
  is built on Qt's QRunnable, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtConcurrent::ThreadEngineBase that has a ritual and
  that Python can call so far, 15 names in all: 'startSingleThreaded',
  'startThread', 'isCanceled', 'waitForResume', 'isProgressReportingEnabled',
  'setProgressValue', 'setProgressRange', 'acquireBarrierSemaphore',
  'reportIfSuspensionDone', 'start', 'finish', 'threadFunction',
  'shouldStartThread', 'shouldThrottleThread', 'run'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QtConcurrent::ThreadEngineBase that Python can read are attributes, 2 in
  all: 'futureInterface', 'threadPool'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtConcurrent::ThreadEngineBase::~ThreadEngineBase()': the
    destructor: Python never removes a C++ QtConcurrent::ThreadEngineBase.

  What has no ritual
  ------------------

  6 of the 23 functions Qt declares: 6 not a gap.

  What to expect
  --------------

  - The C++ QtConcurrent::ThreadEngineBase is created at the first use, not
    by 'QtConcurrent::ThreadEngineBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtConcurrent::ThreadEngineBase.
  - A class of a program built on ThreadEngineBase writes
    'asynchronousFinish()', worktoy's abstract method, and may write the
    functions of '__virtual_functions__' as well: Qt calls what it wrote.
    Qt declares 'asynchronousFinish' private, '= 0', and calls it in the
    pool thread that ends last, where the engine has a 'futureInterface':
    no ritual calls it, and the C++ object, of the Cute++ class, runs what
    the class wrote. Written by hand on 2026-12-12.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtConcurrent::ThreadEngineBase'

  #  A C++ QtConcurrent::ThreadEngineBase Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtConcurrent_ThreadEngineBase'

  #  The functions Qt calls itself that QtConcurrent::ThreadEngineBase is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes. 'asynchronousFinish' written by
  #  hand on 2026-12-12: Qt declares it private, and the Cute++ class takes
  #  it over all the same, as C++ lets a class built on another do.
  __virtual_functions__ = {
      'start': (
          ('_ZN12QtConcurrent16ThreadEngineBase5startEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'finish': (
          ('_ZN12QtConcurrent16ThreadEngineBase6finishEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'threadFunction': (
          ('_ZN12QtConcurrent16ThreadEngineBase14threadFunctionEv',
           ('int', 'enum', 'QtConcurrent:QtConcurrent.ThreadFunctionResult'),
           ()),
      ),
      'shouldStartThread': (
          ('_ZN12QtConcurrent16ThreadEngineBase17shouldStartThreadEv',
           ('bool', 'number', ''),
           ()),
      ),
      'shouldThrottleThread': (
          ('_ZN12QtConcurrent16ThreadEngineBase20shouldThrottleThreadEv',
           ('bool', 'number', ''),
           ()),
      ),
      'asynchronousFinish': (
          ('_ZN12QtConcurrent16ThreadEngineBase18asynchronousFinishEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtConcurrent::ThreadEngineBase, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  futureInterface = Field()
  threadPool = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @futureInterface.GET
  def _getFutureInterface(self) -> Optional[QFutureInterfaceBase]:
    """
    Reads Qt's data member 'QFutureInterfaceBase *
    QtConcurrent::ThreadEngineBase::futureInterface'.
    """
    #  reads the data member QFutureInterfaceBase *
    #      QtConcurrent::ThreadEngineBase::futureInterface
    address = self.uglySide.call(
        'ritual_get_12QtConcurrent16ThreadEngineBase15futureInterface',
    )
    from ..QtCore import QFutureInterfaceBase
    return QFutureInterfaceBase._cuteAt(address)

  @threadPool.GET
  def _getThreadPool(self) -> Optional[QThreadPool]:
    """
    Reads Qt's data member 'QThreadPool *
    QtConcurrent::ThreadEngineBase::threadPool'.
    """
    #  reads the data member QThreadPool *
    #      QtConcurrent::ThreadEngineBase::threadPool
    address = self.uglySide.call(
        'ritual_get_12QtConcurrent16ThreadEngineBase10threadPool',
    )
    from ..QtCore import QThreadPool
    return QThreadPool._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @futureInterface.SET
  def _setFutureInterface(self, value: QFutureInterfaceBase) -> None:
    """
    Writes Qt's data member 'QFutureInterfaceBase *
    QtConcurrent::ThreadEngineBase::futureInterface'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QFutureInterfaceBase
    if not isinstance(value, (QFutureInterfaceBase, NoneType)):
      raise TypeException(
          'futureInterface', value, QFutureInterfaceBase, NoneType)
    #  writes the data member QFutureInterfaceBase *
    #      QtConcurrent::ThreadEngineBase::futureInterface
    self.uglySide.call(
        'ritual_set_12QtConcurrent16ThreadEngineBase15futureInterface',
        self._addressOf(value),
    )

  @threadPool.SET
  def _setThreadPool(self, value: QThreadPool) -> None:
    """
    Writes Qt's data member 'QThreadPool *
    QtConcurrent::ThreadEngineBase::threadPool'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QThreadPool
    if not isinstance(value, (QThreadPool, NoneType)):
      raise TypeException('threadPool', value, QThreadPool, NoneType)
    #  writes the data member QThreadPool *
    #      QtConcurrent::ThreadEngineBase::threadPool
    self.uglySide.call(
        'ritual_set_12QtConcurrent16ThreadEngineBase10threadPool',
        self._addressOf(value),
    )

  @overload(int)
  def setProgressValue(self, progress: int) -> None:
    """
    Calls Qt's 'void QtConcurrent::ThreadEngineBase::setProgressValue(int
    progress)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html

    Parameters
    ----------

    progress : int
      Passed on as it is.
    """
    #  void QtConcurrent::ThreadEngineBase::setProgressValue(int progress)
    self.uglySide.call(
        'ritual_ZN12QtConcurrent16ThreadEngineBase16setProgressValueEi',
        progress,
    )

  @overload(int, int)
  def setProgressRange(self, minimum: int, maximum: int) -> None:
    """
    Calls Qt's 'void QtConcurrent::ThreadEngineBase::setProgressRange(int
    minimum, int maximum)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html

    Parameters
    ----------

    minimum : int
      Passed on as it is.

    maximum : int
      Passed on as it is.
    """
    #  void QtConcurrent::ThreadEngineBase::setProgressRange(int minimum, int
    #      maximum)
    self.uglySide.call(
        'ritual_ZN12QtConcurrent16ThreadEngineBase16setProgressRangeEii',
        minimum, maximum,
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

  @overload(QThreadPool)
  @overload(NoneType)
  def __init__(self, pool: Optional[QThreadPool]) -> None:
    """
    Notes what was given, for Qt's
    'QtConcurrent::ThreadEngineBase::ThreadEngineBase(QThreadPool *pool)',
    which is called at the first use. Written by hand on 2026-12-12, on the
    ritual RitualGenerator writes, which makes the C++ object of the Cute++
    class: it fills in 'asynchronousFinish', the one function Qt leaves
    open.

    The class is abstract: worktoy refuses 'ThreadEngineBase(pool)'
    itself, and a class that leaves 'asynchronousFinish' unwritten, with
    'MissingImplementation'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html

    Parameters
    ----------

    pool : Optional[QThreadPool]
      Passed on as the address of its C++ object: the pool 'startThread'
      starts the engine in. Qt keeps the address, as 'threadPool', and never
      removes the pool; nor does Python after this, as with any object handed
      to Qt by its address, so it lives as long as an engine may start
      threads in it. None is passed on as no object, for an engine that is
      only run by 'startSingleThreaded'. Qt goes on reading it, so the object
      made holds it for as long as it lives itself; the program may let go of
      it.
    """
    #  QtConcurrent::ThreadEngineBase::ThreadEngineBase(QThreadPool *pool)
    self._noteCreation(ThreadEngineBase, lambda: Rituals.callFrom(
        'QtConcurrent',
        'ritual_ZN12QtConcurrent16ThreadEngineBaseC1EP11QThreadPool',
        self._madeOnAddress(pool),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _needPool(self) -> None:
    """
    Refuses to start a thread in no pool. Written by hand on 2026-12-23 (the
    ledger's P247).

    Raises
    ------

    RuntimeError
      The engine was made with None, and 'threadPool' was not set since.
    """
    if self.threadPool is None:
      infoSpec = """%r has no QThreadPool to start a thread in: it was made
      with None, and runs by 'startSingleThreaded' alone."""
      raise RuntimeError(' '.join((infoSpec % (self,)).split()))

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

  def startSingleThreaded(self) -> None:
    """
    Calls Qt's 'void QtConcurrent::ThreadEngineBase::startSingleThreaded()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html
    """
    #  void QtConcurrent::ThreadEngineBase::startSingleThreaded()
    self.uglySide.call(
        'ritual_ZN12QtConcurrent16ThreadEngineBase19startSingleThreadedEv',
    )

  def startThread(self) -> None:
    """
    Calls Qt's 'void QtConcurrent::ThreadEngineBase::startThread()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html#startThread
    """
    #  void QtConcurrent::ThreadEngineBase::startThread()
    self._needPool()
    self.uglySide.call(
        'ritual_ZN12QtConcurrent16ThreadEngineBase11startThreadEv',
    )

  def isCanceled(self) -> bool:
    """
    Calls Qt's 'bool QtConcurrent::ThreadEngineBase::isCanceled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html#isCanceled
    """
    #  bool QtConcurrent::ThreadEngineBase::isCanceled()
    return self.uglySide.call(
        'ritual_ZN12QtConcurrent16ThreadEngineBase10isCanceledEv',
    )

  def waitForResume(self) -> None:
    """
    Calls Qt's 'void QtConcurrent::ThreadEngineBase::waitForResume()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html#waitForResume
    """
    #  void QtConcurrent::ThreadEngineBase::waitForResume()
    self.uglySide.call(
        'ritual_ZN12QtConcurrent16ThreadEngineBase13waitForResumeEv',
    )

  def isProgressReportingEnabled(self) -> bool:
    """
    Calls Qt's 'bool
    QtConcurrent::ThreadEngineBase::isProgressReportingEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html
    """
    #  bool QtConcurrent::ThreadEngineBase::isProgressReportingEnabled()
    return self.uglySide.call(
        'ritual_ZN12QtConcurrent16ThreadEngineBase26isProgressReportingEnab'
        'ledEv',
    )

  def acquireBarrierSemaphore(self) -> None:
    """
    Calls Qt's 'void
    QtConcurrent::ThreadEngineBase::acquireBarrierSemaphore()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html
    """
    #  void QtConcurrent::ThreadEngineBase::acquireBarrierSemaphore()
    self.uglySide.call(
        'ritual_ZN12QtConcurrent16ThreadEngineBase23acquireBarrierSemaphore'
        'Ev',
    )

  def reportIfSuspensionDone(self) -> None:
    """
    Calls Qt's 'void QtConcurrent::ThreadEngineBase::reportIfSuspensionDone()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html
    """
    #  void QtConcurrent::ThreadEngineBase::reportIfSuspensionDone() const
    self.uglySide.call(
        'ritual_ZNK12QtConcurrent16ThreadEngineBase22reportIfSuspensionDone'
        'Ev',
    )

  def start(self) -> None:
    """
    Calls Qt's 'void QtConcurrent::ThreadEngineBase::start()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html#start
    """
    #  void QtConcurrent::ThreadEngineBase::start()
    ritual = 'ritual_ZN12QtConcurrent16ThreadEngineBase5startEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QtConcurrent16ThreadEngineBase5startEv'
    self.uglySide.call(ritual)

  def finish(self) -> None:
    """
    Calls Qt's 'void QtConcurrent::ThreadEngineBase::finish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html#finish
    """
    #  void QtConcurrent::ThreadEngineBase::finish()
    ritual = 'ritual_ZN12QtConcurrent16ThreadEngineBase6finishEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QtConcurrent16ThreadEngineBase6finishEv'
    self.uglySide.call(ritual)

  def threadFunction(self) -> QtConcurrent.ThreadFunctionResult:
    """
    Calls Qt's 'ThreadFunctionResult
    QtConcurrent::ThreadEngineBase::threadFunction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html#threadFunction

    Returns
    -------

    QtConcurrent.ThreadFunctionResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtConcurrent.ThreadFunctionResult(number)' gives.
    """
    #  ThreadFunctionResult QtConcurrent::ThreadEngineBase::threadFunction()
    ritual = 'ritual_ZN12QtConcurrent16ThreadEngineBase14threadFunctionEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QtConcurrent16ThreadEngineBase14threadFunctionEv')
    return QtConcurrent.ThreadFunctionResult(self.uglySide.call(ritual))

  def shouldStartThread(self) -> bool:
    """
    Calls Qt's 'bool QtConcurrent::ThreadEngineBase::shouldStartThread()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html
    """
    #  bool QtConcurrent::ThreadEngineBase::shouldStartThread()
    ritual = 'ritual_ZN12QtConcurrent16ThreadEngineBase17shouldStartThreadEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QtConcurrent16ThreadEngineBase17shouldStartThread'
          'Ev')
    return self.uglySide.call(ritual)

  def shouldThrottleThread(self) -> bool:
    """
    Calls Qt's 'bool QtConcurrent::ThreadEngineBase::shouldThrottleThread()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html
    """
    #  bool QtConcurrent::ThreadEngineBase::shouldThrottleThread()
    ritual = (
        'ritual_ZN12QtConcurrent16ThreadEngineBase20shouldThrottleThreadEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QtConcurrent16ThreadEngineBase20shouldThrottleThr'
          'eadEv')
    return self.uglySide.call(ritual)

  @AbstractCute
  def asynchronousFinish(self) -> None:
    """
    Qt's 'void QtConcurrent::ThreadEngineBase::asynchronousFinish()', an
    abstract method Qt declares private: a class built on ThreadEngineBase
    writes it, and Qt calls what it wrote in the pool thread that ends
    last, where the engine has a 'futureInterface'. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten. Written by hand on
    2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html
    """
    #  Written by hand on 2026-12-13.
    infoSpec = """Qt declares 'asynchronousFinish' private: Qt alone
    calls it, on the class that wrote it, and '%s' has none of
    Python's."""
    info = infoSpec % type(self).__name__
    raise NotImplementedError(' '.join(info.split()))

  def run(self) -> None:
    """
    Calls Qt's 'void QtConcurrent::ThreadEngineBase::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-threadenginebase.html#run
    """
    #  void QtConcurrent::ThreadEngineBase::run()
    self._needPool()
    self.uglySide.call('ritual_ZN12QtConcurrent16ThreadEngineBase3runEv')
