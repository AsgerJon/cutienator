"""
QChronoTimer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qchronotimer.h, Qt 6.12.0. Changes made here are lost, save
#  'bindableActive', 'bindableInterval', 'bindableSingleShot',
#  'bindableTimerType', 'timeout', written by hand on 2026-12-04, and
#  'callOnTimeout', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteJoin, CuteMixin, Signal, WAIT
from ..occult import Rituals
from . import Qt, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Never, Optional, Union

  from . import QBindable, QMetaObject, QTimerEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTimerEvent = WAIT['QTimerEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QChronoTimer(QObject):
  """
  The cute side of Qt's QChronoTimer: a plain Python object standing in front
  of one C++ QChronoTimer.

  It is built on the cute 'QObject', as Qt's QChronoTimer is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QChronoTimer that has a ritual and that Python can
  call so far, 19 names in all: 'metaObject', 'tr', 'isActive', 'id',
  'setInterval', 'interval', 'remainingTime', 'setTimerType', 'timerType',
  'setSingleShot', 'isSingleShot', 'start', 'stop', 'timeout', 'timerEvent',
  'bindableActive', 'bindableInterval', 'bindableSingleShot',
  'bindableTimerType'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QChronoTimer::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QChronoTimer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QChronoTimer::~QChronoTimer()': the destructor: Python never
    removes a C++ QChronoTimer.

  What has no ritual
  ------------------

  7 of the 33 functions Qt declares: 4 forbidden; 2 not a gap; 1 a template.

  What to expect
  --------------

  - The C++ QChronoTimer is created at the first use, not by
    'QChronoTimer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QChronoTimer.
  - Qt tells when it has removed the C++ QChronoTimer. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's template taking a functor, 'callOnTimeout', is written by hand: any
    callable of Python is taken, as 'callOnTimeout(slot)', and with the
    object the connection goes with first, as 'callOnTimeout(context,
    slot)' or 'callOnTimeout(context, slot, connectionType)'. It connects
    as 'timeout.connect' does, on no ritual of its own.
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
    Calls Qt's 'QString QChronoTimer::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#tr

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
    #  QString QChronoTimer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN12QChronoTimer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QChronoTimer'
  #  The signals Qt declares in QChronoTimer, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('timeout',)

  #  A C++ QChronoTimer Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QChronoTimer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QChronoTimer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QChronoTimer::metaObject() const
    address = self.uglySide.call('ritual_ZNK12QChronoTimer10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QChronoTimer::isActive() const'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#isActive
    """
    #  bool QChronoTimer::isActive() const
    return self.uglySide.call('ritual_ZNK12QChronoTimer8isActiveEv')

  def id(self) -> Qt.TimerId:
    """
    Calls Qt's 'Qt::TimerId QChronoTimer::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#id

    Returns
    -------

    Qt.TimerId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.TimerId(number)'
      gives.
    """
    #  Qt::TimerId QChronoTimer::id() const
    return Qt.TimerId(self.uglySide.call('ritual_ZNK12QChronoTimer2idEv'))

  def interval(self) -> int:
    """
    Calls Qt's 'std::chrono::nanoseconds QChronoTimer::interval() const'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#interval

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::nanoseconds' says.
    """
    #  std::chrono::nanoseconds QChronoTimer::interval() const
    return self.uglySide.call('ritual_ZNK12QChronoTimer8intervalEv')

  def remainingTime(self) -> int:
    """
    Calls Qt's 'std::chrono::nanoseconds QChronoTimer::remainingTime()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#remainingTime

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::nanoseconds' says.
    """
    #  std::chrono::nanoseconds QChronoTimer::remainingTime() const
    return self.uglySide.call('ritual_ZNK12QChronoTimer13remainingTimeEv')

  def timerType(self) -> Qt.TimerType:
    """
    Calls Qt's 'Qt::TimerType QChronoTimer::timerType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#timerType

    Returns
    -------

    Qt.TimerType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.TimerType(number)'
      gives.
    """
    #  Qt::TimerType QChronoTimer::timerType() const
    return Qt.TimerType(self.uglySide.call(
        'ritual_ZNK12QChronoTimer9timerTypeEv',
    ))

  def isSingleShot(self) -> bool:
    """
    Calls Qt's 'bool QChronoTimer::isSingleShot() const'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#isSingleShot
    """
    #  bool QChronoTimer::isSingleShot() const
    return self.uglySide.call('ritual_ZNK12QChronoTimer12isSingleShotEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setInterval(self, nsec: int) -> None:
    """
    Calls Qt's 'void QChronoTimer::setInterval(std::chrono::nanoseconds
    nsec)'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#setInterval

    Parameters
    ----------

    nsec : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::nanoseconds' says. Passed on as it is.
    """
    #  void QChronoTimer::setInterval(std::chrono::nanoseconds nsec)
    self.uglySide.call(
        'ritual_ZN12QChronoTimer11setIntervalENSt6chrono8durationIlSt5ratio'
        'ILl1ELl1000000000EEEE',
        nsec,
    )

  @overload(Qt.TimerType)
  def setTimerType(self, atype: Qt.TimerType) -> None:
    """
    Calls Qt's 'void QChronoTimer::setTimerType(Qt::TimerType atype)'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#setTimerType

    Parameters
    ----------

    atype : Qt.TimerType
      Passed on as its number.
    """
    #  void QChronoTimer::setTimerType(Qt::TimerType atype)
    self.uglySide.call(
        'ritual_ZN12QChronoTimer12setTimerTypeEN2Qt9TimerTypeE', atype.value,
    )

  @overload(bool)
  def setSingleShot(self, singleShot: bool) -> None:
    """
    Calls Qt's 'void QChronoTimer::setSingleShot(bool singleShot)'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#setSingleShot

    Parameters
    ----------

    singleShot : bool
      Passed on as it is.
    """
    #  void QChronoTimer::setSingleShot(bool singleShot)
    self.uglySide.call(
        'ritual_ZN12QChronoTimer13setSingleShotEb', singleShot,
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

  @overload(int)
  @overload(int, QObject)
  @overload(int, NoneType)
  def __init__(self, nsec: int, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QChronoTimer::QChronoTimer(std::chrono::nanoseconds nsec, QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#QChronoTimer

    Parameters
    ----------

    nsec : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::nanoseconds' says. Passed on as it is.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QChronoTimer::QChronoTimer(std::chrono::nanoseconds nsec, QObject
    #      *parent)
    self._noteCreation(QChronoTimer, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN12QChronoTimerC1ENSt6chrono8durationIlSt5ratioILl1ELl1000'
        '000000EEEEP7QObject',
        nsec, self._addressOf(parent),
    ))

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QChronoTimer::QChronoTimer(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#QChronoTimer

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QChronoTimer::QChronoTimer(QObject *parent)
    self._noteCreation(QChronoTimer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QChronoTimerC1EP7QObject',
        self._addressOf(parent),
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

  def start(self) -> None:
    """
    Calls Qt's 'void QChronoTimer::start()'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#start
    """
    #  void QChronoTimer::start()
    self.uglySide.call('ritual_ZN12QChronoTimer5startEv')

  def stop(self) -> None:
    """
    Calls Qt's 'void QChronoTimer::stop()'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#stop
    """
    #  void QChronoTimer::stop()
    self.uglySide.call('ritual_ZN12QChronoTimer4stopEv')

  def timeout(self) -> None:
    """
    Qt's 'void QChronoTimer::timeout(QPrivateSignal a0)': an eldritch signal.
    C++ lets the class alone emit it, so no ritual does; emitting it from
    Python goes through Qt's meta-object, see 'Signal.emitThroughMeta'. A
    program connects to it as to any signal.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#timeout
    """
    Signal.emitThroughMeta(self, 'timeout')

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, e: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QChronoTimer::timerEvent(QTimerEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#timerEvent

    Parameters
    ----------

    e : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QChronoTimer::timerEvent(QTimerEvent *a0)
    ritual = 'ritual_ZN12QChronoTimer10timerEventEP11QTimerEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QChronoTimer10timerEventEP11QTimerEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  def bindableActive(self) -> QBindable:
    """
    Gives the binding of the property 'active', as Qt's 'QBindable<bool>
    QChronoTimer::bindableActive()' does; see 'QBindable'.
    """
    from . import QBindable
    return QBindable(self, 'active')

  def bindableInterval(self) -> QBindable:
    """
    Gives the binding of the property 'interval', as Qt's
    'QBindable<std::chrono::nanoseconds> QChronoTimer::bindableInterval()'
    does; see 'QBindable'.
    """
    from . import QBindable
    return QBindable(self, 'interval')

  def bindableSingleShot(self) -> QBindable:
    """
    Gives the binding of the property 'singleShot', as Qt's 'QBindable<bool>
    QChronoTimer::bindableSingleShot()' does; see 'QBindable'.
    """
    from . import QBindable
    return QBindable(self, 'singleShot')

  def bindableTimerType(self) -> QBindable:
    """
    Gives the binding of the property 'timerType', as Qt's
    'QBindable<Qt::TimerType> QChronoTimer::bindableTimerType()' does; see
    'QBindable'.
    """
    from . import QBindable
    return QBindable(self, 'timerType')

  @overload(Callable)
  def callOnTimeout(self, slot: Callable) -> QMetaObject.Connection:
    """
    Connects a function to 'timeout', as Qt's template
    'QMetaObject::Connection QChronoTimer::callOnTimeout(Args &&...args)'
    does with a functor alone: 'callOnTimeout(slot)'. Written by hand: Qt's
    body is 'QObject::connect(this, &QChronoTimer::timeout, args...)', and
    this is 'self.timeout.connect(slot)'.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#callOnTimeout

    Parameters
    ----------

    slot : Callable
      The function, called with nothing at each timeout. Python holds it
      as 'timeout.connect' holds a function: until 'timeout.disconnect'
      ends the connection or the cute timer goes, a method of an object by
      a weak reference. What it raises is raised where Python was, by
      'Rituals.keepException'.

    Returns
    -------

    QMetaObject.Connection
      The connection Qt made.
    """
    return self.timeout.connect(slot)

  @overload(QObject, Callable)
  @overload(QObject, Callable, Qt.ConnectionType)
  @overload(QObject, Callable, CuteJoin)
  def callOnTimeout(
      self,
      context: QObject,
      slot: Callable,
      connectionType: Union[Qt.ConnectionType, CuteJoin] = (
          Qt.ConnectionType.AutoConnection),
  ) -> QMetaObject.Connection:
    """
    Connects a function to 'timeout' in the context of an object, as Qt's
    template 'QMetaObject::Connection QChronoTimer::callOnTimeout(Args
    &&...args)' does with a context first: 'callOnTimeout(context, slot)'
    and 'callOnTimeout(context, slot, connectionType)'. Written by hand:
    Qt's body is 'QObject::connect(this, &QChronoTimer::timeout, args...)',
    and this connects as 'self.timeout.connect' does, with the context
    given: Qt calls the function in the thread of the context, and ends
    the connection when it removes the context or the timer.

    A function of the class of the context, read through the class as C++
    writes '&Receiver::slot', is called on the context:
    'callOnTimeout(receiver, Receiver.slot)' is
    'callOnTimeout(receiver, receiver.slot)'.

    Written by hand again on 2026-12-12, as 'Signal.connect' connects since
    that day: a join of types of connection is taken, as
    'Qt.ConnectionType.QueuedConnection |
    Qt.ConnectionType.UniqueConnection', and checked before anything is
    connected; a form refused after another was connected leaves none
    connected; and the connection given is that of the first form
    connected now, where it was that of the first form, which
    'UniqueConnection' leaves empty when that form was connected already.

    Qt's own words: https://doc.qt.io/qt-6/qchronotimer.html#callOnTimeout

    Parameters
    ----------

    context : QObject
      The object the connection goes with. None is refused, as Qt makes no
      connection without one.

    slot : Callable
      The function, called with nothing at each timeout. Python holds it
      as 'timeout.connect' holds a function: until 'timeout.disconnect'
      ends the connection or the cute timer goes, a method of an object by
      a weak reference. What it raises is raised where Python was, by
      'Rituals.keepException'.

    connectionType : Union[Qt.ConnectionType, CuteJoin]
      How Qt calls the function, or a join of those, as 'QueuedConnection |
      UniqueConnection'. May be left out, as in Qt: it is then
      Qt.ConnectionType.AutoConnection.

    Returns
    -------

    QMetaObject.Connection
      The connection Qt made, of the first form connected now; an empty
      one, false, when 'UniqueConnection' found the function connected to
      every form already, as Qt gives.

    Raises
    ------

    TypeException
      'connectionType' is a join of members of another enum, or by '&' or
      '^'; see 'Signal._readConnectionType'. Nothing is connected then.

    ValueError
      'connectionType' joins two ways of calling. Nothing is connected
      then.

    RuntimeError
      Qt refused the connection. Nothing is connected then.
    """
    name = getattr(slot, '__name__', None)
    if isinstance(name, str) and getattr(type(context), name, None) is slot:
      #  The function the class of the context holds under that name:
      #  read through the context, a method of it.
      slot = getattr(context, name)
    signal = self.timeout
    #  Refused before anything is connected, as 'Signal.connect' does.
    signal._readConnectionType(connectionType)
    methods = signal._chooseMethods(signal._findMethods(self), slot, self)
    made = []  # type: List[QMetaObject.Connection]
    try:
      for method in methods:
        made.append(signal._connectMethod(
            self, method, slot, context, connectionType))
    except BaseException:
      #  A form refused after another was connected: none stays.
      for connection in made:
        QObject.disconnect(connection)
      raise
    #  With 'UniqueConnection', a form connected already gives an empty
    #  connection: the one of a form connected now is given.
    for connection in made:
      if connection:
        return connection
    return made[0]
