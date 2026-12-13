"""
QAbstractEventDispatcherV2 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstracteventdispatcher.h, Qt 6.12.0. Changes made here are lost,
#  save '__init__', '__virtual_functions__', 'registerTimer',
#  'unregisterTimer', 'timersForObject', 'remainingTime', '_requireWritten',
#  '_refuseOwnCall', '__abstract_anew__', written by hand on 2026-12-12 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute.meta import MissingImplementation

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import Qt, QAbstractEventDispatcher, QEventLoop, QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QDeadlineTimer, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeadlineTimer = WAIT['QDeadlineTimer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractEventDispatcherV2(QAbstractEventDispatcher):
  """
  The cute side of Qt's QAbstractEventDispatcherV2: a plain Python object
  standing in front of one C++ QAbstractEventDispatcherV2.

  It is built on the cute 'QAbstractEventDispatcher', as Qt's
  QAbstractEventDispatcherV2 is built on Qt's QAbstractEventDispatcher, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractEventDispatcherV2 that has a ritual and
  that Python can call so far, 8 names in all: 'metaObject', 'tr',
  'registerTimer', 'unregisterTimer', 'timersForObject', 'remainingTime',
  'processEventsWithDeadline', 'registeredTimers'. It can be made from
  Python, in 1 way, by a class of a program built on it that writes every
  abstract method Qt leaves open; see '__init__', written by hand on
  2026-12-12.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractEventDispatcherV2::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QAbstractEventDispatcherV2::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractEventDispatcherV2::~QAbstractEventDispatcherV2()': the
    destructor: Python never removes a C++ QAbstractEventDispatcherV2.

  What has no ritual
  ------------------

  5 of the 20 functions Qt declares: 5 not a gap.

  What to expect
  --------------

  - The C++ QAbstractEventDispatcherV2 a class of a program built on it
    makes is made at once, by '__init__', of the Cute++ class
    CuteQAbstractEventDispatcherV2, which hands Qt's calls of the functions
    the class writes anew to Python.
  - Qt's four new abstract methods, 'registerTimer' and 'unregisterTimer'
    of a Qt.TimerId, 'timersForObject' and 'remainingTime' of a
    Qt.TimerId, call Qt's own on a dispatcher Qt made, as the one
    'QAbstractEventDispatcher.instance()' gives, and are written by a
    class of a program built on this one; '__init__' refuses a class that
    leaves one unwritten. Written by hand on 2026-12-12.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractEventDispatcherV2.
  - Qt tells when it has removed the C++ QAbstractEventDispatcherV2. Every
    call on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QAbstractEventDispatcherV2::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html#tr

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
    #  QString QAbstractEventDispatcherV2::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN26QAbstractEventDispatcherV22trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractEventDispatcherV2'

  #  A C++ QAbstractEventDispatcherV2 Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractEventDispatcherV2'

  #  The functions Qt calls itself that QAbstractEventDispatcherV2 is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes. Written by hand on 2026-12-12:
  #  Qt's four new abstract methods, under the keys the Cute++ class takes
  #  them by, those of the functions of QAbstractEventDispatcher they stand
  #  for; a span of time as its count of nanoseconds.
  __virtual_functions__ = {
      'processEventsWithDeadline': (
          ('_ZN26QAbstractEventDispatcherV225processEventsWithDeadlineE6QFl'
           'agsIN10QEventLoop17ProcessEventsFlagEE14QDeadlineTimer',
           ('bool', 'number', ''),
           (
               ('int', 'flags', 'QtCore:QEventLoop.ProcessEventsFlag'),
               ('address', 'value', 'QtCore:QDeadlineTimer'),
           )),
      ),
      'registerTimer': (
          ('_ZN24QAbstractEventDispatcher13registerTimerEN2Qt7TimerIdENSt6c'
           'hrono8durationIlSt5ratioILl1ELl1000000000EEEENS0_9TimerTypeEP7Q'
           'Object',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtCore:Qt.TimerId'),
               ('long long', 'number', ''),
               ('int', 'enum', 'QtCore:Qt.TimerType'),
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'unregisterTimer': (
          ('_ZN24QAbstractEventDispatcher15unregisterTimerEN2Qt7TimerIdE',
           ('bool', 'number', ''),
           (
               ('int', 'enum', 'QtCore:Qt.TimerId'),
           )),
      ),
      'timersForObject': (
          ('_ZNK24QAbstractEventDispatcher15timersForObjectEP7QObject',
           ('address', 'list',
            'QList|QtCore:QAbstractEventDispatcher.TimerInfoV2'),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'remainingTime': (
          ('_ZNK24QAbstractEventDispatcher13remainingTimeEN2Qt7TimerIdE',
           ('long long', 'number', ''),
           (
               ('int', 'enum', 'QtCore:Qt.TimerId'),
           )),
      ),
  }

  #  Qt's four new abstract methods, each by its name, as worktoy names an
  #  abstract method it holds a class to, for '_requireWritten'.
  __abstract_anew__ = (
      ('registerTimer', 'registerTimer(TimerId, int, TimerType, QObject)'),
      ('unregisterTimer', 'unregisterTimer(TimerId)'),
      ('timersForObject', 'timersForObject(QObject)'),
      ('remainingTime', 'remainingTime(TimerId)'),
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
    Calls Qt's 'const QMetaObject *QAbstractEventDispatcherV2::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractEventDispatcherV2::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QAbstractEventDispatcherV210metaObjectEv',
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
    QAbstractEventDispatcherV2::timersForObject(QObject *object) const'.

    In Qt it is an abstract method of QAbstractEventDispatcherV2: a class
    built on it writes it, and Qt calls what it wrote, in the shape of this
    function. It is no worktoy '@abstract', which would do nothing on a
    dispatcher Qt made, as the one 'QAbstractEventDispatcher.instance()'
    gives, where this calls Qt's own; '__init__' refuses a class of a
    program that leaves it unwritten. Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html#timersForObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QAbstractEventDispatcher.TimerInfoV2]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcherV2, as 'super().timersForObject(object)': Qt
      has no 'timersForObject' of its own to run.
    """
    if self.uglySide.isOurs():
      self._refuseOwnCall('timersForObject')
    #  QList<TimerInfoV2> QAbstractEventDispatcherV2::timersForObject(QObject
    #      *object) const
    address = self.uglySide.call(
        'ritual_ZNK26QAbstractEventDispatcherV215timersForObjectEP7QObject',
        self._addressOf(object),
    )
    return QList[QAbstractEventDispatcher.TimerInfoV2]._cuteOwning(address)

  @overload(Qt.TimerId)
  def remainingTime(self, timerId: Qt.TimerId) -> int:
    """
    Calls Qt's 'Duration
    QAbstractEventDispatcherV2::remainingTime(Qt::TimerId timerId) const'.

    In Qt it is an abstract method of QAbstractEventDispatcherV2: a class
    built on it writes it, and Qt calls what it wrote, in the shape of this
    function. It is no worktoy '@abstract', which would do nothing on a
    dispatcher Qt made, as the one 'QAbstractEventDispatcher.instance()'
    gives, where this calls Qt's own; '__init__' refuses a class of a
    program that leaves it unwritten. Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html#remainingTime

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'QAbstractEventDispatcher::Duration' says.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcherV2, as 'super().remainingTime(timerId)': Qt has
      no 'remainingTime' of its own to run.
    """
    if self.uglySide.isOurs():
      self._refuseOwnCall('remainingTime')
    #  Duration QAbstractEventDispatcherV2::remainingTime(Qt::TimerId
    #      timerId) const
    return self.uglySide.call(
        'ritual_ZNK26QAbstractEventDispatcherV213remainingTimeEN2Qt7TimerId'
        'E',
        timerId.value,
    )

  @overload(int)
  def remainingTime(self, timerId: int) -> int:
    """
    Calls Qt's 'int QAbstractEventDispatcherV2::remainingTime(int timerId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html#remainingTime

    Parameters
    ----------

    timerId : int
      Passed on as it is.
    """
    #  int QAbstractEventDispatcherV2::remainingTime(int timerId)
    return self.uglySide.call(
        'ritual_ZN26QAbstractEventDispatcherV213remainingTimeEi', timerId,
    )

  @overload(QObject)
  @overload(NoneType)
  def registeredTimers(
      self,
      object: Optional[QObject],
  ) -> QList[QAbstractEventDispatcher.TimerInfo]:
    """
    Calls Qt's 'QList<TimerInfo>
    QAbstractEventDispatcherV2::registeredTimers(QObject *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html#registeredTimers

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QAbstractEventDispatcher.TimerInfo]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<TimerInfo> QAbstractEventDispatcherV2::registeredTimers(QObject
    #      *object) const
    address = self.uglySide.call(
        'ritual_ZNK26QAbstractEventDispatcherV216registeredTimersEP7QObject',
        self._addressOf(object),
    )
    return QList[QAbstractEventDispatcher.TimerInfo]._cuteOwning(address)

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
    Makes the C++ object at once, by Qt's
    'QAbstractEventDispatcherV2::QAbstractEventDispatcherV2(QObject
    *parent)': a CuteQAbstractEventDispatcherV2, the Cute++ class of
    'q_abstract_event_dispatcher_v2.cpp', which hands Qt's calls of each
    function the class of the program writes anew to Python. Written by
    hand on 2026-12-12, on the ritual written by hand
    'ritual_ZN26QAbstractEventDispatcherV2C1EP7QObject'.

    Qt declares the class abstract, and so it is here: an object is made
    only of a class of a program built on it that writes every abstract
    method Qt leaves open. worktoy's '@abstract' holds that class to those
    of QAbstractEventDispatcher: 'processEvents', 'registerSocketNotifier',
    'unregisterSocketNotifier', 'unregisterTimers', 'wakeUp' and
    'interrupt'. This holds it to Qt's four new ones: 'registerTimer' and
    'unregisterTimer' of a Qt.TimerId, 'timersForObject', and
    'remainingTime' of a Qt.TimerId; see '_requireWritten'. A span of time
    is handed over and given back as its count of nanoseconds. The old
    'registerTimer', 'unregisterTimer', 'registeredTimers' and
    'remainingTime' of a timer as an 'int' Qt writes itself, calling the
    new ones, and declares 'final': Qt never calls one a class of a program
    writes anew, and a class writing 'registeredTimers' anew is refused.

    Qt's own words: https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Raises
    ------

    MissingImplementation
      The class of the object leaves one of Qt's four new abstract methods
      unwritten. Raised before the C++ object is made.
    """
    self._requireWritten()
    #  QAbstractEventDispatcherV2::QAbstractEventDispatcherV2(QObject
    #      *parent)
    self._noteCreation(QAbstractEventDispatcherV2, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QAbstractEventDispatcherV2C1EP7QObject',
        self._addressOf(parent),
    ))

  def _requireWritten(self) -> None:
    """
    Refuses to make an object of a class of a program that leaves one of
    Qt's four new abstract methods of QAbstractEventDispatcherV2 unwritten,
    as worktoy refuses one leaving an '@abstract' method unwritten, and
    naming each as worktoy does. They are no worktoy '@abstract': that
    would leave each doing nothing on a dispatcher Qt made, where the
    function of this class calls Qt's own. Written by hand on 2026-12-12.

    Raises
    ------

    MissingImplementation
      A name of '__abstract_anew__' that no class of the program writes.
    """
    written = self._findWritten()[0]
    missing = [label for name, label in self.__abstract_anew__ if not any(
        self._wroteItself(one, name) for one in written)]
    if missing:
      raise MissingImplementation(type(self), *missing)

  def _refuseOwnCall(self, name: str) -> None:
    """
    Raises for one of Qt's four new abstract methods called on an object of
    a class of a program, whose C++ object is of the Cute++ class: Qt has
    no function of its own to run, and calling C++ would call the function
    the program wrote, or this one again. Written by hand on 2026-12-12.

    Raises
    ------

    NotImplementedError
      Always.
    """
    infoSpec = """Qt's QAbstractEventDispatcherV2 has no '%s' of its own:
    it is an abstract method, which '%s' writes itself, taking what Qt's
    own takes."""
    info = infoSpec % (name, type(self).__name__)
    raise NotImplementedError(' '.join(info.split()))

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
    Calls Qt's 'void QAbstractEventDispatcherV2::registerTimer(Qt::TimerId
    timerId, Duration interval, Qt::TimerType timerType, QObject *object)'.

    In Qt it is an abstract method of QAbstractEventDispatcherV2: a class
    built on it writes it, and Qt calls what it wrote, in the shape of this
    function. It is no worktoy '@abstract', which would do nothing on a
    dispatcher Qt made, as the one 'QAbstractEventDispatcher.instance()'
    gives, where this calls Qt's own; '__init__' refuses a class of a
    program that leaves it unwritten. Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html#registerTimer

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcherV2, as 'super().registerTimer(timerId, ...)':
      Qt has no 'registerTimer' of its own to run.
    """
    if self.uglySide.isOurs():
      self._refuseOwnCall('registerTimer')
    #  void QAbstractEventDispatcherV2::registerTimer(Qt::TimerId timerId,
    #      Duration interval, Qt::TimerType timerType, QObject *object)
    self.uglySide.call(
        'ritual_ZN26QAbstractEventDispatcherV213registerTimerEN2Qt7TimerIdE'
        'NSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEENS0_9TimerTypeEP'
        '7QObject',
        timerId.value, interval, timerType.value, self._addressOf(object),
    )

  @overload(int, int, Qt.TimerType, QObject)
  @overload(int, int, Qt.TimerType, NoneType)
  def registerTimer(
      self,
      timerId: int,
      interval: int,
      timerType: Qt.TimerType,
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QAbstractEventDispatcherV2::registerTimer(int timerId,
    qint64 interval, Qt::TimerType timerType, QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html#registerTimer

    Parameters
    ----------

    timerId : int
      Passed on as it is.

    interval : int
      Passed on as it is.

    timerType : Qt.TimerType
      Passed on as its number.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractEventDispatcherV2::registerTimer(int timerId, qint64
    #      interval, Qt::TimerType timerType, QObject *object)
    self.uglySide.call(
        'ritual_ZN26QAbstractEventDispatcherV213registerTimerEixN2Qt9TimerT'
        'ypeEP7QObject',
        timerId, interval, timerType.value, self._addressOf(object),
    )

  @overload(Qt.TimerId)
  def unregisterTimer(self, timerId: Qt.TimerId) -> bool:
    """
    Calls Qt's 'bool QAbstractEventDispatcherV2::unregisterTimer(Qt::TimerId
    timerId)'.

    In Qt it is an abstract method of QAbstractEventDispatcherV2: a class
    built on it writes it, and Qt calls what it wrote, in the shape of this
    function. It is no worktoy '@abstract', which would do nothing on a
    dispatcher Qt made, as the one 'QAbstractEventDispatcher.instance()'
    gives, where this calls Qt's own; '__init__' refuses a class of a
    program that leaves it unwritten. Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html#unregisterTimer

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcherV2, as 'super().unregisterTimer(timerId)': Qt
      has no 'unregisterTimer' of its own to run.
    """
    if self.uglySide.isOurs():
      self._refuseOwnCall('unregisterTimer')
    #  bool QAbstractEventDispatcherV2::unregisterTimer(Qt::TimerId timerId)
    return self.uglySide.call(
        'ritual_ZN26QAbstractEventDispatcherV215unregisterTimerEN2Qt7TimerI'
        'dE',
        timerId.value,
    )

  @overload(int)
  def unregisterTimer(self, timerId: int) -> bool:
    """
    Calls Qt's 'bool QAbstractEventDispatcherV2::unregisterTimer(int
    timerId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html#unregisterTimer

    Parameters
    ----------

    timerId : int
      Passed on as it is.
    """
    #  bool QAbstractEventDispatcherV2::unregisterTimer(int timerId)
    return self.uglySide.call(
        'ritual_ZN26QAbstractEventDispatcherV215unregisterTimerEi', timerId,
    )

  @overload(QEventLoop.ProcessEventsFlags, QDeadlineTimer)
  def processEventsWithDeadline(
      self,
      flags: QEventLoop.ProcessEventsFlags,
      deadline: QDeadlineTimer,
  ) -> bool:
    """
    Calls Qt's 'bool
    QAbstractEventDispatcherV2::processEventsWithDeadline(QEventLoop::
    ProcessEventsFlags flags, QDeadlineTimer deadline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcherv2.html

    Parameters
    ----------

    flags : QEventLoop.ProcessEventsFlags
      Passed on as its number.

    deadline : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool QAbstractEventDispatcherV2::processEventsWithDeadline(
    #      QEventLoop::ProcessEventsFlags flags, QDeadlineTimer deadline)
    ritual = (
        'ritual_ZN26QAbstractEventDispatcherV225processEventsWithDeadlineE6'
        'QFlagsIN10QEventLoop17ProcessEventsFlagEE14QDeadlineTimer')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QAbstractEventDispatcherV225processEventsWithDead'
          'lineE6QFlagsIN10QEventLoop17ProcessEventsFlagEE14QDeadlineTimer')
    return self.uglySide.call(ritual, flags.value, self._valueOf(deadline))
