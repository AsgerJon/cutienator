"""
QDeadlineTimer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qdeadlinetimer.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import Qt


class QDeadlineTimer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDeadlineTimer: a plain Python object standing in
  front of one C++ QDeadlineTimer.

  C++ hands a QDeadlineTimer around as a copy, so every C++ QDeadlineTimer
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDeadlineTimer that has a ritual and that Python can
  call so far, 28 names in all: 'swap', 'isForever', 'hasExpired',
  'timerType', 'setTimerType', 'remainingTime', 'remainingTimeNSecs',
  'setRemainingTime', 'setPreciseRemainingTime', 'deadline', 'deadlineNSecs',
  'setDeadline', 'setPreciseDeadline', 'addNSecs', 'current', '__add__',
  '__radd__', '__sub__', '__iadd__', '__isub__', 'remainingTimeAsDuration',
  '__eq__', '__ne__', '__lt__', '__gt__', '__le__', '__ge__',
  'rawRemainingTimeNSecs'. It can be made from Python, in 5 ways; see
  '__init__'. The data members of Qt's QDeadlineTimer that Python can read
  are attributes, 3 in all: 't1', 't2', 'type'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDeadlineTimer::~QDeadlineTimer()': the destructor: Python removes
    its C++ QDeadlineTimer by it, and has no other use for it.

  What has no ritual
  ------------------

  7 of the 42 functions Qt declares: 7 a template.

  What to expect
  --------------

  - The C++ QDeadlineTimer is created at the first use, not by
    'QDeadlineTimer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDeadlineTimer back gives a copy the ritual made for
    Python, in a new cute QDeadlineTimer.
  """

  #  The enums Qt writes inside QDeadlineTimer, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ForeverConstant(CuteNum, scoped=True):
    """
    The enum 'QDeadlineTimer::ForeverConstant' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Forever = Kee[int](0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS, int)
  def addNSecs(dt: QDeadlineTimer, nsecs: int) -> QDeadlineTimer:
    """
    Calls Qt's 'QDeadlineTimer QDeadlineTimer::addNSecs(QDeadlineTimer dt,
    qint64 nsecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#addNSecs

    Parameters
    ----------

    dt : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.

    nsecs : int
      Passed on as it is.

    Returns
    -------

    QDeadlineTimer
      A new cute QDeadlineTimer around the copy Qt gave back. Python owns it.
    """
    #  QDeadlineTimer QDeadlineTimer::addNSecs(QDeadlineTimer dt, qint64
    #      nsecs)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QDeadlineTimer8addNSecsES_x',
        CuteMixin._valueOf(dt), nsecs,
    )
    return QDeadlineTimer._cuteOwning(address)

  @staticmethod
  @overload()
  @overload(Qt.TimerType)
  def current(
      timerType: Qt.TimerType = Qt.TimerType.CoarseTimer,
  ) -> QDeadlineTimer:
    """
    Calls Qt's 'QDeadlineTimer QDeadlineTimer::current(Qt::TimerType
    timerType)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#current

    Parameters
    ----------

    timerType : Qt.TimerType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TimerType.CoarseTimer.

    Returns
    -------

    QDeadlineTimer
      A new cute QDeadlineTimer around the copy Qt gave back. Python owns it.
    """
    #  QDeadlineTimer QDeadlineTimer::current(Qt::TimerType timerType)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QDeadlineTimer7currentEN2Qt9TimerTypeE',
        timerType.value,
    )
    return QDeadlineTimer._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDeadlineTimer'

  #  What C++ makes a QDeadlineTimer of, unasked, where a QDeadlineTimer is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QDeadlineTimer is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QDeadlineTimer.ForeverConstant',)

  #  Qt's '~QDeadlineTimer()'. Naming it makes this a value class: Python
  #  owns every C++ QDeadlineTimer behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QDeadlineTimerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDeadlineTimer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  t1 = Field()
  t2 = Field()
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @t1.GET
  def _getT1(self) -> int:
    """
    Reads Qt's data member 'qint64 QDeadlineTimer::t1'.
    """
    #  reads the data member qint64 QDeadlineTimer::t1
    return self.uglySide.call('ritual_get_14QDeadlineTimer2t1')

  @t2.GET
  def _getT2(self) -> int:
    """
    Reads Qt's data member 'unsigned int QDeadlineTimer::t2'.
    """
    #  reads the data member unsigned int QDeadlineTimer::t2
    return self.uglySide.call('ritual_get_14QDeadlineTimer2t2')

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'unsigned int QDeadlineTimer::type'.
    """
    #  reads the data member unsigned int QDeadlineTimer::type
    return self.uglySide.call('ritual_get_14QDeadlineTimer4type')

  def isForever(self) -> bool:
    """
    Calls Qt's 'bool QDeadlineTimer::isForever() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#isForever
    """
    #  bool QDeadlineTimer::isForever() const
    return self.uglySide.call('ritual_ZNK14QDeadlineTimer9isForeverEv')

  def hasExpired(self) -> bool:
    """
    Calls Qt's 'bool QDeadlineTimer::hasExpired() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#hasExpired
    """
    #  bool QDeadlineTimer::hasExpired() const
    return self.uglySide.call('ritual_ZNK14QDeadlineTimer10hasExpiredEv')

  def timerType(self) -> Qt.TimerType:
    """
    Calls Qt's 'Qt::TimerType QDeadlineTimer::timerType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#timerType

    Returns
    -------

    Qt.TimerType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.TimerType(number)'
      gives.
    """
    #  Qt::TimerType QDeadlineTimer::timerType() const
    return Qt.TimerType(self.uglySide.call(
        'ritual_ZNK14QDeadlineTimer9timerTypeEv',
    ))

  def remainingTime(self) -> int:
    """
    Calls Qt's 'qint64 QDeadlineTimer::remainingTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#remainingTime
    """
    #  qint64 QDeadlineTimer::remainingTime() const
    return self.uglySide.call('ritual_ZNK14QDeadlineTimer13remainingTimeEv')

  def remainingTimeNSecs(self) -> int:
    """
    Calls Qt's 'qint64 QDeadlineTimer::remainingTimeNSecs() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeadlinetimer.html#remainingTimeNSecs
    """
    #  qint64 QDeadlineTimer::remainingTimeNSecs() const
    return self.uglySide.call(
        'ritual_ZNK14QDeadlineTimer18remainingTimeNSecsEv',
    )

  def deadline(self) -> int:
    """
    Calls Qt's 'qint64 QDeadlineTimer::deadline() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#deadline
    """
    #  qint64 QDeadlineTimer::deadline() const
    return self.uglySide.call('ritual_ZNK14QDeadlineTimer8deadlineEv')

  def deadlineNSecs(self) -> int:
    """
    Calls Qt's 'qint64 QDeadlineTimer::deadlineNSecs() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#deadlineNSecs
    """
    #  qint64 QDeadlineTimer::deadlineNSecs() const
    return self.uglySide.call('ritual_ZNK14QDeadlineTimer13deadlineNSecsEv')

  def remainingTimeAsDuration(self) -> int:
    """
    Calls Qt's 'std::chrono::nanoseconds
    QDeadlineTimer::remainingTimeAsDuration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeadlinetimer.html#remainingTimeAsDuration

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::nanoseconds' says.
    """
    #  std::chrono::nanoseconds QDeadlineTimer::remainingTimeAsDuration()
    #      const
    return self.uglySide.call(
        'ritual_ZNK14QDeadlineTimer23remainingTimeAsDurationEv',
    )

  def rawRemainingTimeNSecs(self) -> int:
    """
    Calls Qt's 'qint64 QDeadlineTimer::rawRemainingTimeNSecs() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeadlinetimer.html#rawRemainingTimeNSecs
    """
    #  qint64 QDeadlineTimer::rawRemainingTimeNSecs() const
    return self.uglySide.call(
        'ritual_ZNK14QDeadlineTimer21rawRemainingTimeNSecsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @t1.SET
  def _setT1(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QDeadlineTimer::t1'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('t1', value, int)
    #  writes the data member qint64 QDeadlineTimer::t1
    self.uglySide.call('ritual_set_14QDeadlineTimer2t1', value)

  @t2.SET
  def _setT2(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int QDeadlineTimer::t2'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('t2', value, int)
    #  writes the data member unsigned int QDeadlineTimer::t2
    self.uglySide.call('ritual_set_14QDeadlineTimer2t2', value)

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int QDeadlineTimer::type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member unsigned int QDeadlineTimer::type
    self.uglySide.call('ritual_set_14QDeadlineTimer4type', value)

  @overload(Qt.TimerType)
  def setTimerType(self, type: Qt.TimerType) -> None:
    """
    Calls Qt's 'void QDeadlineTimer::setTimerType(Qt::TimerType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#setTimerType

    Parameters
    ----------

    type : Qt.TimerType
      Passed on as its number.
    """
    #  void QDeadlineTimer::setTimerType(Qt::TimerType type)
    self.uglySide.call(
        'ritual_ZN14QDeadlineTimer12setTimerTypeEN2Qt9TimerTypeE',
        type.value,
    )

  @overload(int)
  @overload(int, Qt.TimerType)
  def setRemainingTime(
      self,
      msecs: int,
      type: Qt.TimerType = Qt.TimerType.CoarseTimer,
  ) -> None:
    """
    Calls Qt's 'void QDeadlineTimer::setRemainingTime(qint64 msecs,
    Qt::TimerType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeadlinetimer.html#setRemainingTime

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    type : Qt.TimerType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TimerType.CoarseTimer.
    """
    #  void QDeadlineTimer::setRemainingTime(qint64 msecs, Qt::TimerType
    #      type)
    self.uglySide.call(
        'ritual_ZN14QDeadlineTimer16setRemainingTimeExN2Qt9TimerTypeE',
        msecs, type.value,
    )

  @overload(int)
  @overload(int, int)
  @overload(int, int, Qt.TimerType)
  def setPreciseRemainingTime(
      self,
      secs: int,
      nsecs: int = 0,
      type: Qt.TimerType = Qt.TimerType.CoarseTimer,
  ) -> None:
    """
    Calls Qt's 'void QDeadlineTimer::setPreciseRemainingTime(qint64 secs,
    qint64 nsecs, Qt::TimerType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeadlinetimer.html#setPreciseRemainingTime

    Parameters
    ----------

    secs : int
      Passed on as it is.

    nsecs : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    type : Qt.TimerType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TimerType.CoarseTimer.
    """
    #  void QDeadlineTimer::setPreciseRemainingTime(qint64 secs, qint64
    #      nsecs, Qt::TimerType type)
    self.uglySide.call(
        'ritual_ZN14QDeadlineTimer23setPreciseRemainingTimeExxN2Qt9TimerTyp'
        'eE',
        secs, nsecs, type.value,
    )

  @overload(int)
  @overload(int, Qt.TimerType)
  def setDeadline(
      self,
      msecs: int,
      timerType: Qt.TimerType = Qt.TimerType.CoarseTimer,
  ) -> None:
    """
    Calls Qt's 'void QDeadlineTimer::setDeadline(qint64 msecs, Qt::TimerType
    timerType)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#setDeadline

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    timerType : Qt.TimerType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TimerType.CoarseTimer.
    """
    #  void QDeadlineTimer::setDeadline(qint64 msecs, Qt::TimerType
    #      timerType)
    self.uglySide.call(
        'ritual_ZN14QDeadlineTimer11setDeadlineExN2Qt9TimerTypeE',
        msecs, timerType.value,
    )

  @overload(int)
  @overload(int, int)
  @overload(int, int, Qt.TimerType)
  def setPreciseDeadline(
      self,
      secs: int,
      nsecs: int = 0,
      type: Qt.TimerType = Qt.TimerType.CoarseTimer,
  ) -> None:
    """
    Calls Qt's 'void QDeadlineTimer::setPreciseDeadline(qint64 secs, qint64
    nsecs, Qt::TimerType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeadlinetimer.html#setPreciseDeadline

    Parameters
    ----------

    secs : int
      Passed on as it is.

    nsecs : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    type : Qt.TimerType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TimerType.CoarseTimer.
    """
    #  void QDeadlineTimer::setPreciseDeadline(qint64 secs, qint64 nsecs,
    #      Qt::TimerType type)
    self.uglySide.call(
        'ritual_ZN14QDeadlineTimer18setPreciseDeadlineExxN2Qt9TimerTypeE',
        secs, nsecs, type.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDeadlineTimer:
    """
    Gives a new QDeadlineTimer made by Qt's copy constructor: a C++
    QDeadlineTimer of its own, which Python owns, holding what this one
    holds.
    """
    return QDeadlineTimer(self)

  def __deepcopy__(self, memo: dict) -> QDeadlineTimer:
    """As '__copy__': C++ copies a QDeadlineTimer whole."""
    return QDeadlineTimer(self)

  @overload(int)
  def __add__(self, msecs: int) -> QDeadlineTimer:
    """
    Calls Qt's 'QDeadlineTimer operator+(QDeadlineTimer dt, qint64 msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator+

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    Returns
    -------

    QDeadlineTimer
      A new cute QDeadlineTimer around the copy Qt gave back. Python owns it.
    """
    #  QDeadlineTimer operator+(QDeadlineTimer dt, qint64 msecs)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zpl14QDeadlineTimerx',
        CuteMixin._valueOf(self), msecs,
    )
    return QDeadlineTimer._cuteOwning(address)

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(int)
  def __radd__(self, msecs: int) -> QDeadlineTimer:
    """
    Calls Qt's 'QDeadlineTimer operator+(qint64 msecs, QDeadlineTimer dt)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator+

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    Returns
    -------

    QDeadlineTimer
      A new cute QDeadlineTimer around the copy Qt gave back. Python owns it.
    """
    #  QDeadlineTimer operator+(qint64 msecs, QDeadlineTimer dt)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zplx14QDeadlineTimer',
        msecs, CuteMixin._valueOf(self),
    )
    return QDeadlineTimer._cuteOwning(address)

  @overload.fallback
  def __radd__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(int)
  def __sub__(self, msecs: int) -> QDeadlineTimer:
    """
    Calls Qt's 'QDeadlineTimer operator-(QDeadlineTimer dt, qint64 msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator-

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    Returns
    -------

    QDeadlineTimer
      A new cute QDeadlineTimer around the copy Qt gave back. Python owns it.
    """
    #  QDeadlineTimer operator-(QDeadlineTimer dt, qint64 msecs)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zmi14QDeadlineTimerx',
        CuteMixin._valueOf(self), msecs,
    )
    return QDeadlineTimer._cuteOwning(address)

  @overload(THIS)
  def __sub__(self, dt2: QDeadlineTimer) -> int:
    """
    Calls Qt's 'qint64 operator-(QDeadlineTimer dt1, QDeadlineTimer dt2)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator-

    Parameters
    ----------

    dt2 : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  qint64 operator-(QDeadlineTimer dt1, QDeadlineTimer dt2)
    return Rituals.callFrom(
        'QtCore', 'ritual_Zmi14QDeadlineTimerS_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(dt2),
    )

  @overload.fallback
  def __sub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(int)
  def __iadd__(self, msecs: int) -> QDeadlineTimer:
    """
    Calls Qt's 'QDeadlineTimer &QDeadlineTimer::operator+=(qint64 msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator+=

    Parameters
    ----------

    msecs : int
      Passed on as it is.
    """
    #  QDeadlineTimer &QDeadlineTimer::operator+=(qint64 msecs)
    self.uglySide.call('ritual_ZN14QDeadlineTimerpLEx', msecs)
    return self

  @overload.fallback
  def __iadd__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(int)
  def __isub__(self, msecs: int) -> QDeadlineTimer:
    """
    Calls Qt's 'QDeadlineTimer &QDeadlineTimer::operator-=(qint64 msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator-=

    Parameters
    ----------

    msecs : int
      Passed on as it is.
    """
    #  QDeadlineTimer &QDeadlineTimer::operator-=(qint64 msecs)
    self.uglySide.call('ritual_ZN14QDeadlineTimermIEx', msecs)
    return self

  @overload.fallback
  def __isub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, rhs: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool operator==(const QDeadlineTimer &lhs, const
    QDeadlineTimer &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator==

    Parameters
    ----------

    rhs : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool operator==(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK14QDeadlineTimerS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool operator!=(const QDeadlineTimer &lhs, const
    QDeadlineTimer &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator!=

    Parameters
    ----------

    rhs : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool operator!=(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK14QDeadlineTimerS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, rhs: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool operator<(const QDeadlineTimer &lhs, const
    QDeadlineTimer &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator<

    Parameters
    ----------

    rhs : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool operator<(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK14QDeadlineTimerS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool operator>(const QDeadlineTimer &lhs, const
    QDeadlineTimer &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator>

    Parameters
    ----------

    rhs : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool operator>(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK14QDeadlineTimerS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool operator<=(const QDeadlineTimer &lhs, const
    QDeadlineTimer &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator<=

    Parameters
    ----------

    rhs : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool operator<=(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK14QDeadlineTimerS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool operator>=(const QDeadlineTimer &lhs, const
    QDeadlineTimer &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#operator>=

    Parameters
    ----------

    rhs : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool operator>=(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK14QDeadlineTimerS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDeadlineTimer::QDeadlineTimer()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#QDeadlineTimer
    """
    #  QDeadlineTimer::QDeadlineTimer()
    self._noteCreation(QDeadlineTimer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QDeadlineTimerC1Ev',
    ))

  @overload(Qt.TimerType)
  def __init__(self, type_: Qt.TimerType) -> None:
    """
    Notes what was given, for Qt's
    'QDeadlineTimer::QDeadlineTimer(Qt::TimerType type_)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#QDeadlineTimer

    Parameters
    ----------

    type_ : Qt.TimerType
      Passed on as its number.
    """
    #  QDeadlineTimer::QDeadlineTimer(Qt::TimerType type_)
    self._noteCreation(QDeadlineTimer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QDeadlineTimerC1EN2Qt9TimerTypeE', type_.value,
    ))

  @overload(ForeverConstant)
  @overload(ForeverConstant, Qt.TimerType)
  def __init__(
      self,
      msecs: ForeverConstant,
      type_: Qt.TimerType = Qt.TimerType.CoarseTimer,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDeadlineTimer::QDeadlineTimer(ForeverConstant a0, Qt::TimerType
    type_)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#QDeadlineTimer

    Parameters
    ----------

    msecs : ForeverConstant
      Passed on as its number.

    type_ : Qt.TimerType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TimerType.CoarseTimer.
    """
    #  QDeadlineTimer::QDeadlineTimer(ForeverConstant a0, Qt::TimerType
    #      type_)
    self._noteCreation(QDeadlineTimer, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QDeadlineTimerC1ENS_15ForeverConstantEN2Qt9TimerTypeE',
        msecs.value, type_.value,
    ))

  @overload(int)
  @overload(int, Qt.TimerType)
  def __init__(
      self,
      msecs: int,
      type: Qt.TimerType = Qt.TimerType.CoarseTimer,
  ) -> None:
    """
    Notes what was given, for Qt's 'QDeadlineTimer::QDeadlineTimer(qint64
    msecs, Qt::TimerType type)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#QDeadlineTimer

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    type : Qt.TimerType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TimerType.CoarseTimer.
    """
    #  QDeadlineTimer::QDeadlineTimer(qint64 msecs, Qt::TimerType type)
    self._noteCreation(QDeadlineTimer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QDeadlineTimerC1ExN2Qt9TimerTypeE',
        msecs, type.value,
    ))

  @overload(THIS)
  def __init__(self, other: QDeadlineTimer) -> None:
    """
    Notes what was given, for Qt's 'QDeadlineTimer::QDeadlineTimer(const
    QDeadlineTimer &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#QDeadlineTimer

    Parameters
    ----------

    other : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  QDeadlineTimer::QDeadlineTimer(const QDeadlineTimer &other)
    self._noteCreation(QDeadlineTimer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QDeadlineTimerC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QDeadlineTimer) -> None:
    """
    Calls Qt's 'void QDeadlineTimer::swap(QDeadlineTimer &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeadlinetimer.html#swap

    Parameters
    ----------

    other : QDeadlineTimer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QDeadlineTimer::swap(QDeadlineTimer &other)
    self.uglySide.call(
        'ritual_ZN14QDeadlineTimer4swapERS_', self._addressOf(other),
    )
