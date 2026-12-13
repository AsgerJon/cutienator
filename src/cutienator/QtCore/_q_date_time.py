"""
QDateTime binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qdatetime.h, Qt 6.12.0. Changes made here are lost, save
#  'fromStdTimePoint', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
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
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QCalendar, QDataStream, QDate, QDebug, QTime, QTimeZone
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCalendar = WAIT['QCalendar']
  QDataStream = WAIT['QDataStream']
  QDate = WAIT['QDate']
  QDebug = WAIT['QDebug']
  QTime = WAIT['QTime']
  QTimeZone = WAIT['QTimeZone']


class QDateTime(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDateTime: a plain Python object standing in front of
  one C++ QDateTime.

  C++ hands a QDateTime around as a copy, so every C++ QDateTime behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDateTime that has a ritual and that Python can call
  so far, 55 names in all: 'swap', 'isNull', 'isValid', 'date', 'time',
  'timeSpec', 'offsetFromUtc', 'timeRepresentation', 'timeZone',
  'timeZoneAbbreviation', 'isDaylightTime', 'toMSecsSinceEpoch',
  'toSecsSinceEpoch', 'setDate', 'setTime', 'setTimeSpec',
  'setOffsetFromUtc', 'setTimeZone', 'setMSecsSinceEpoch',
  'setSecsSinceEpoch', 'toString', 'addDays', 'addMonths', 'addYears',
  'addSecs', 'addMSecs', 'addDuration', 'toTimeSpec', 'toLocalTime', 'toUTC',
  'toOffsetFromUtc', 'toTimeZone', 'daysTo', 'secsTo', 'msecsTo',
  'currentDateTime', 'currentDateTimeUtc', 'fromString',
  'fromMSecsSinceEpoch', 'fromSecsSinceEpoch', 'currentMSecsSinceEpoch',
  'currentSecsSinceEpoch', 'fromStdTimePoint', '__sub__', '__add__',
  '__radd__', '__iadd__', '__isub__', '__eq__', '__ne__', '__lt__', '__gt__',
  '__le__', '__ge__', '__rlshift__'. It can be made from Python, in 5 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDateTime::QDateTime(QDateTime &&other)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QDateTime::~QDateTime()': the destructor: Python removes its C++
    QDateTime by it, and has no other use for it.
  - Qt's 'QDateTime &QDateTime::operator=(QDateTime &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QDateTime &QDateTime::operator=(const QDateTime &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QString QDateTime::toString(QStringView format) const': takes in
    Python what 'QString QDateTime::toString(const QString &format) const'
    takes.
  - Qt's 'QString QDateTime::toString(QStringView format, QCalendar cal)
    const': takes in Python what 'QString QDateTime::toString(const QString
    &format, QCalendar cal) const' takes.
  - Qt's 'QDateTime QDateTime::fromString(const QString &string,
    Qt::DateFormat format)': takes in Python what 'QDateTime
    QDateTime::fromString(QStringView string, Qt::DateFormat format)' takes.
  - Qt's 'QDateTime QDateTime::fromString(const QString &string, QStringView
    format, QCalendar cal)': takes in Python what 'QDateTime
    QDateTime::fromString(QStringView string, QStringView format, QCalendar
    cal)' takes.
  - Qt's 'QDateTime QDateTime::fromString(const QString &string, const
    QString &format, QCalendar cal)': takes in Python what 'QDateTime
    QDateTime::fromString(QStringView string, QStringView format, QCalendar
    cal)' takes.
  - Qt's 'QDateTime QDateTime::fromString(const QString &string, QStringView
    format, int baseYear)': takes in Python what 'QDateTime
    QDateTime::fromString(QStringView string, QStringView format, int
    baseYear)' takes.
  - Qt's 'QDateTime QDateTime::fromString(const QString &string, QStringView
    format, int baseYear, QCalendar cal)': takes in Python what 'QDateTime
    QDateTime::fromString(QStringView string, QStringView format, int
    baseYear, QCalendar cal)' takes.
  - Qt's 'QDateTime QDateTime::fromString(const QString &string, const
    QString &format, int baseYear)': takes in Python what 'QDateTime
    QDateTime::fromString(QStringView string, QStringView format, int
    baseYear)' takes.
  - Qt's 'QDateTime QDateTime::fromString(const QString &string, const
    QString &format, int baseYear, QCalendar cal)': takes in Python what
    'QDateTime QDateTime::fromString(QStringView string, QStringView format,
    int baseYear, QCalendar cal)' takes.
  - Qt's 'QDataStream &operator>>(QDataStream &a0, QDateTime &a1)': an
    operator between other classes, written inside this one.

  What to expect
  --------------

  - The C++ QDateTime is created at the first use, not by 'QDateTime(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDateTime back gives a copy the ritual made for
    Python, in a new cute QDateTime.
  - Qt's 'fromStdTimePoint' is written by hand: C++'s point in time is
    Python's 'datetime.datetime', as 'fromStdTimePoint(datetime(2024, 5, 6,
    tzinfo=timezone.utc))'; a naive one is the local time of this machine,
    as Python counts. A ritual written by hand makes the C++ time_point of
    its milliseconds from the start of 1970 in UTC. A point holding a part
    of a millisecond is refused with 'ValueError', anything but a datetime
    with 'TypeException'.
  """

  #  The enums Qt writes inside QDateTime, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class TransitionResolution(CuteNum, scoped=True):
    """
    The enum 'QDateTime::TransitionResolution' of Qt, with the 8 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Reject = Kee[int](0)
    RelativeToBefore = Kee[int](1)
    RelativeToAfter = Kee[int](2)
    PreferBefore = Kee[int](3)
    PreferAfter = Kee[int](4)
    PreferStandard = Kee[int](5)
    PreferDaylightSaving = Kee[int](6)
    LegacyBehavior = Kee[int](1)

  class YearRange(CuteNum, scoped=True):
    """
    The enum 'QDateTime::YearRange' of Qt, with the 2 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    First = Kee[int](-292275056)
    Last = Kee[int](292278994)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QTimeZone)
  def currentDateTime(zone: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::currentDateTime(const QTimeZone &zone)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#currentDateTime

    Parameters
    ----------

    zone : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::currentDateTime(const QTimeZone &zone)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTime15currentDateTimeERK9QTimeZone',
        CuteMixin._valueOf(zone),
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload()
  def currentDateTime() -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::currentDateTime()'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#currentDateTime

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::currentDateTime()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTime15currentDateTimeEv',
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  def currentDateTimeUtc() -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::currentDateTimeUtc()'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#currentDateTimeUtc

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::currentDateTimeUtc()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTime18currentDateTimeUtcEv',
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload(str)
  @overload(str, Qt.DateFormat)
  def fromString(
      string: str,
      format: Qt.DateFormat = Qt.DateFormat.TextDate,
  ) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::fromString(QStringView string,
    Qt::DateFormat format)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#fromString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    format : Qt.DateFormat
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.DateFormat.TextDate.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::fromString(QStringView string, Qt::DateFormat
    #      format)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QDateTime10fromStringE11QStringViewN2Qt10DateFormatE',
        string, format.value,
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload(str, str, QCalendar)
  def fromString(string: str, format: str, cal: QCalendar) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::fromString(QStringView string,
    QStringView format, QCalendar cal)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#fromString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    format : str
      Passed on as it is: a QString is made of it for the call.

    cal : QCalendar
      Passed on as a value: Qt reads the C++ QCalendar, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::fromString(QStringView string, QStringView
    #      format, QCalendar cal)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QDateTime10fromStringE11QStringViewS0_9QCalendar',
        string, format, CuteMixin._valueOf(cal),
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload(str, str)
  @overload(str, str, int)
  def fromString(
      string: str,
      format: str,
      baseYear: int = 1900,
  ) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::fromString(QStringView string,
    QStringView format, int baseYear)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#fromString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    format : str
      Passed on as it is: a QString is made of it for the call.

    baseYear : int
      Passed on as it is. May be left out, as in Qt: it is then 1900.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::fromString(QStringView string, QStringView
    #      format, int baseYear)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTime10fromStringE11QStringViewS0_i',
        string, format, baseYear,
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload(str, str, int, QCalendar)
  def fromString(
      string: str,
      format: str,
      baseYear: int,
      cal: QCalendar,
  ) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::fromString(QStringView string,
    QStringView format, int baseYear, QCalendar cal)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#fromString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    format : str
      Passed on as it is: a QString is made of it for the call.

    baseYear : int
      Passed on as it is.

    cal : QCalendar
      Passed on as a value: Qt reads the C++ QCalendar, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::fromString(QStringView string, QStringView
    #      format, int baseYear, QCalendar cal)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QDateTime10fromStringE11QStringViewS0_i9QCalendar',
        string, format, baseYear, CuteMixin._valueOf(cal),
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload(int, Qt.TimeSpec)
  @overload(int, Qt.TimeSpec, int)
  def fromMSecsSinceEpoch(
      msecs: int,
      spec: Qt.TimeSpec,
      offsetFromUtc: int = 0,
  ) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::fromMSecsSinceEpoch(qint64 msecs,
    Qt::TimeSpec spec, int offsetFromUtc)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#fromMSecsSinceEpoch

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    spec : Qt.TimeSpec
      Passed on as its number.

    offsetFromUtc : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::fromMSecsSinceEpoch(qint64 msecs, Qt::TimeSpec
    #      spec, int offsetFromUtc)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QDateTime19fromMSecsSinceEpochExN2Qt8TimeSpecEi',
        msecs, spec.value, offsetFromUtc,
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload(int, QTimeZone)
  def fromMSecsSinceEpoch(msecs: int, timeZone: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::fromMSecsSinceEpoch(qint64 msecs, const
    QTimeZone &timeZone)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#fromMSecsSinceEpoch

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    timeZone : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::fromMSecsSinceEpoch(qint64 msecs, const QTimeZone
    #      &timeZone)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTime19fromMSecsSinceEpochExRK9QTimeZone',
        msecs, CuteMixin._valueOf(timeZone),
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload(int)
  def fromMSecsSinceEpoch(msecs: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::fromMSecsSinceEpoch(qint64 msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#fromMSecsSinceEpoch

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::fromMSecsSinceEpoch(qint64 msecs)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTime19fromMSecsSinceEpochEx', msecs,
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload(int, Qt.TimeSpec)
  @overload(int, Qt.TimeSpec, int)
  def fromSecsSinceEpoch(
      secs: int,
      spec: Qt.TimeSpec,
      offsetFromUtc: int = 0,
  ) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::fromSecsSinceEpoch(qint64 secs,
    Qt::TimeSpec spec, int offsetFromUtc)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#fromSecsSinceEpoch

    Parameters
    ----------

    secs : int
      Passed on as it is.

    spec : Qt.TimeSpec
      Passed on as its number.

    offsetFromUtc : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::fromSecsSinceEpoch(qint64 secs, Qt::TimeSpec
    #      spec, int offsetFromUtc)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTime18fromSecsSinceEpochExN2Qt8TimeSpecEi',
        secs, spec.value, offsetFromUtc,
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload(int, QTimeZone)
  def fromSecsSinceEpoch(secs: int, timeZone: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::fromSecsSinceEpoch(qint64 secs, const
    QTimeZone &timeZone)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#fromSecsSinceEpoch

    Parameters
    ----------

    secs : int
      Passed on as it is.

    timeZone : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::fromSecsSinceEpoch(qint64 secs, const QTimeZone
    #      &timeZone)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTime18fromSecsSinceEpochExRK9QTimeZone',
        secs, CuteMixin._valueOf(timeZone),
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload(int)
  def fromSecsSinceEpoch(secs: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::fromSecsSinceEpoch(qint64 secs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#fromSecsSinceEpoch

    Parameters
    ----------

    secs : int
      Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::fromSecsSinceEpoch(qint64 secs)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTime18fromSecsSinceEpochEx', secs,
    )
    return QDateTime._cuteOwning(address)

  @staticmethod
  def currentMSecsSinceEpoch() -> int:
    """
    Calls Qt's 'qint64 QDateTime::currentMSecsSinceEpoch()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetime.html#currentMSecsSinceEpoch
    """
    #  qint64 QDateTime::currentMSecsSinceEpoch()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTime22currentMSecsSinceEpochEv',
    )

  @staticmethod
  def currentSecsSinceEpoch() -> int:
    """
    Calls Qt's 'qint64 QDateTime::currentSecsSinceEpoch()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetime.html#currentSecsSinceEpoch
    """
    #  qint64 QDateTime::currentSecsSinceEpoch()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTime21currentSecsSinceEpochEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDateTime'

  #  Qt's '~QDateTime()'. Naming it makes this a value class: Python owns
  #  every C++ QDateTime behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QDateTimeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QDateTime::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#isNull
    """
    #  bool QDateTime::isNull() const
    return self.uglySide.call('ritual_ZNK9QDateTime6isNullEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QDateTime::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#isValid
    """
    #  bool QDateTime::isValid() const
    return self.uglySide.call('ritual_ZNK9QDateTime7isValidEv')

  def date(self) -> QDate:
    """
    Calls Qt's 'QDate QDateTime::date() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#date

    Returns
    -------

    QDate
      A new cute QDate around the copy Qt gave back. Python owns it.
    """
    #  QDate QDateTime::date() const
    address = self.uglySide.call('ritual_ZNK9QDateTime4dateEv')
    from . import QDate
    return QDate._cuteOwning(address)

  def time(self) -> QTime:
    """
    Calls Qt's 'QTime QDateTime::time() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#time

    Returns
    -------

    QTime
      A new cute QTime around the copy Qt gave back. Python owns it.
    """
    #  QTime QDateTime::time() const
    address = self.uglySide.call('ritual_ZNK9QDateTime4timeEv')
    from . import QTime
    return QTime._cuteOwning(address)

  def timeSpec(self) -> Qt.TimeSpec:
    """
    Calls Qt's 'Qt::TimeSpec QDateTime::timeSpec() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#timeSpec

    Returns
    -------

    Qt.TimeSpec
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.TimeSpec(number)'
      gives.
    """
    #  Qt::TimeSpec QDateTime::timeSpec() const
    return Qt.TimeSpec(self.uglySide.call('ritual_ZNK9QDateTime8timeSpecEv'))

  def offsetFromUtc(self) -> int:
    """
    Calls Qt's 'int QDateTime::offsetFromUtc() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#offsetFromUtc
    """
    #  int QDateTime::offsetFromUtc() const
    return self.uglySide.call('ritual_ZNK9QDateTime13offsetFromUtcEv')

  def timeRepresentation(self) -> QTimeZone:
    """
    Calls Qt's 'QTimeZone QDateTime::timeRepresentation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#timeRepresentation

    Returns
    -------

    QTimeZone
      A new cute QTimeZone around the copy Qt gave back. Python owns it.
    """
    #  QTimeZone QDateTime::timeRepresentation() const
    address = self.uglySide.call(
        'ritual_ZNK9QDateTime18timeRepresentationEv',
    )
    from . import QTimeZone
    return QTimeZone._cuteOwning(address)

  def timeZone(self) -> QTimeZone:
    """
    Calls Qt's 'QTimeZone QDateTime::timeZone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#timeZone

    Returns
    -------

    QTimeZone
      A new cute QTimeZone around the copy Qt gave back. Python owns it.
    """
    #  QTimeZone QDateTime::timeZone() const
    address = self.uglySide.call('ritual_ZNK9QDateTime8timeZoneEv')
    from . import QTimeZone
    return QTimeZone._cuteOwning(address)

  def timeZoneAbbreviation(self) -> str:
    """
    Calls Qt's 'QString QDateTime::timeZoneAbbreviation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetime.html#timeZoneAbbreviation

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDateTime::timeZoneAbbreviation() const
    return self.uglySide.call('ritual_ZNK9QDateTime20timeZoneAbbreviationEv')

  def isDaylightTime(self) -> bool:
    """
    Calls Qt's 'bool QDateTime::isDaylightTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#isDaylightTime
    """
    #  bool QDateTime::isDaylightTime() const
    return self.uglySide.call('ritual_ZNK9QDateTime14isDaylightTimeEv')

  def toMSecsSinceEpoch(self) -> int:
    """
    Calls Qt's 'qint64 QDateTime::toMSecsSinceEpoch() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#toMSecsSinceEpoch
    """
    #  qint64 QDateTime::toMSecsSinceEpoch() const
    return self.uglySide.call('ritual_ZNK9QDateTime17toMSecsSinceEpochEv')

  def toSecsSinceEpoch(self) -> int:
    """
    Calls Qt's 'qint64 QDateTime::toSecsSinceEpoch() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#toSecsSinceEpoch
    """
    #  qint64 QDateTime::toSecsSinceEpoch() const
    return self.uglySide.call('ritual_ZNK9QDateTime16toSecsSinceEpochEv')

  @overload()
  @overload(Qt.DateFormat)
  def toString(self, format: Qt.DateFormat = Qt.DateFormat.TextDate) -> str:
    """
    Calls Qt's 'QString QDateTime::toString(Qt::DateFormat format) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#toString

    Parameters
    ----------

    format : Qt.DateFormat
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.DateFormat.TextDate.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDateTime::toString(Qt::DateFormat format) const
    return self.uglySide.call(
        'ritual_ZNK9QDateTime8toStringEN2Qt10DateFormatE', format.value,
    )

  @overload(str)
  def toString(self, format: str) -> str:
    """
    Calls Qt's 'QString QDateTime::toString(const QString &format) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#toString

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDateTime::toString(const QString &format) const
    return self.uglySide.call(
        'ritual_ZNK9QDateTime8toStringERK7QString', format,
    )

  @overload(str, QCalendar)
  def toString(self, format: str, cal: QCalendar) -> str:
    """
    Calls Qt's 'QString QDateTime::toString(const QString &format, QCalendar
    cal) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#toString

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.

    cal : QCalendar
      Passed on as a value: Qt reads the C++ QCalendar, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDateTime::toString(const QString &format, QCalendar cal)
    #      const
    return self.uglySide.call(
        'ritual_ZNK9QDateTime8toStringERK7QString9QCalendar',
        format, self._valueOf(cal),
    )

  @overload(int)
  def addDays(self, days: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::addDays(qint64 days) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#addDays

    Parameters
    ----------

    days : int
      Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::addDays(qint64 days) const
    address = self.uglySide.call('ritual_ZNK9QDateTime7addDaysEx', days)
    return QDateTime._cuteOwning(address)

  @overload(int)
  def addMonths(self, months: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::addMonths(int months) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#addMonths

    Parameters
    ----------

    months : int
      Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::addMonths(int months) const
    address = self.uglySide.call('ritual_ZNK9QDateTime9addMonthsEi', months)
    return QDateTime._cuteOwning(address)

  @overload(int)
  def addYears(self, years: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::addYears(int years) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#addYears

    Parameters
    ----------

    years : int
      Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::addYears(int years) const
    address = self.uglySide.call('ritual_ZNK9QDateTime8addYearsEi', years)
    return QDateTime._cuteOwning(address)

  @overload(int)
  def addSecs(self, secs: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::addSecs(qint64 secs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#addSecs

    Parameters
    ----------

    secs : int
      Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::addSecs(qint64 secs) const
    address = self.uglySide.call('ritual_ZNK9QDateTime7addSecsEx', secs)
    return QDateTime._cuteOwning(address)

  @overload(int)
  def addMSecs(self, msecs: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::addMSecs(qint64 msecs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#addMSecs

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::addMSecs(qint64 msecs) const
    address = self.uglySide.call('ritual_ZNK9QDateTime8addMSecsEx', msecs)
    return QDateTime._cuteOwning(address)

  @overload(int)
  def addDuration(self, msecs: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::addDuration(std::chrono::milliseconds
    msecs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#addDuration

    Parameters
    ----------

    msecs : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::addDuration(std::chrono::milliseconds msecs)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9QDateTime11addDurationENSt6chrono8durationIlSt5ratioILl'
        '1ELl1000EEEE',
        msecs,
    )
    return QDateTime._cuteOwning(address)

  @overload(Qt.TimeSpec)
  def toTimeSpec(self, spec: Qt.TimeSpec) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::toTimeSpec(Qt::TimeSpec spec) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#toTimeSpec

    Parameters
    ----------

    spec : Qt.TimeSpec
      Passed on as its number.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::toTimeSpec(Qt::TimeSpec spec) const
    address = self.uglySide.call(
        'ritual_ZNK9QDateTime10toTimeSpecEN2Qt8TimeSpecE', spec.value,
    )
    return QDateTime._cuteOwning(address)

  def toLocalTime(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::toLocalTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#toLocalTime

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::toLocalTime() const
    address = self.uglySide.call('ritual_ZNK9QDateTime11toLocalTimeEv')
    return QDateTime._cuteOwning(address)

  def toUTC(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::toUTC() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#toUTC

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::toUTC() const
    address = self.uglySide.call('ritual_ZNK9QDateTime5toUTCEv')
    return QDateTime._cuteOwning(address)

  @overload(int)
  def toOffsetFromUtc(self, offsetSeconds: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::toOffsetFromUtc(int offsetSeconds)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#toOffsetFromUtc

    Parameters
    ----------

    offsetSeconds : int
      Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::toOffsetFromUtc(int offsetSeconds) const
    address = self.uglySide.call(
        'ritual_ZNK9QDateTime15toOffsetFromUtcEi', offsetSeconds,
    )
    return QDateTime._cuteOwning(address)

  @overload(QTimeZone)
  def toTimeZone(self, toZone: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::toTimeZone(const QTimeZone &toZone)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#toTimeZone

    Parameters
    ----------

    toZone : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTime::toTimeZone(const QTimeZone &toZone) const
    address = self.uglySide.call(
        'ritual_ZNK9QDateTime10toTimeZoneERK9QTimeZone',
        self._valueOf(toZone),
    )
    return QDateTime._cuteOwning(address)

  @overload(THIS)
  def daysTo(self, other: QDateTime) -> int:
    """
    Calls Qt's 'qint64 QDateTime::daysTo(const QDateTime &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#daysTo

    Parameters
    ----------

    other : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  qint64 QDateTime::daysTo(const QDateTime &a0) const
    return self.uglySide.call(
        'ritual_ZNK9QDateTime6daysToERKS_', self._valueOf(other),
    )

  @overload(THIS)
  def secsTo(self, other: QDateTime) -> int:
    """
    Calls Qt's 'qint64 QDateTime::secsTo(const QDateTime &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#secsTo

    Parameters
    ----------

    other : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  qint64 QDateTime::secsTo(const QDateTime &a0) const
    return self.uglySide.call(
        'ritual_ZNK9QDateTime6secsToERKS_', self._valueOf(other),
    )

  @overload(THIS)
  def msecsTo(self, other: QDateTime) -> int:
    """
    Calls Qt's 'qint64 QDateTime::msecsTo(const QDateTime &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#msecsTo

    Parameters
    ----------

    other : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  qint64 QDateTime::msecsTo(const QDateTime &a0) const
    return self.uglySide.call(
        'ritual_ZNK9QDateTime7msecsToERKS_', self._valueOf(other),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDate)
  @overload(QDate, TransitionResolution)
  def setDate(
      self,
      date: QDate,
      resolve: TransitionResolution = TransitionResolution.LegacyBehavior,
  ) -> None:
    """
    Calls Qt's 'void QDateTime::setDate(QDate date, TransitionResolution
    resolve)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#setDate

    Parameters
    ----------

    date : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.

    resolve : TransitionResolution
      Passed on as its number. May be left out, as in Qt: it is then
      TransitionResolution.LegacyBehavior.
    """
    #  void QDateTime::setDate(QDate date, TransitionResolution resolve)
    self.uglySide.call(
        'ritual_ZN9QDateTime7setDateE5QDateNS_20TransitionResolutionE',
        self._valueOf(date), resolve.value,
    )

  @overload(QTime)
  @overload(QTime, TransitionResolution)
  def setTime(
      self,
      time: QTime,
      resolve: TransitionResolution = TransitionResolution.LegacyBehavior,
  ) -> None:
    """
    Calls Qt's 'void QDateTime::setTime(QTime time, TransitionResolution
    resolve)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#setTime

    Parameters
    ----------

    time : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.

    resolve : TransitionResolution
      Passed on as its number. May be left out, as in Qt: it is then
      TransitionResolution.LegacyBehavior.
    """
    #  void QDateTime::setTime(QTime time, TransitionResolution resolve)
    self.uglySide.call(
        'ritual_ZN9QDateTime7setTimeE5QTimeNS_20TransitionResolutionE',
        self._valueOf(time), resolve.value,
    )

  @overload(Qt.TimeSpec)
  def setTimeSpec(self, spec: Qt.TimeSpec) -> None:
    """
    Calls Qt's 'void QDateTime::setTimeSpec(Qt::TimeSpec spec)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#setTimeSpec

    Parameters
    ----------

    spec : Qt.TimeSpec
      Passed on as its number.
    """
    #  void QDateTime::setTimeSpec(Qt::TimeSpec spec)
    self.uglySide.call(
        'ritual_ZN9QDateTime11setTimeSpecEN2Qt8TimeSpecE', spec.value,
    )

  @overload(int)
  def setOffsetFromUtc(self, offsetSeconds: int) -> None:
    """
    Calls Qt's 'void QDateTime::setOffsetFromUtc(int offsetSeconds)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#setOffsetFromUtc

    Parameters
    ----------

    offsetSeconds : int
      Passed on as it is.
    """
    #  void QDateTime::setOffsetFromUtc(int offsetSeconds)
    self.uglySide.call(
        'ritual_ZN9QDateTime16setOffsetFromUtcEi', offsetSeconds,
    )

  @overload(QTimeZone)
  @overload(QTimeZone, TransitionResolution)
  def setTimeZone(
      self,
      toZone: QTimeZone,
      resolve: TransitionResolution = TransitionResolution.LegacyBehavior,
  ) -> None:
    """
    Calls Qt's 'void QDateTime::setTimeZone(const QTimeZone &toZone,
    TransitionResolution resolve)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#setTimeZone

    Parameters
    ----------

    toZone : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    resolve : TransitionResolution
      Passed on as its number. May be left out, as in Qt: it is then
      TransitionResolution.LegacyBehavior.
    """
    #  void QDateTime::setTimeZone(const QTimeZone &toZone,
    #      TransitionResolution resolve)
    self.uglySide.call(
        'ritual_ZN9QDateTime11setTimeZoneERK9QTimeZoneNS_20TransitionResolu'
        'tionE',
        self._valueOf(toZone), resolve.value,
    )

  @overload(int)
  def setMSecsSinceEpoch(self, msecs: int) -> None:
    """
    Calls Qt's 'void QDateTime::setMSecsSinceEpoch(qint64 msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#setMSecsSinceEpoch

    Parameters
    ----------

    msecs : int
      Passed on as it is.
    """
    #  void QDateTime::setMSecsSinceEpoch(qint64 msecs)
    self.uglySide.call('ritual_ZN9QDateTime18setMSecsSinceEpochEx', msecs)

  @overload(int)
  def setSecsSinceEpoch(self, secs: int) -> None:
    """
    Calls Qt's 'void QDateTime::setSecsSinceEpoch(qint64 secs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#setSecsSinceEpoch

    Parameters
    ----------

    secs : int
      Passed on as it is.
    """
    #  void QDateTime::setSecsSinceEpoch(qint64 secs)
    self.uglySide.call('ritual_ZN9QDateTime17setSecsSinceEpochEx', secs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDateTime:
    """
    Gives a new QDateTime made by Qt's copy constructor: a C++ QDateTime of
    its own, which Python owns, holding what this one holds.
    """
    return QDateTime(self)

  def __deepcopy__(self, memo: dict) -> QDateTime:
    """As '__copy__': C++ copies a QDateTime whole."""
    return QDateTime(self)

  @overload(THIS)
  def __sub__(self, rhs: QDateTime) -> int:
    """
    Calls Qt's 'std::chrono::milliseconds operator-(const QDateTime &lhs,
    const QDateTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator-

    Parameters
    ----------

    rhs : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says.
    """
    #  std::chrono::milliseconds operator-(const QDateTime &lhs, const
    #      QDateTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZmiRK9QDateTimeS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __sub__(self, duration: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime operator-(const QDateTime &dateTime,
    std::chrono::milliseconds duration)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator-

    Parameters
    ----------

    duration : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime operator-(const QDateTime &dateTime,
    #      std::chrono::milliseconds duration)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZmiRK9QDateTimeNSt6chrono8durationIlSt5ratioILl1ELl1000EEEE',
        CuteMixin._valueOf(self), duration,
    )
    return QDateTime._cuteOwning(address)

  @overload.fallback
  def __sub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(int)
  def __add__(self, duration: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime operator+(const QDateTime &dateTime,
    std::chrono::milliseconds duration)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator+

    Parameters
    ----------

    duration : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime operator+(const QDateTime &dateTime,
    #      std::chrono::milliseconds duration)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZplRK9QDateTimeNSt6chrono8durationIlSt5ratioILl1ELl1000EEEE',
        CuteMixin._valueOf(self), duration,
    )
    return QDateTime._cuteOwning(address)

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(int)
  def __radd__(self, duration: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime operator+(std::chrono::milliseconds duration, const
    QDateTime &dateTime)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator+

    Parameters
    ----------

    duration : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime operator+(std::chrono::milliseconds duration, const
    #      QDateTime &dateTime)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZplNSt6chrono8durationIlSt5ratioILl1ELl1000EEEERK9QDateTime',
        duration, CuteMixin._valueOf(self),
    )
    return QDateTime._cuteOwning(address)

  @overload.fallback
  def __radd__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(int)
  def __iadd__(self, duration: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime &QDateTime::operator+=(std::chrono::milliseconds
    duration)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator+=

    Parameters
    ----------

    duration : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.
    """
    #  QDateTime &QDateTime::operator+=(std::chrono::milliseconds duration)
    self.uglySide.call(
        'ritual_ZN9QDateTimepLENSt6chrono8durationIlSt5ratioILl1ELl1000EEEE',
        duration,
    )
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
  def __isub__(self, duration: int) -> QDateTime:
    """
    Calls Qt's 'QDateTime &QDateTime::operator-=(std::chrono::milliseconds
    duration)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator-=

    Parameters
    ----------

    duration : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.
    """
    #  QDateTime &QDateTime::operator-=(std::chrono::milliseconds duration)
    self.uglySide.call(
        'ritual_ZN9QDateTimemIENSt6chrono8durationIlSt5ratioILl1ELl1000EEEE',
        duration,
    )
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
  def __eq__(self, rhs: QDateTime) -> bool:
    """
    Calls Qt's 'bool operator==(const QDateTime &lhs, const QDateTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator==

    Parameters
    ----------

    rhs : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  bool operator==(const QDateTime &lhs, const QDateTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK9QDateTimeS1_',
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
  def __ne__(self, rhs: QDateTime) -> bool:
    """
    Calls Qt's 'bool operator!=(const QDateTime &lhs, const QDateTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator!=

    Parameters
    ----------

    rhs : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  bool operator!=(const QDateTime &lhs, const QDateTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK9QDateTimeS1_',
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
  def __lt__(self, rhs: QDateTime) -> bool:
    """
    Calls Qt's 'bool operator<(const QDateTime &lhs, const QDateTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator<

    Parameters
    ----------

    rhs : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  bool operator<(const QDateTime &lhs, const QDateTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK9QDateTimeS1_',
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
  def __gt__(self, rhs: QDateTime) -> bool:
    """
    Calls Qt's 'bool operator>(const QDateTime &lhs, const QDateTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator>

    Parameters
    ----------

    rhs : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  bool operator>(const QDateTime &lhs, const QDateTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK9QDateTimeS1_',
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
  def __le__(self, rhs: QDateTime) -> bool:
    """
    Calls Qt's 'bool operator<=(const QDateTime &lhs, const QDateTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator<=

    Parameters
    ----------

    rhs : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  bool operator<=(const QDateTime &lhs, const QDateTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK9QDateTimeS1_',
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
  def __ge__(self, rhs: QDateTime) -> bool:
    """
    Calls Qt's 'bool operator>=(const QDateTime &lhs, const QDateTime &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator>=

    Parameters
    ----------

    rhs : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  bool operator>=(const QDateTime &lhs, const QDateTime &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK9QDateTimeS1_',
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
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, const QDateTime
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator<<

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
    #  QDataStream &operator<<(QDataStream &a0, const QDateTime &a1)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZlsR11QDataStreamRK9QDateTime',
        CuteMixin._addressOf(a0), CuteMixin._valueOf(self),
    )
    from . import QDataStream
    return QDataStream._cuteAt(address)

  @overload(QDebug)
  def __rlshift__(self, a0: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug a0, const QDateTime &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#operator<<

    Parameters
    ----------

    a0 : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug a0, const QDateTime &a1)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zls6QDebugRK9QDateTime',
        CuteMixin._valueOf(a0), CuteMixin._valueOf(self),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDateTime::QDateTime()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#QDateTime
    """
    #  QDateTime::QDateTime()
    self._noteCreation(QDateTime, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTimeC1Ev',
    ))

  @overload(QDate, QTime, Qt.TimeSpec)
  @overload(QDate, QTime, Qt.TimeSpec, int)
  def __init__(
      self,
      date: QDate,
      time: QTime,
      spec: Qt.TimeSpec,
      offsetSeconds: int = 0,
  ) -> None:
    """
    Calls Qt's 'QDateTime::QDateTime(QDate date, QTime time, Qt::TimeSpec
    spec, int offsetSeconds)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#QDateTime

    Parameters
    ----------

    date : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.

    time : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.

    spec : Qt.TimeSpec
      Passed on as its number.

    offsetSeconds : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QDateTime::QDateTime(QDate date, QTime time, Qt::TimeSpec spec, int
    #      offsetSeconds)
    self._noteCreation(QDateTime, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTimeC1E5QDate5QTimeN2Qt8TimeSpecEi',
        self._valueOf(date), self._valueOf(time), spec.value, offsetSeconds,
    ))
    self._getUglySide()

  @overload(QDate, QTime, QTimeZone)
  @overload(QDate, QTime, QTimeZone, TransitionResolution)
  def __init__(
      self,
      date: QDate,
      time: QTime,
      timeZone: QTimeZone,
      resolve: TransitionResolution = TransitionResolution.LegacyBehavior,
  ) -> None:
    """
    Calls Qt's 'QDateTime::QDateTime(QDate date, QTime time, const QTimeZone
    &timeZone, TransitionResolution resolve)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#QDateTime

    Parameters
    ----------

    date : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.

    time : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.

    timeZone : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    resolve : TransitionResolution
      Passed on as its number. May be left out, as in Qt: it is then
      TransitionResolution.LegacyBehavior.
    """
    #  QDateTime::QDateTime(QDate date, QTime time, const QTimeZone
    #      &timeZone, TransitionResolution resolve)
    self._noteCreation(QDateTime, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QDateTimeC1E5QDate5QTimeRK9QTimeZoneNS_20TransitionResol'
        'utionE',
        self._valueOf(date), self._valueOf(time), self._valueOf(timeZone),
        resolve.value,
    ))
    self._getUglySide()

  @overload(QDate, QTime)
  @overload(QDate, QTime, TransitionResolution)
  def __init__(
      self,
      date: QDate,
      time: QTime,
      resolve: TransitionResolution = TransitionResolution.LegacyBehavior,
  ) -> None:
    """
    Calls Qt's 'QDateTime::QDateTime(QDate date, QTime time,
    TransitionResolution resolve)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#QDateTime

    Parameters
    ----------

    date : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.

    time : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.

    resolve : TransitionResolution
      Passed on as its number. May be left out, as in Qt: it is then
      TransitionResolution.LegacyBehavior.
    """
    #  QDateTime::QDateTime(QDate date, QTime time, TransitionResolution
    #      resolve)
    self._noteCreation(QDateTime, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QDateTimeC1E5QDate5QTimeNS_20TransitionResolutionE',
        self._valueOf(date), self._valueOf(time), resolve.value,
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QDateTime) -> None:
    """
    Calls Qt's 'QDateTime::QDateTime(const QDateTime &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#QDateTime

    Parameters
    ----------

    other : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  QDateTime::QDateTime(const QDateTime &other)
    self._noteCreation(QDateTime, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QDateTimeC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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
  def swap(self, other: QDateTime) -> None:
    """
    Calls Qt's 'void QDateTime::swap(QDateTime &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetime.html#swap

    Parameters
    ----------

    other : QDateTime
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QDateTime::swap(QDateTime &other)
    self.uglySide.call(
        'ritual_ZN9QDateTime4swapERS_', self._addressOf(other),
    )

  @staticmethod
  def fromStdTimePoint(time: datetime) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTime::fromStdTimePoint(
    std::chrono::time_point<std::chrono::system_clock,
    std::chrono::milliseconds> time)': C++'s point in time is Python's
    'datetime.datetime', as 'fromStdTimePoint(datetime(2024, 5, 6,
    tzinfo=timezone.utc))'. Written by hand: a ritual written by hand
    makes the C++ time_point of the milliseconds from the start of 1970
    in UTC, where C++'s system_clock counts from, and calls Qt's
    function.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetime.html#fromStdTimePoint

    Parameters
    ----------

    time : datetime
      The point in time. One with a time zone is the moment it names. A
      naive one, with no time zone, is the local time of this machine,
      as Python counts with naive datetimes: 'time.astimezone()' tells
      the moment, and refuses what it refuses, as a point far from now
      on some systems. It must be a whole number of milliseconds, as the
      milliseconds of Qt's time_point: C++ does not take a point of
      finer counts without a cast, and Python refuses one here rather
      than cut it.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back, in UTC, as Qt
      gives it. Python owns it.

    Raises
    ------

    TypeException
      'time' is no datetime. A whole number of milliseconds is taken by
      'fromMSecsSinceEpoch'.

    ValueError
      'time' holds a part of a millisecond: its microseconds are no
      whole number of thousands. 'time.replace(microsecond=1000 *
      (time.microsecond // 1000))' cuts it, as C++'s
      'std::chrono::floor<std::chrono::milliseconds>' does. So is a time
      zone whose offset from UTC holds a part of a millisecond.
    """
    #  QDateTime QDateTime::fromStdTimePoint(std::chrono::time_point<
    #      std::chrono::system_clock, std::chrono::milliseconds> time)
    from datetime import datetime, timedelta, timezone
    if not isinstance(time, datetime):
      raise TypeException('time', time, datetime)
    moment = time
    if time.utcoffset() is None:
      moment = time.astimezone()
    since = moment - datetime(1970, 1, 1, tzinfo=timezone.utc)
    msecs, rest = divmod(since, timedelta(milliseconds=1))
    if rest:
      infoSpec = """Qt's 'QDateTime::fromStdTimePoint' takes a point in
      time of whole milliseconds, not one %d microseconds past one."""
      raise ValueError(' '.join((infoSpec % rest.microseconds).split()))
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_date_time_from_std_time_point', msecs)
    return QDateTime._cuteOwning(address)
