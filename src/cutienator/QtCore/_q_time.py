"""
QTime binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qdatetime.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QDataStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']


class QTime(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTime: a plain Python object standing in front of one
  C++ QTime.

  C++ hands a QTime around as a copy, so every C++ QTime behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTime that has a ritual and that Python can call so
  far, 24 names in all: 'isNull', 'isValid', 'hour', 'minute', 'second',
  'msec', 'toString', 'setHMS', 'addSecs', 'secsTo', 'addMSecs', 'msecsTo',
  'fromMSecsSinceStartOfDay', 'msecsSinceStartOfDay', 'currentTime',
  'fromString', 'ds', '__eq__', '__ne__', '__lt__', '__gt__', '__le__',
  '__ge__', '__rlshift__'. It can be made from Python, in 4 ways; see
  '__init__'. The data members of Qt's QTime that Python can read are
  attributes, 1 in all: 'mds'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QString QTime::toString(QStringView format) const': takes in Python
    what 'QString QTime::toString(const QString &format) const' takes.
  - Qt's 'QTime QTime::fromString(const QString &string, QStringView
    format)': takes in Python what 'QTime QTime::fromString(QStringView
    string, QStringView format)' takes.
  - Qt's 'QTime QTime::fromString(const QString &string, Qt::DateFormat
    format)': takes in Python what 'QTime QTime::fromString(QStringView
    string, Qt::DateFormat format)' takes.
  - Qt's 'QTime QTime::fromString(const QString &string, const QString
    &format)': takes in Python what 'QTime QTime::fromString(QStringView
    string, QStringView format)' takes.
  - Qt's 'QDataStream &operator>>(QDataStream &a0, QTime &a1)': an operator
    between other classes, written inside this one.
  - Qt's 'QTime::~QTime()': the destructor: Python removes its C++ QTime by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTime is created at the first use, not by 'QTime(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTime back gives a copy the ritual made for Python,
    in a new cute QTime.
  - Qt's QTime has static functions beside functions of the object at
    'isValid'. Through an object, as in C++, a call only a static function
    takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QTime, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class TimeFlag(CuteNum):
    """The enum 'QTime::TimeFlag' of Qt, with the 1 names Qt gives in it."""

    NullTime = Kee[int](-1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def fromMSecsSinceStartOfDay(msecs: int) -> QTime:
    """
    Calls Qt's 'QTime QTime::fromMSecsSinceStartOfDay(int msecs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtime.html#fromMSecsSinceStartOfDay

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    Returns
    -------

    QTime
      A new cute QTime around the copy Qt gave back. Python owns it.
    """
    #  QTime QTime::fromMSecsSinceStartOfDay(int msecs)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QTime24fromMSecsSinceStartOfDayEi', msecs,
    )
    return QTime._cuteOwning(address)

  @staticmethod
  def currentTime() -> QTime:
    """
    Calls Qt's 'QTime QTime::currentTime()'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#currentTime

    Returns
    -------

    QTime
      A new cute QTime around the copy Qt gave back. Python owns it.
    """
    #  QTime QTime::currentTime()
    address = Rituals.callFrom('QtCore', 'ritual_ZN5QTime11currentTimeEv')
    return QTime._cuteOwning(address)

  @staticmethod
  @overload(str)
  @overload(str, Qt.DateFormat)
  def fromString(
      string: str,
      format: Qt.DateFormat = Qt.DateFormat.TextDate,
  ) -> QTime:
    """
    Calls Qt's 'QTime QTime::fromString(QStringView string, Qt::DateFormat
    format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#fromString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    format : Qt.DateFormat
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.DateFormat.TextDate.

    Returns
    -------

    QTime
      A new cute QTime around the copy Qt gave back. Python owns it.
    """
    #  QTime QTime::fromString(QStringView string, Qt::DateFormat format)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN5QTime10fromStringE11QStringViewN2Qt10DateFormatE',
        string, format.value,
    )
    return QTime._cuteOwning(address)

  @staticmethod
  @overload(str, str)
  def fromString(string: str, format: str) -> QTime:
    """
    Calls Qt's 'QTime QTime::fromString(QStringView string, QStringView
    format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#fromString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    format : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QTime
      A new cute QTime around the copy Qt gave back. Python owns it.
    """
    #  QTime QTime::fromString(QStringView string, QStringView format)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QTime10fromStringE11QStringViewS0_',
        string, format,
    )
    return QTime._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTime'

  #  Qt's '~QTime()'. Naming it makes this a value class: Python owns every
  #  C++ QTime behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5QTimeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTime, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  mds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mds.GET
  def _getMds(self) -> int:
    """
    Reads Qt's data member 'int QTime::mds'.
    """
    #  reads the data member int QTime::mds
    return self.uglySide.call('ritual_get_5QTime3mds')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QTime::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#isNull
    """
    #  bool QTime::isNull() const
    return self.uglySide.call('ritual_ZNK5QTime6isNullEv')

  @overload()
  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QTime::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#isValid
    """
    #  bool QTime::isValid() const
    return self.uglySide.call('ritual_ZNK5QTime7isValidEv')

  @staticmethod
  @overload(int, int, int)
  @overload(int, int, int, int)
  def isValid(h: int, m: int, s: int, ms: int = 0) -> bool:
    """
    Calls Qt's 'bool QTime::isValid(int h, int m, int s, int ms)'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#isValid

    Parameters
    ----------

    h : int
      Passed on as it is.

    m : int
      Passed on as it is.

    s : int
      Passed on as it is.

    ms : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  bool QTime::isValid(int h, int m, int s, int ms)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QTime7isValidEiiii', h, m, s, ms,
    )

  @overload(int, int, int)
  @overload(int, int, int, int)
  def isValid(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QTime.isValid(...)', which calls
    Qt's 'static bool QTime::isValid(int h, int m, int s, int ms)'.
    """
    return QTime.isValid(*args, **kwargs)

  def hour(self) -> int:
    """
    Calls Qt's 'int QTime::hour() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#hour
    """
    #  int QTime::hour() const
    return self.uglySide.call('ritual_ZNK5QTime4hourEv')

  def minute(self) -> int:
    """
    Calls Qt's 'int QTime::minute() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#minute
    """
    #  int QTime::minute() const
    return self.uglySide.call('ritual_ZNK5QTime6minuteEv')

  def second(self) -> int:
    """
    Calls Qt's 'int QTime::second() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#second
    """
    #  int QTime::second() const
    return self.uglySide.call('ritual_ZNK5QTime6secondEv')

  def msec(self) -> int:
    """
    Calls Qt's 'int QTime::msec() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#msec
    """
    #  int QTime::msec() const
    return self.uglySide.call('ritual_ZNK5QTime4msecEv')

  @overload()
  @overload(Qt.DateFormat)
  def toString(self, f: Qt.DateFormat = Qt.DateFormat.TextDate) -> str:
    """
    Calls Qt's 'QString QTime::toString(Qt::DateFormat f) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#toString

    Parameters
    ----------

    f : Qt.DateFormat
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.DateFormat.TextDate.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTime::toString(Qt::DateFormat f) const
    return self.uglySide.call(
        'ritual_ZNK5QTime8toStringEN2Qt10DateFormatE', f.value,
    )

  @overload(str)
  def toString(self, format: str) -> str:
    """
    Calls Qt's 'QString QTime::toString(const QString &format) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#toString

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTime::toString(const QString &format) const
    return self.uglySide.call('ritual_ZNK5QTime8toStringERK7QString', format)

  @overload(int)
  def addSecs(self, secs: int) -> QTime:
    """
    Calls Qt's 'QTime QTime::addSecs(int secs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#addSecs

    Parameters
    ----------

    secs : int
      Passed on as it is.

    Returns
    -------

    QTime
      A new cute QTime around the copy Qt gave back. Python owns it.
    """
    #  QTime QTime::addSecs(int secs) const
    address = self.uglySide.call('ritual_ZNK5QTime7addSecsEi', secs)
    return QTime._cuteOwning(address)

  @overload(THIS)
  def secsTo(self, t: QTime) -> int:
    """
    Calls Qt's 'int QTime::secsTo(QTime t) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#secsTo

    Parameters
    ----------

    t : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.
    """
    #  int QTime::secsTo(QTime t) const
    return self.uglySide.call('ritual_ZNK5QTime6secsToES_', self._valueOf(t))

  @overload(int)
  def addMSecs(self, ms: int) -> QTime:
    """
    Calls Qt's 'QTime QTime::addMSecs(int ms) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#addMSecs

    Parameters
    ----------

    ms : int
      Passed on as it is.

    Returns
    -------

    QTime
      A new cute QTime around the copy Qt gave back. Python owns it.
    """
    #  QTime QTime::addMSecs(int ms) const
    address = self.uglySide.call('ritual_ZNK5QTime8addMSecsEi', ms)
    return QTime._cuteOwning(address)

  @overload(THIS)
  def msecsTo(self, t: QTime) -> int:
    """
    Calls Qt's 'int QTime::msecsTo(QTime t) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#msecsTo

    Parameters
    ----------

    t : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.
    """
    #  int QTime::msecsTo(QTime t) const
    return self.uglySide.call(
        'ritual_ZNK5QTime7msecsToES_', self._valueOf(t),
    )

  def msecsSinceStartOfDay(self) -> int:
    """
    Calls Qt's 'int QTime::msecsSinceStartOfDay() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#msecsSinceStartOfDay
    """
    #  int QTime::msecsSinceStartOfDay() const
    return self.uglySide.call('ritual_ZNK5QTime20msecsSinceStartOfDayEv')

  def ds(self) -> int:
    """
    Calls Qt's 'int QTime::ds() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#ds
    """
    #  int QTime::ds() const
    return self.uglySide.call('ritual_ZNK5QTime2dsEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mds.SET
  def _setMds(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTime::mds'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mds', value, int)
    #  writes the data member int QTime::mds
    self.uglySide.call('ritual_set_5QTime3mds', value)

  @overload(int, int, int)
  @overload(int, int, int, int)
  def setHMS(self, h: int, m: int, s: int, ms: int = 0) -> bool:
    """
    Calls Qt's 'bool QTime::setHMS(int h, int m, int s, int ms)'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#setHMS

    Parameters
    ----------

    h : int
      Passed on as it is.

    m : int
      Passed on as it is.

    s : int
      Passed on as it is.

    ms : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  bool QTime::setHMS(int h, int m, int s, int ms)
    return self.uglySide.call('ritual_ZN5QTime6setHMSEiiii', h, m, s, ms)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTime:
    """
    Gives a new QTime made by Qt's copy constructor: a C++ QTime of its own,
    which Python owns, holding what this one holds.
    """
    return QTime(self)

  def __deepcopy__(self, memo: dict) -> QTime:
    """As '__copy__': C++ copies a QTime whole."""
    return QTime(self)

  @overload(THIS)
  def __eq__(self, rhs: QTime) -> bool:
    """
    Calls Qt's 'bool operator==(const QTime &lhs, const QTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#operator==

    Parameters
    ----------

    rhs : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.
    """
    #  bool operator==(const QTime &lhs, const QTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK5QTimeS1_',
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
  def __ne__(self, rhs: QTime) -> bool:
    """
    Calls Qt's 'bool operator!=(const QTime &lhs, const QTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#operator!=

    Parameters
    ----------

    rhs : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.
    """
    #  bool operator!=(const QTime &lhs, const QTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK5QTimeS1_',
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
  def __lt__(self, rhs: QTime) -> bool:
    """
    Calls Qt's 'bool operator<(const QTime &lhs, const QTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#operator<

    Parameters
    ----------

    rhs : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.
    """
    #  bool operator<(const QTime &lhs, const QTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK5QTimeS1_',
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
  def __gt__(self, rhs: QTime) -> bool:
    """
    Calls Qt's 'bool operator>(const QTime &lhs, const QTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#operator>

    Parameters
    ----------

    rhs : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.
    """
    #  bool operator>(const QTime &lhs, const QTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK5QTimeS1_',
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
  def __le__(self, rhs: QTime) -> bool:
    """
    Calls Qt's 'bool operator<=(const QTime &lhs, const QTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#operator<=

    Parameters
    ----------

    rhs : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.
    """
    #  bool operator<=(const QTime &lhs, const QTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK5QTimeS1_',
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
  def __ge__(self, rhs: QTime) -> bool:
    """
    Calls Qt's 'bool operator>=(const QTime &lhs, const QTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#operator>=

    Parameters
    ----------

    rhs : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.
    """
    #  bool operator>=(const QTime &lhs, const QTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK5QTimeS1_',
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

  @overload(QDataStream)
  def __rlshift__(self, a0: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, QTime a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#operator<<

    Parameters
    ----------

    a0 : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &a0, QTime a1)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZlsR11QDataStream5QTime',
        CuteMixin._addressOf(a0), CuteMixin._valueOf(self),
    )
    from . import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, ms: int) -> None:
    """
    Notes what was given, for Qt's 'QTime::QTime(int ms)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#QTime

    Parameters
    ----------

    ms : int
      Passed on as it is.
    """
    #  QTime::QTime(int ms)
    self._noteCreation(QTime, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QTimeC1Ei', ms,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTime::QTime()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#QTime
    """
    #  QTime::QTime()
    self._noteCreation(QTime, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QTimeC1Ev',
    ))

  @overload(int, int)
  @overload(int, int, int)
  @overload(int, int, int, int)
  def __init__(self, h: int, m: int, s: int = 0, ms: int = 0) -> None:
    """
    Notes what was given, for Qt's 'QTime::QTime(int h, int m, int s, int
    ms)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#QTime

    Parameters
    ----------

    h : int
      Passed on as it is.

    m : int
      Passed on as it is.

    s : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    ms : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QTime::QTime(int h, int m, int s, int ms)
    self._noteCreation(QTime, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QTimeC1Eiiii', h, m, s, ms,
    ))

  @overload(THIS)
  def __init__(self, other: QTime) -> None:
    """
    Notes what was given, for Qt's 'QTime::QTime(const QTime &other)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtime.html#QTime

    Parameters
    ----------

    other : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.
    """
    #  QTime::QTime(const QTime &other)
    self._noteCreation(QTime, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QTimeC1ERKS_', self._valueOf(other),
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
