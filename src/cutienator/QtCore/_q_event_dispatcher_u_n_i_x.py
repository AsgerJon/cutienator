"""
QEventDispatcherUNIX binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qeventdispatcher_unix_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QEventDispatcherUNIX to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import Qt, QAbstractEventDispatcher, QAbstractEventDispatcherV2
from . import QEventLoop, QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QEventDispatcherUNIXPrivate, QMetaObject, QSocketNotifier
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventDispatcherUNIXPrivate = WAIT['QEventDispatcherUNIXPrivate']
  QSocketNotifier = WAIT['QSocketNotifier']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QEventDispatcherUNIX(QAbstractEventDispatcherV2):
  """
  The cute side of Qt's QEventDispatcherUNIX: a plain Python object standing
  in front of one C++ QEventDispatcherUNIX.

  It is built on the cute 'QAbstractEventDispatcherV2', as Qt's
  QEventDispatcherUNIX is built on Qt's QAbstractEventDispatcherV2, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QEventDispatcherUNIX that has a ritual and that
  Python can call so far, 13 names in all: 'metaObject', 'tr', 'd_func',
  'processEvents', 'registerSocketNotifier', 'unregisterSocketNotifier',
  'registerTimer', 'unregisterTimer', 'unregisterTimers', 'timersForObject',
  'remainingTime', 'wakeUp', 'interrupt'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QEventDispatcherUNIX::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QEventDispatcherUNIX::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QEventDispatcherUNIXPrivate *QEventDispatcherUNIX::d_func()
    const': takes in Python what 'QEventDispatcherUNIXPrivate
    *QEventDispatcherUNIX::d_func()' takes.
  - Qt's 'QEventDispatcherUNIX::~QEventDispatcherUNIX()': the destructor:
    Python never removes a C++ QEventDispatcherUNIX.

  What has no ritual
  ------------------

  2 of the 21 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QEventDispatcherUNIX is created at the first use, not by
    'QEventDispatcherUNIX(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QEventDispatcherUNIX.
  - Qt tells when it has removed the C++ QEventDispatcherUNIX. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString QEventDispatcherUNIX::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qeventdispatcherunix.html#tr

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
    #  QString QEventDispatcherUNIX::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN20QEventDispatcherUNIX2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEventDispatcherUNIX'

  #  What C++ makes a QEventDispatcherUNIX of, unasked, where a
  #  QEventDispatcherUNIX is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QEventDispatcherUNIX is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QEventDispatcherUNIXPrivate',)

  #  A C++ QEventDispatcherUNIX Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QEventDispatcherUNIX'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QEventDispatcherUNIX::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QEventDispatcherUNIX::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QEventDispatcherUNIX10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  def timersForObject(
      self,
      object: Optional[QObject],
  ) -> QList[QAbstractEventDispatcher.TimerInfoV2]:
    """
    Calls Qt's 'QList<TimerInfoV2>
    QEventDispatcherUNIX::timersForObject(QObject *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#timersForObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QAbstractEventDispatcher.TimerInfoV2]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<TimerInfoV2> QEventDispatcherUNIX::timersForObject(QObject
    #      *object) const
    address = self.uglySide.call(
        'ritual_ZNK20QEventDispatcherUNIX15timersForObjectEP7QObject',
        self._addressOf(object, 'QObject'),
    )
    return QList[QAbstractEventDispatcher.TimerInfoV2]._cuteOwning(address)

  @overload(Qt.TimerId)
  def remainingTime(self, timerId: Qt.TimerId) -> int:
    """
    Calls Qt's 'Duration QEventDispatcherUNIX::remainingTime(Qt::TimerId
    timerId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#remainingTime

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'QAbstractEventDispatcher::Duration' says.
    """
    #  Duration QEventDispatcherUNIX::remainingTime(Qt::TimerId timerId)
    #      const
    return self.uglySide.call(
        'ritual_ZNK20QEventDispatcherUNIX13remainingTimeEN2Qt7TimerIdE',
        timerId.value,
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QEventDispatcherUNIX::QEventDispatcherUNIX(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#QEventDispatcherUNIX

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QEventDispatcherUNIX::QEventDispatcherUNIX(QObject *parent)
    self._noteCreation(QEventDispatcherUNIX, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QEventDispatcherUNIXC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QEventDispatcherUNIXPrivate)
  @overload(QEventDispatcherUNIXPrivate, QObject)
  @overload(QEventDispatcherUNIXPrivate, NoneType)
  def __init__(
      self,
      dd: QEventDispatcherUNIXPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QEventDispatcherUNIX::QEventDispatcherUNIX(QEventDispatcherUNIXPrivate
    &dd, QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#QEventDispatcherUNIX

    Parameters
    ----------

    dd : QEventDispatcherUNIXPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QEventDispatcherUNIX::QEventDispatcherUNIX(QEventDispatcherUNIXPrivate
    #      &dd, QObject *parent)
    self._noteCreation(QEventDispatcherUNIX, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QEventDispatcherUNIXC1ER27QEventDispatcherUNIXPrivateP7'
        'QObject',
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

  def d_func(self) -> Optional[QEventDispatcherUNIXPrivate]:
    """
    Calls Qt's 'QEventDispatcherUNIXPrivate *QEventDispatcherUNIX::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qeventdispatcherunix.html#d_func

    Returns
    -------

    Optional[QEventDispatcherUNIXPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QEventDispatcherUNIXPrivate *QEventDispatcherUNIX::d_func()
    address = self.uglySide.call('ritual_ZN20QEventDispatcherUNIX6d_funcEv')
    from . import QEventDispatcherUNIXPrivate
    return QEventDispatcherUNIXPrivate._cuteAt(address)

  @overload(QEventLoop.ProcessEventsFlags)
  def processEvents(self, flags: QEventLoop.ProcessEventsFlags) -> bool:
    """
    Calls Qt's 'bool
    QEventDispatcherUNIX::processEvents(QEventLoop::ProcessEventsFlags
    flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#processEvents

    Parameters
    ----------

    flags : QEventLoop.ProcessEventsFlags
      Passed on as its number.
    """
    #  bool
    #      QEventDispatcherUNIX::processEvents(QEventLoop::ProcessEventsFlags
    #      flags)
    ritual = (
        'ritual_ZN20QEventDispatcherUNIX13processEventsE6QFlagsIN10QEventLo'
        'op17ProcessEventsFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QEventDispatcherUNIX13processEventsE6QFlagsIN10QE'
          'ventLoop17ProcessEventsFlagEE')
    return self.uglySide.call(ritual, flags.value)

  @overload(QSocketNotifier)
  @overload(NoneType)
  def registerSocketNotifier(
      self,
      notifier: Optional[QSocketNotifier],
  ) -> None:
    """
    Calls Qt's 'void
    QEventDispatcherUNIX::registerSocketNotifier(QSocketNotifier *notifier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#registerSocketNotifier

    Parameters
    ----------

    notifier : Optional[QSocketNotifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QEventDispatcherUNIX::registerSocketNotifier(QSocketNotifier
    #      *notifier)
    self.uglySide.call(
        'ritual_ZN20QEventDispatcherUNIX22registerSocketNotifierEP15QSocket'
        'Notifier',
        self._addressOf(notifier),
    )

  @overload(QSocketNotifier)
  @overload(NoneType)
  def unregisterSocketNotifier(
      self,
      notifier: Optional[QSocketNotifier],
  ) -> None:
    """
    Calls Qt's 'void
    QEventDispatcherUNIX::unregisterSocketNotifier(QSocketNotifier
    *notifier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#unregisterSocketNotifier

    Parameters
    ----------

    notifier : Optional[QSocketNotifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QEventDispatcherUNIX::unregisterSocketNotifier(QSocketNotifier
    #      *notifier)
    self.uglySide.call(
        'ritual_ZN20QEventDispatcherUNIX24unregisterSocketNotifierEP15QSock'
        'etNotifier',
        self._addressOf(notifier),
    )

  @overload(Qt.TimerId, int, Qt.TimerType, QObject)
  @overload(Qt.TimerId, int, Qt.TimerType, NoneType)
  def registerTimer(
      self,
      timerId: Qt.TimerId,
      interval: int,
      timerType: Qt.TimerType,
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QEventDispatcherUNIX::registerTimer(Qt::TimerId timerId,
    Duration interval, Qt::TimerType timerType, QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#registerTimer

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.

    interval : int
      A span of time, as the number of its steps, each step as long as Qt's
      'QAbstractEventDispatcher::Duration' says. Passed on as it is.

    timerType : Qt.TimerType
      Passed on as its number.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QEventDispatcherUNIX::registerTimer(Qt::TimerId timerId, Duration
    #      interval, Qt::TimerType timerType, QObject *object)
    self.uglySide.call(
        'ritual_ZN20QEventDispatcherUNIX13registerTimerEN2Qt7TimerIdENSt6ch'
        'rono8durationIlSt5ratioILl1ELl1000000000EEEENS0_9TimerTypeEP7QObje'
        'ct',
        timerId.value, interval, timerType.value, self._addressOf(object,
        'QObject'),
    )

  @overload(Qt.TimerId)
  def unregisterTimer(self, timerId: Qt.TimerId) -> bool:
    """
    Calls Qt's 'bool QEventDispatcherUNIX::unregisterTimer(Qt::TimerId
    timerId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#unregisterTimer

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.
    """
    #  bool QEventDispatcherUNIX::unregisterTimer(Qt::TimerId timerId)
    return self.uglySide.call(
        'ritual_ZN20QEventDispatcherUNIX15unregisterTimerEN2Qt7TimerIdE',
        timerId.value,
    )

  @overload(QObject)
  @overload(NoneType)
  def unregisterTimers(self, object: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QEventDispatcherUNIX::unregisterTimers(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#unregisterTimers

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QEventDispatcherUNIX::unregisterTimers(QObject *object)
    return self.uglySide.call(
        'ritual_ZN20QEventDispatcherUNIX16unregisterTimersEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  def wakeUp(self) -> None:
    """
    Calls Qt's 'void QEventDispatcherUNIX::wakeUp()'.

    Qt's own words: https://doc.qt.io/qt-6/qeventdispatcherunix.html#wakeUp
    """
    #  void QEventDispatcherUNIX::wakeUp()
    ritual = 'ritual_ZN20QEventDispatcherUNIX6wakeUpEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QEventDispatcherUNIX6wakeUpEv'
    self.uglySide.call(ritual)

  def interrupt(self) -> None:
    """
    Calls Qt's 'void QEventDispatcherUNIX::interrupt()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunix.html#interrupt
    """
    #  void QEventDispatcherUNIX::interrupt()
    self.uglySide.call('ritual_ZN20QEventDispatcherUNIX9interruptEv')
