"""
QThread binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qthread.h, Qt 6.12.0. Changes made here are lost, save 'wait',
#  'started', 'finished', written by hand on 2026-12-03, 'create', written by
#  hand on 2026-12-06, and 'start' with what holds a QThread while its thread
#  runs, '__running_threads__', '__running_lock__', '__running_noted__',
#  '__wait_slice__', '__running_watched__', '_watchRunning', '_holdRunning',
#  '_releaseRunning', '_releaseFinished', '_finishRunning', and 'run' and
#  'exec' with '_refuseOtherThread', which refuses them outside the thread of
#  the QThread, written by hand on 2026-12-13, and '__of_create__',
#  '_neededBy', '_watchRunning', 'create', written by hand on 2026-12-24, and
#  'create', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import atexit
import ctypes
import threading
from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, Signal, WAIT
from ..occult import Rituals
from . import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Never, Optional, Set

  from . import QAbstractEventDispatcher, QDeadlineTimer, QEvent, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractEventDispatcher = WAIT['QAbstractEventDispatcher']
  QDeadlineTimer = WAIT['QDeadlineTimer']
  QEvent = WAIT['QEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QThread(QObject):
  """
  The cute side of Qt's QThread: a plain Python object standing in front of
  one C++ QThread.

  It is built on the cute 'QObject', as Qt's QThread is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QThread that has a ritual and that Python can call
  so far, 36 names in all: 'metaObject', 'tr', 'currentThreadId',
  'currentThread', 'isMainThread', 'idealThreadCount', 'yieldCurrentThread',
  'setPriority', 'priority', 'isFinished', 'isRunning',
  'requestInterruption', 'isInterruptionRequested', 'setStackSize',
  'stackSize', 'eventDispatcher', 'setEventDispatcher', 'event', 'loopLevel',
  'isCurrentThread', 'setServiceLevel', 'serviceLevel', 'create', 'start',
  'terminate', 'exit', 'quit', 'wait', 'sleep', 'msleep', 'usleep',
  'started', 'finished', 'run', 'exec', 'setTerminationEnabled'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QThread::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QThread::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'QThread::~QThread()': the destructor: Python never removes a C++
    QThread.
  - Qt's 'void QThread::sleep(std::chrono::nanoseconds nsec)': takes in
    Python what 'void QThread::sleep(unsigned long a0)' takes.

  What has no ritual
  ------------------

  2 of the 49 functions Qt declares: 2 not a gap. Its 1 template, 'create',
  has a ritual written by hand.

  What to expect
  --------------

  - The C++ QThread is created at the first use, not by 'QThread(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QThread.
  - A thread that runs holds its QThread, as a thread of Python that runs
    holds its 'threading.Thread': from 'start' until the thread has
    finished, cutienator keeps the QThread alive, whoever else refers to
    it. As Python ends, cutienator calls 'quit' on each QThread still
    running and waits for its thread. See 'start'.
  - Qt tells when it has removed the C++ QThread. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's template taking a functor and any number of arguments, 'create', is
    written by hand, on a ritual written by hand: any callable of Python is
    taken, and the arguments after it are Python's '*args', as
    'QThread.create(function, 1, "two")'. Python holds the function and the
    arguments as long as Qt keeps the thread, and what the function raises
    in that thread is raised by 'wait', or else out of 'app.exec()'; see
    'RaisedElsewhere'.
  """

  #  The enums Qt writes inside QThread, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Priority(CuteNum):
    """
    The enum 'QThread::Priority' of Qt, with the 8 names Qt gives in it.
    """

    IdlePriority = Kee[int](0)
    LowestPriority = Kee[int](1)
    LowPriority = Kee[int](2)
    NormalPriority = Kee[int](3)
    HighPriority = Kee[int](4)
    HighestPriority = Kee[int](5)
    TimeCriticalPriority = Kee[int](6)
    InheritPriority = Kee[int](7)

  class QualityOfService(CuteNum, scoped=True):
    """
    The enum 'QThread::QualityOfService' of Qt, with the 3 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Auto = Kee[int](0)
    High = Kee[int](1)
    Eco = Kee[int](2)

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
    Calls Qt's 'QString QThread::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#tr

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
    #  QString QThread::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QThread2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def currentThreadId() -> Optional[int]:
    """
    Calls Qt's 'Qt::HANDLE QThread::currentThreadId()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#currentThreadId

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'Qt::HANDLE', as a number; None when Qt
      gave back no address.
    """
    #  Qt::HANDLE QThread::currentThreadId()
    return Rituals.callFrom('QtCore', 'ritual_ZN7QThread15currentThreadIdEv')

  @staticmethod
  def currentThread() -> Optional[QThread]:
    """
    Calls Qt's 'QThread *QThread::currentThread()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#currentThread

    Returns
    -------

    Optional[QThread]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QThread *QThread::currentThread()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN7QThread13currentThreadEv',
    )
    return QThread._cuteAt(address)

  @staticmethod
  def isMainThread() -> bool:
    """
    Calls Qt's 'bool QThread::isMainThread()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#isMainThread
    """
    #  bool QThread::isMainThread()
    return Rituals.callFrom('QtCore', 'ritual_ZN7QThread12isMainThreadEv')

  @staticmethod
  def idealThreadCount() -> int:
    """
    Calls Qt's 'int QThread::idealThreadCount()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#idealThreadCount
    """
    #  int QThread::idealThreadCount()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QThread16idealThreadCountEv',
    )

  @staticmethod
  def yieldCurrentThread() -> None:
    """
    Calls Qt's 'void QThread::yieldCurrentThread()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#yieldCurrentThread
    """
    #  void QThread::yieldCurrentThread()
    Rituals.callFrom('QtCore', 'ritual_ZN7QThread18yieldCurrentThreadEv')

  @staticmethod
  @overload(int)
  def sleep(a0: int) -> None:
    """
    Calls Qt's 'void QThread::sleep(unsigned long a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#sleep

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QThread::sleep(unsigned long a0)
    Rituals.callFrom('QtCore', 'ritual_ZN7QThread5sleepEm', a0)

  @staticmethod
  @overload(int)
  def msleep(msecs: int) -> None:
    """
    Calls Qt's 'void QThread::msleep(unsigned long a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#msleep

    Parameters
    ----------

    msecs : int
      Passed on as it is.
    """
    #  void QThread::msleep(unsigned long a0)
    Rituals.callFrom('QtCore', 'ritual_ZN7QThread6msleepEm', msecs)

  @staticmethod
  @overload(int)
  def usleep(usecs: int) -> None:
    """
    Calls Qt's 'void QThread::usleep(unsigned long a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#usleep

    Parameters
    ----------

    usecs : int
      Passed on as it is.
    """
    #  void QThread::usleep(unsigned long a0)
    Rituals.callFrom('QtCore', 'ritual_ZN7QThread6usleepEm', usecs)

  @staticmethod
  @overload()
  @overload(bool)
  def setTerminationEnabled(enabled: bool = True) -> None:
    """
    Calls Qt's 'void QThread::setTerminationEnabled(bool enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#setTerminationEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QThread::setTerminationEnabled(bool enabled)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN7QThread21setTerminationEnabledEb', enabled,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QThread'
  #  The signals Qt declares in QThread, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('started', 'finished')

  #  What C++ makes a QThread of, unasked, where a QThread is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QThread is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QThreadPrivate',)

  #  A C++ QThread Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QThread'

  #  The functions Qt calls itself that QThread is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'run': (
          ('_ZN7QThread3runEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Each QThread whose thread 'start' started and which still runs, by the
  #  address of its C++ object. Held strongly: a thread that runs holds its
  #  QThread, as a thread of Python that runs holds its 'threading.Thread';
  #  see 'start'.
  __running_threads__ = dict()  # type: Dict[int, QThread]

  #  Held while '__running_threads__' is gone through or changed: any
  #  thread may start a QThread, and Qt tells of a thread that has finished
  #  in the thread its QThread lives in.
  __running_lock__ = threading.RLock()

  #  Whether '_finishRunning' is set to run as Python ends.
  __running_noted__ = False

  #  How many milliseconds '_finishRunning' waits for a thread at a time. In
  #  between Python is back from Qt, and hears of Ctrl+C.
  __wait_slice__ = 100

  #  Whether 'finished' of this QThread is connected to its
  #  '_releaseRunning' already; see '_watchRunning'.
  __running_watched__ = False

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QThread::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QThread::metaObject() const
    address = self.uglySide.call('ritual_ZNK7QThread10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def priority(self) -> Priority:
    """
    Calls Qt's 'Priority QThread::priority() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#priority

    Returns
    -------

    Priority
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Priority(number)' gives.
    """
    #  Priority QThread::priority() const
    return QThread.Priority(self.uglySide.call(
        'ritual_ZNK7QThread8priorityEv',
    ))

  def isFinished(self) -> bool:
    """
    Calls Qt's 'bool QThread::isFinished() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#isFinished
    """
    #  bool QThread::isFinished() const
    return self.uglySide.call('ritual_ZNK7QThread10isFinishedEv')

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool QThread::isRunning() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#isRunning
    """
    #  bool QThread::isRunning() const
    return self.uglySide.call('ritual_ZNK7QThread9isRunningEv')

  def isInterruptionRequested(self) -> bool:
    """
    Calls Qt's 'bool QThread::isInterruptionRequested() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qthread.html#isInterruptionRequested
    """
    #  bool QThread::isInterruptionRequested() const
    return self.uglySide.call(
        'ritual_ZNK7QThread23isInterruptionRequestedEv',
    )

  def stackSize(self) -> int:
    """
    Calls Qt's 'uint QThread::stackSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#stackSize
    """
    #  uint QThread::stackSize() const
    return self.uglySide.call('ritual_ZNK7QThread9stackSizeEv')

  def eventDispatcher(self) -> Optional[QAbstractEventDispatcher]:
    """
    Calls Qt's 'QAbstractEventDispatcher *QThread::eventDispatcher() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#eventDispatcher

    Returns
    -------

    Optional[QAbstractEventDispatcher]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractEventDispatcher *QThread::eventDispatcher() const
    address = self.uglySide.call('ritual_ZNK7QThread15eventDispatcherEv')
    from . import QAbstractEventDispatcher
    return QAbstractEventDispatcher._cuteAt(address)

  def loopLevel(self) -> int:
    """
    Calls Qt's 'int QThread::loopLevel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#loopLevel
    """
    #  int QThread::loopLevel() const
    return self.uglySide.call('ritual_ZNK7QThread9loopLevelEv')

  def isCurrentThread(self) -> bool:
    """
    Calls Qt's 'bool QThread::isCurrentThread() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#isCurrentThread
    """
    #  bool QThread::isCurrentThread() const
    return self.uglySide.call('ritual_ZNK7QThread15isCurrentThreadEv')

  def serviceLevel(self) -> QualityOfService:
    """
    Calls Qt's 'QualityOfService QThread::serviceLevel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#serviceLevel

    Returns
    -------

    QualityOfService
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QualityOfService(number)'
      gives.
    """
    #  QualityOfService QThread::serviceLevel() const
    return QThread.QualityOfService(self.uglySide.call(
        'ritual_ZNK7QThread12serviceLevelEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Priority)
  def setPriority(self, priority: Priority) -> None:
    """
    Calls Qt's 'void QThread::setPriority(Priority priority)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#setPriority

    Parameters
    ----------

    priority : Priority
      Passed on as its number.
    """
    #  void QThread::setPriority(Priority priority)
    self.uglySide.call(
        'ritual_ZN7QThread11setPriorityENS_8PriorityE', priority.value,
    )

  @overload(int)
  def setStackSize(self, stackSize: int) -> None:
    """
    Calls Qt's 'void QThread::setStackSize(uint stackSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#setStackSize

    Parameters
    ----------

    stackSize : int
      Passed on as it is.
    """
    #  void QThread::setStackSize(uint stackSize)
    self.uglySide.call('ritual_ZN7QThread12setStackSizeEj', stackSize)

  @overload(QAbstractEventDispatcher)
  @overload(NoneType)
  def setEventDispatcher(
      self,
      eventDispatcher: Optional[QAbstractEventDispatcher],
  ) -> None:
    """
    Calls Qt's 'void QThread::setEventDispatcher(QAbstractEventDispatcher
    *eventDispatcher)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#setEventDispatcher

    Parameters
    ----------

    eventDispatcher : Optional[QAbstractEventDispatcher]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QThread::setEventDispatcher(QAbstractEventDispatcher
    #      *eventDispatcher)
    self.uglySide.call(
        'ritual_ZN7QThread18setEventDispatcherEP24QAbstractEventDispatcher',
        self._addressOf(eventDispatcher),
    )

  @overload(QualityOfService)
  def setServiceLevel(self, serviceLevel: QualityOfService) -> None:
    """
    Calls Qt's 'void QThread::setServiceLevel(QualityOfService
    serviceLevel)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#setServiceLevel

    Parameters
    ----------

    serviceLevel : QualityOfService
      Passed on as its number.
    """
    #  void QThread::setServiceLevel(QualityOfService serviceLevel)
    self.uglySide.call(
        'ritual_ZN7QThread15setServiceLevelENS_16QualityOfServiceE',
        serviceLevel.value,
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QThread::QThread(QObject *parent)' at once: Qt watches the
    object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#QThread

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QThread::QThread(QObject *parent)
    self._noteCreation(QThread, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QThreadC1EP7QObject', self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Whether 'create' made it, which the program removes.
  __of_create__ = False  # type: bool

  def _neededBy(self) -> Optional[str]:
    """What stands for a thread Qt did not start, as the one the program
    began in, Qt removes as that thread ends. Written by hand on 2026-12-24
    (the ledger's P272); see 'CuteMixin._neededBy'."""
    if not self.uglySide.isOurs() and not self.__of_create__:
      return 'the thread it stands for'
    return super()._neededBy()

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

  def requestInterruption(self) -> None:
    """
    Calls Qt's 'void QThread::requestInterruption()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#requestInterruption
    """
    #  void QThread::requestInterruption()
    self.uglySide.call('ritual_ZN7QThread19requestInterruptionEv')

  @overload(QEvent)
  def event(self, event: QEvent) -> bool:
    """
    Calls Qt's 'bool QThread::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#event

    Parameters
    ----------

    event : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool QThread::event(QEvent *event)
    ritual = 'ritual_ZN7QThread5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QThread5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload()
  @overload(Priority)
  def start(self, priority: Priority = Priority.InheritPriority) -> None:
    """
    Calls Qt's 'void QThread::start(Priority a0)', and holds the QThread
    for as long as its thread runs: written by hand on 2026-12-13.

    A thread that runs holds its QThread, as a thread of Python that runs
    holds its 'threading.Thread':

    - While its thread runs, cutienator keeps the QThread alive, whoever
      else refers to it: 'QThread.create(function).start()' is enough.
    - When the thread has finished, cutienator drops its reference, and
      the QThread goes as any other object does. Qt tells of it by
      'finished', where the loop of events runs in the thread the QThread
      lives in. In a program that runs no such loop cutienator finds it
      at the next 'start' of any QThread, and as Python ends.
    - As Python ends, cutienator calls 'quit' on each QThread still
      running, which stops its loop of events, and waits for its thread.
      A thread whose own 'run' never returns holds the program open, as a
      thread of Python does; Ctrl+C ends the wait.

    Qt ends the program when a C++ QThread is removed while its thread
    runs ("QThread: Destroyed while thread is still running"). Before
    this was written, a program that dropped its last reference to a
    QThread whose thread ran ended so.

    A QThread whose thread Python did not start, as the one
    'QThread.currentThread()' gives for a thread Qt made, is not held.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#start

    Parameters
    ----------

    priority : Priority
      Passed on as its number. May be left out, as in Qt: it is then
      Priority.InheritPriority.
    """
    #  Connected before the thread starts, so no 'finished' is missed.
    self._watchRunning()
    #  void QThread::start(Priority a0)
    self.uglySide.call(
        'ritual_ZN7QThread5startENS_8PriorityE', priority.value,
    )
    self._holdRunning()

  def _watchRunning(self) -> None:
    """
    Connects 'finished' of this QThread to its '_releaseRunning', once
    however often it is started, so cutienator is told when its thread has
    finished; see 'start'. Written by hand on 2026-12-13.

    The method is held weakly, as every method connected is, so the
    connection does not hold the QThread. Qt calls it in the thread the
    QThread lives in, when the loop of events runs there. A cute object
    standing anew for a C++ QThread connected already connects nothing:
    'UniqueConnection'.
    """
    if self.__running_watched__:
      return
    from . import Qt
    self.finished._connectForGood(
        self._releaseRunning, Qt.ConnectionType.UniqueConnection)
    self.__running_watched__ = True

  def _holdRunning(self) -> None:
    """
    Holds this QThread in '__running_threads__' if its thread runs, and
    drops each QThread held there whose thread no longer does; see
    'start', which calls this once Qt has started the thread. Written by
    hand on 2026-12-13.

    The QThread is put in first and its thread asked after: a thread that
    has finished already, or that Qt could not start, is taken out again
    here, and one that finishes later is taken out when Qt tells of it;
    see '_releaseRunning'. The first QThread held sets '_finishRunning'
    to run as Python ends. That is after 'CuteMixin._finishDeletes' was
    set, by the first QObject made, and Python runs what was set last
    first: the threads have ended before Qt removes a QThread.
    """
    QThread._releaseFinished()
    with QThread.__running_lock__:
      if not QThread.__running_noted__:
        type.__setattr__(QThread, '__running_noted__', True)
        atexit.register(QThread._finishRunning)
      address = self.uglySide.getAddress()
      QThread.__running_threads__[address] = self
      if not QThread.isRunning(self):
        del QThread.__running_threads__[address]

  def _releaseRunning(self) -> None:
    """
    Called by 'finished' of this QThread: drops each QThread held whose
    thread no longer runs, this one among them, unless a program started
    it again before Qt got to telling; see '_releaseFinished'. Written by
    hand on 2026-12-13.
    """
    QThread._releaseFinished()

  @staticmethod
  def _releaseFinished() -> None:
    """
    Drops the reference '__running_threads__' holds to each QThread whose
    thread no longer runs, and to each whose C++ object Qt has removed.
    Such a QThread then goes as any other object does: when nothing else
    refers to it, Python deallocates it, and Qt's 'deleteLater' removes
    the C++ QThread. Written by hand on 2026-12-13.

    Qt says a thread no longer runs from the moment it emits 'finished'
    ('QThread::isRunning'), and the destructor of a C++ QThread waits for
    a thread that is about to end, so none is removed too early. One a
    program started again runs, and stays held.
    """
    dropped = []  # type: List[QThread]
    with QThread.__running_lock__:
      running = QThread.__running_threads__
      for address, thread in list(running.items()):
        if thread.uglySide.isGone() or not QThread.isRunning(thread):
          dropped.append(running.pop(address))
    #  Dropped outside the lock: what Python runs as an object goes, as a
    #  function a program gave 'weakref.finalize', may start a QThread.
    del dropped

  @staticmethod
  def _finishRunning() -> None:
    """
    Runs as Python ends, before Qt's removals: calls Qt's 'quit' on each
    QThread still held, which stops its loop of events, and waits for its
    thread to end, as Python waits for its own threads. Written by hand
    on 2026-12-13; see 'start' and '_holdRunning'.

    A thread started meanwhile is waited for as well. The wait is taken
    '__wait_slice__' milliseconds at a time, so Ctrl+C ends it: the
    threads still running then stay held, and no C++ QThread is removed
    under a thread that runs. The QThread of the thread this runs in is
    passed by, as a thread cannot wait for itself. What a wait raises, as
    what a function of a thread raised and 'Rituals.keepException' kept,
    is raised once every thread was waited for; its QThread is not
    waited for again.
    """
    raised = None  # type: Optional[BaseException]
    passed = set()  # type: Set[int]
    while True:
      QThread._releaseFinished()
      with QThread.__running_lock__:
        running = list(QThread.__running_threads__.items())
      running = [(address, thread) for address, thread in running
                 if address not in passed]
      if not running:
        break
      for address, thread in running:
        try:
          if thread.uglySide.isGone() or QThread.isCurrentThread(thread):
            passed.add(address)
            continue
          QThread.quit(thread)
          while not QThread.wait(thread, QThread.__wait_slice__):
            pass
        except Exception as exception:
          passed.add(address)
          raised = exception if raised is None else raised
    if raised is not None:
      raise raised

  def terminate(self) -> None:
    """
    Calls Qt's 'void QThread::terminate()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#terminate
    """
    #  void QThread::terminate()
    self.uglySide.call('ritual_ZN7QThread9terminateEv')

  @overload()
  @overload(int)
  def exit(self, retcode: int = 0) -> None:
    """
    Calls Qt's 'void QThread::exit(int retcode)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#exit

    Parameters
    ----------

    retcode : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QThread::exit(int retcode)
    self.uglySide.call('ritual_ZN7QThread4exitEi', retcode)

  def quit(self) -> None:
    """
    Calls Qt's 'void QThread::quit()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#quit
    """
    #  void QThread::quit()
    self.uglySide.call('ritual_ZN7QThread4quitEv')

  @overload()
  def wait(self) -> bool:
    """
    Calls Qt's 'bool QThread::wait(QDeadlineTimer deadline =
    QDeadlineTimer(QDeadlineTimer::Forever))' with its default, written
    by hand on 2026-12-03: it waits until the thread has finished. The
    default is an object Qt makes, which ClassGenerator does not write,
    so the form taking nothing was missing.
    """
    from . import QDeadlineTimer
    return QThread.wait(self, QDeadlineTimer(
        QDeadlineTimer.ForeverConstant.Forever))

  @overload(QDeadlineTimer)
  def wait(self, deadline: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool QThread::wait(QDeadlineTimer deadline)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#wait

    Parameters
    ----------

    deadline : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool QThread::wait(QDeadlineTimer deadline)
    return self.uglySide.call(
        'ritual_ZN7QThread4waitE14QDeadlineTimer', self._valueOf(deadline),
    )

  @overload(int)
  def wait(self, time: int) -> bool:
    """
    Calls Qt's 'bool QThread::wait(unsigned long time)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#wait

    Parameters
    ----------

    time : int
      Passed on as it is.
    """
    #  bool QThread::wait(unsigned long time)
    return self.uglySide.call('ritual_ZN7QThread4waitEm', time)

  def started(self) -> None:
    """
    Qt's 'void QThread::started(QPrivateSignal a0)': an eldritch signal. C++
    lets the class alone emit it, so no ritual does; emitting it from Python
    goes through Qt's meta-object, see 'Signal.emitThroughMeta'. A program
    connects to it as to any signal.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#started
    """
    Signal.emitThroughMeta(self, 'started')

  def finished(self) -> None:
    """
    Qt's 'void QThread::finished(QPrivateSignal a0)': an eldritch signal. C++
    lets the class alone emit it, so no ritual does; emitting it from Python
    goes through Qt's meta-object, see 'Signal.emitThroughMeta'. A program
    connects to it as to any signal.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#finished
    """
    Signal.emitThroughMeta(self, 'finished')

  def run(self) -> None:
    """
    Calls Qt's 'void QThread::run()', in the thread of this QThread and
    in no other: the check is written by hand on 2026-12-13.

    Qt calls 'run' itself in the new thread, after 'start', and Qt's own
    'run' runs the loop of events of the thread; see 'exec'. A class of a
    program that writes 'run' anew may call this one from there, as
    'super().run()'. Called from any other thread it is refused, as
    'exec' is and for the same reason.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#run

    Raises
    ------

    RuntimeError
      Called from another thread than the one of this QThread. Nothing
      reaches C++.
    """
    self._refuseOtherThread('run')
    #  void QThread::run()
    ritual = 'ritual_ZN7QThread3runEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QThread3runEv'
    self.uglySide.call(ritual)

  def exec(self) -> int:
    """
    Calls Qt's 'int QThread::exec()', in the thread of this QThread and in
    no other: the check is written by hand on 2026-12-13.

    'exec' runs the loop of events of the thread it is called in, until
    'quit' or 'exit'. It is for the 'run' of a QThread, which runs in the
    thread of that QThread: Qt declares it protected, so that C++ lets
    the class alone call it. Python has no such rule. Called from another
    thread, as 'QThread().exec()' with no thread started, it would run
    the loop of the calling thread for a QThread that has none, and Qt
    ends the program when two such QThreads are removed ("free(): double
    free detected"), in a program of C++ alone as well
    ('tmp/keep/p6/exec_twice.cpp', run on 2026-12-13). So it is refused.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#exec

    Raises
    ------

    RuntimeError
      Called from another thread than the one of this QThread. Nothing
      reaches C++.
    """
    self._refuseOtherThread('exec')
    #  int QThread::exec()
    return self.uglySide.call('ritual_ZN7QThread4execEv')

  def _refuseOtherThread(self, name: str) -> None:
    """
    Refuses a call of 'run' or 'exec' made from another thread than the
    one of this QThread; see 'exec'. Written by hand on 2026-12-13.

    Parameters
    ----------

    name : str
      The function called, for the words of the refusal.

    Raises
    ------

    RuntimeError
      The thread calling is not the thread of this QThread.
    """
    if QThread.isCurrentThread(self):
      return
    infoSpec = """'%s' of a QThread is called in the thread of that
    QThread, from its 'run', which Qt calls after 'start'. It was called
    from another thread, where Qt would run the loop of events of the
    calling thread for a QThread that has none, and end the program
    when the QThread is removed."""
    raise RuntimeError(' '.join((infoSpec % name).split()))

  @staticmethod
  def create(f: Callable, *args: Any) -> QThread:
    """
    Gives a new QThread that, once started, calls a function with the
    arguments given, as Qt's template 'QThread *QThread::create(Function
    &&f, Args &&...args)' does: 'QThread.create(function, 1, "two")'.
    Written by hand: a ritual written by hand runs Qt's template with a
    functor of C++ that calls the function of Python, which holds the
    arguments itself, as they are.

    Qt keeps the functor with the thread, and Python holds the function
    and its arguments exactly as long: Qt lets go of the functor when the
    function has returned in the thread, and for a thread never started
    when it removes the thread, as after 'deleteLater'. The function is
    called in the new thread, after 'start'. What it raises is raised by
    whoever waits for the thread, as by 'wait', and else in the thread of the
    application, out of 'app.exec()'; see 'RaisedElsewhere' (2026-12-24, the
    ledger's P278). The thread is not started here, and it is the caller's,
    as in C++: Python never removes it.

    A thread made here is started once. Started again after it has
    finished, Qt's thread finds no function left, and C++ ends the
    program ('std::future_error'), as it does for C++'s own callers:
    make a new thread instead.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#create

    Parameters
    ----------

    f : Callable
      The function.

    *args : Any
      What the function is called with, each handed on as it is.

    Returns
    -------

    QThread
      The cute object standing for the thread Qt made.

    Raises
    ------

    TypeException
      'f' cannot be called.

    TypeError
      'f' cannot be called with these arguments, which the C++ compiler
      refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import inspect
    import itertools
    from worktoy.waitaminute import TypeException
    if not callable(f):
      raise TypeException('f', f, Callable)
    try:
      signature = inspect.signature(f)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is taken as it is.
      signature = None
    if signature is not None:
      try:
        signature.bind(*args)
      except TypeError as typeError:
        infoSpec = """Qt's 'QThread::create' takes a function it can call
        with the arguments given, and %r cannot be called so: %s."""
        info = infoSpec % (f, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    state = globals().get('__thread_functions__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  the function and arguments of each thread by its key, the two
      #  functions of C every such thread calls, and the next key.
      waiting = dict()

      def call(key: int) -> None:
        """Runs the function of a thread, for Qt, in that thread."""
        try:
          function, given = waiting[key]
          function(*given)
        except BaseException as exception:
          Rituals.keepException(exception)

      def drop(key: int) -> None:
        """Lets go of the function of a thread Qt removes."""
        waiting.pop(key, None)

      shape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      state = (waiting, shape(call), shape(drop), itertools.count(1))
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__thread_functions__', state)
    waiting, call, drop, keys = state
    key = next(keys)
    waiting[key] = (f, args)
    try:
      address = Rituals.callFrom(
          'QtCore', 'ritual_cute_thread_create',
          ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      waiting.pop(key, None)
      raise
    made = QThread._cuteAt(address)
    made.__of_create__ = True
    return made
