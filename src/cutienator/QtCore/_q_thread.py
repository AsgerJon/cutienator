"""
QThread binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qthread.h, Qt 6.12.0. Changes made here are lost, save 'wait',
#  written by hand on 2026-12-03, and 'create', 'createThreadImpl', written
#  by hand on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from . import QAbstractEventDispatcher, QDeadlineTimer, QEvent, QMetaObject
  from . import QThreadPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractEventDispatcher = WAIT['QAbstractEventDispatcher']
  QDeadlineTimer = WAIT['QDeadlineTimer']
  QEvent = WAIT['QEvent']
  QThreadPrivate = WAIT['QThreadPrivate']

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
  so far, 39 names in all: 'metaObject', 'tr', 'currentThreadId',
  'currentThread', 'isMainThread', 'idealThreadCount', 'yieldCurrentThread',
  'setPriority', 'priority', 'isFinished', 'isRunning',
  'requestInterruption', 'isInterruptionRequested', 'setStackSize',
  'stackSize', 'eventDispatcher', 'setEventDispatcher', 'event', 'loopLevel',
  'isCurrentThread', 'setServiceLevel', 'serviceLevel', 'create', 'start',
  'terminate', 'exit', 'quit', 'wait', 'sleep', 'msleep', 'usleep',
  'started', 'finished', 'run', 'exec', 'setTerminationEnabled', 'd_func',
  'createThreadImpl', 'currentThreadIdImpl'. It can be made from Python, in
  2 ways; see '__init__'.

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
  - Qt's 'const QThreadPrivate *QThread::d_func() const': takes in Python
    what 'QThreadPrivate *QThread::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 49 functions Qt declares: 2 not a gap. Its 1 template, 'create',
  has a ritual written by hand.

  What to expect
  --------------

  - The C++ QThread is created at the first use, not by 'QThread(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QThread.
  - Qt tells when it has removed the C++ QThread. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's template taking a functor and any number of arguments, 'create', is
    written by hand, on a ritual written by hand: any callable of Python is
    taken, and the arguments after it are Python's '*args', as
    'QThread.create(function, 1, "two")'. Python holds the function and the
    arguments as long as Qt keeps the thread, and what the function raises
    in that thread is raised where Python next comes back from Qt.
  - Qt's 'createThreadImpl', taking a std::future<void> moved in, is
    written by hand: Python's future, a 'concurrent.futures.Future', stands
    for C++'s, as 'QThread.createThreadImpl(future)'; the thread, once
    started, waits for its result, as Qt's thread calls 'get' of its
    std::future. The future stays Python's own and as it was.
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

  @staticmethod
  def currentThreadIdImpl() -> Optional[int]:
    """
    Calls Qt's 'Qt::HANDLE QThread::currentThreadIdImpl()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#currentThreadIdImpl

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'Qt::HANDLE', as a number; None when Qt
      gave back no address.
    """
    #  Qt::HANDLE QThread::currentThreadIdImpl()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QThread19currentThreadIdImplEv',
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
    Notes what was given, for Qt's 'QThread::QThread(QObject *parent)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#QThread

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QThread::QThread(QObject *parent)
    self._noteCreation(QThread, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QThreadC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QThreadPrivate)
  @overload(QThreadPrivate, QObject)
  @overload(QThreadPrivate, NoneType)
  def __init__(
      self,
      dd: QThreadPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QThread::QThread(QThreadPrivate &dd,
    QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#QThread

    Parameters
    ----------

    dd : QThreadPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QThread::QThread(QThreadPrivate &dd, QObject *parent)
    self._noteCreation(QThread, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QThreadC1ER14QThreadPrivateP7QObject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  def requestInterruption(self) -> None:
    """
    Calls Qt's 'void QThread::requestInterruption()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#requestInterruption
    """
    #  void QThread::requestInterruption()
    self.uglySide.call('ritual_ZN7QThread19requestInterruptionEv')

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QThread::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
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
    Calls Qt's 'void QThread::start(Priority a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#start

    Parameters
    ----------

    priority : Priority
      Passed on as its number. May be left out, as in Qt: it is then
      Priority.InheritPriority.
    """
    #  void QThread::start(Priority a0)
    self.uglySide.call(
        'ritual_ZN7QThread5startENS_8PriorityE', priority.value,
    )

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
    return self.wait(QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever))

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
    Calls Qt's 'void QThread::started(QPrivateSignal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#started
    """
    #  void QThread::started(QPrivateSignal a0)
    self.uglySide.call('ritual_ZN7QThread7startedENS_14QPrivateSignalE')

  def finished(self) -> None:
    """
    Calls Qt's 'void QThread::finished(QPrivateSignal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#finished
    """
    #  void QThread::finished(QPrivateSignal a0)
    self.uglySide.call('ritual_ZN7QThread8finishedENS_14QPrivateSignalE')

  def run(self) -> None:
    """
    Calls Qt's 'void QThread::run()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#run
    """
    #  void QThread::run()
    ritual = 'ritual_ZN7QThread3runEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QThread3runEv'
    self.uglySide.call(ritual)

  def exec(self) -> int:
    """
    Calls Qt's 'int QThread::exec()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#exec
    """
    #  int QThread::exec()
    return self.uglySide.call('ritual_ZN7QThread4execEv')

  def d_func(self) -> Optional[QThreadPrivate]:
    """
    Calls Qt's 'QThreadPrivate *QThread::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qthread.html#d_func

    Returns
    -------

    Optional[QThreadPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QThreadPrivate *QThread::d_func()
    address = self.uglySide.call('ritual_ZN7QThread6d_funcEv')
    from . import QThreadPrivate
    return QThreadPrivate._cuteAt(address)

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
    called in the new thread, after 'start'. What it raises is kept by
    'Rituals.keepException' and raised where Python next comes back from
    Qt, as from 'wait'. The thread is not started here, and it is the
    caller's, as in C++: Python never removes it.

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
    return QThread._cuteAt(address)

  @staticmethod
  def createThreadImpl(future: object) -> QThread:
    """
    Gives a new QThread that, once started, waits for the result of a
    future, as Qt's 'QThread *QThread::createThreadImpl(std::future<void>
    &&future)' gives one whose 'run' calls 'get' of the std::future:
    'QThread.createThreadImpl(future)'. Written by hand: Python's future,
    a 'concurrent.futures.Future', stands for C++'s std::future<void>.

    Qt's template 'create' makes its std::future with
    'std::async(std::launch::deferred, ...)' and hands it to
    'createThreadImpl', and so does this, through 'create' and its ritual
    written by hand: the function deferred is 'future.result', which the
    thread calls in its 'run'. It waits there until the future is done.
    What the future raises (its exception, or 'CancelledError' for a
    future cancelled) is kept by 'Rituals.keepException' and raised where
    Python next comes back from Qt, as from 'wait', where C++'s 'get'
    would throw it in the thread. Where C++ moves the std::future in and
    leaves it empty, the future stays Python's own and as it was: the
    thread only waits for it and reads its result. The thread is not
    started here, and is the caller's, as in C++; it is started once, as
    'create' says.

    Qt's own words: Qt documents no private function; see
    https://doc.qt.io/qt-6/qthread.html#create

    Parameters
    ----------

    future : object
      A 'concurrent.futures.Future'.

    Returns
    -------

    QThread
      The cute object standing for the thread Qt made.

    Raises
    ------

    TypeException
      'future' is no 'concurrent.futures.Future': C++ takes nothing else
      for std::future<void>, and Python has no other future that can be
      waited for from another thread.
    """
    #  QThread *QThread::createThreadImpl(std::future<void> &&future)
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from concurrent.futures import Future
    from worktoy.waitaminute import TypeException
    if not isinstance(future, Future):
      raise TypeException('future', future, Future)
    return QThread.create(future.result)
