"""
QtParseTemporal::ParsedTemporal binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qtparsetemporal_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QtParseTemporal::ParsedTemporal to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QtParseTimeZone

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QCalendar, QDate, QTime
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCalendar = WAIT['QCalendar']
  QDate = WAIT['QDate']
  QTime = WAIT['QTime']


class ParsedTemporal(QtParseTimeZone.ParsedZone):
  """
  The cute side of Qt's QtParseTemporal::ParsedTemporal: a plain Python
  object standing in front of one C++ QtParseTemporal::ParsedTemporal.

  It is built on the cute 'QtParseTimeZone::ParsedZone', as Qt's
  QtParseTemporal::ParsedTemporal is built on Qt's
  QtParseTimeZone::ParsedZone, and has everything that class has.

  C++ hands a QtParseTemporal::ParsedTemporal around as a copy, so every C++
  QtParseTemporal::ParsedTemporal behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtParseTemporal::ParsedTemporal that has a ritual
  and that Python can call so far, 2 names in all: 'date', 'time'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtParseTemporal::ParsedTemporal that Python can read are attributes, 8 in
  all: 'millis', 'second', 'minute', 'hour', 'dayOfWeek', 'dayOfMonth',
  'month', 'year'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtParseTemporal::ParsedTemporal::~ParsedTemporal()': the
    destructor: Python removes its C++ QtParseTemporal::ParsedTemporal by it,
    and has no other use for it.
  - Qt's 'writes the data member std::optional<int>
    QtParseTemporal::ParsedTemporal::year': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtParseTemporal::ParsedTemporal is created at the first use, not
    by 'QtParseTemporal::ParsedTemporal(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtParseTemporal::ParsedTemporal back gives a copy the
    ritual made for Python, in a new cute QtParseTemporal::ParsedTemporal.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtParseTemporal::ParsedTemporal'

  #  Qt's '~QtParseTemporal::ParsedTemporal()'. Naming it makes this a value
  #  class: Python owns every C++ QtParseTemporal::ParsedTemporal behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN15QtParseTemporal14ParsedTemporalD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtParseTemporal::ParsedTemporal, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  millis = Field()
  second = Field()
  minute = Field()
  hour = Field()
  dayOfWeek = Field()
  dayOfMonth = Field()
  month = Field()
  year = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @millis.GET
  def _getMillis(self) -> int:
    """
    Reads Qt's data member 'int QtParseTemporal::ParsedTemporal::millis'.
    """
    #  reads the data member int QtParseTemporal::ParsedTemporal::millis
    return self.uglySide.call(
        'ritual_get_15QtParseTemporal14ParsedTemporal6millis',
    )

  @second.GET
  def _getSecond(self) -> int:
    """
    Reads Qt's data member 'int QtParseTemporal::ParsedTemporal::second'.
    """
    #  reads the data member int QtParseTemporal::ParsedTemporal::second
    return self.uglySide.call(
        'ritual_get_15QtParseTemporal14ParsedTemporal6second',
    )

  @minute.GET
  def _getMinute(self) -> int:
    """
    Reads Qt's data member 'int QtParseTemporal::ParsedTemporal::minute'.
    """
    #  reads the data member int QtParseTemporal::ParsedTemporal::minute
    return self.uglySide.call(
        'ritual_get_15QtParseTemporal14ParsedTemporal6minute',
    )

  @hour.GET
  def _getHour(self) -> int:
    """
    Reads Qt's data member 'int QtParseTemporal::ParsedTemporal::hour'.
    """
    #  reads the data member int QtParseTemporal::ParsedTemporal::hour
    return self.uglySide.call(
        'ritual_get_15QtParseTemporal14ParsedTemporal4hour',
    )

  @dayOfWeek.GET
  def _getDayOfWeek(self) -> int:
    """
    Reads Qt's data member 'int QtParseTemporal::ParsedTemporal::dayOfWeek'.
    """
    #  reads the data member int QtParseTemporal::ParsedTemporal::dayOfWeek
    return self.uglySide.call(
        'ritual_get_15QtParseTemporal14ParsedTemporal9dayOfWeek',
    )

  @dayOfMonth.GET
  def _getDayOfMonth(self) -> int:
    """
    Reads Qt's data member 'int QtParseTemporal::ParsedTemporal::dayOfMonth'.
    """
    #  reads the data member int QtParseTemporal::ParsedTemporal::dayOfMonth
    return self.uglySide.call(
        'ritual_get_15QtParseTemporal14ParsedTemporal10dayOfMonth',
    )

  @month.GET
  def _getMonth(self) -> int:
    """
    Reads Qt's data member 'int QtParseTemporal::ParsedTemporal::month'.
    """
    #  reads the data member int QtParseTemporal::ParsedTemporal::month
    return self.uglySide.call(
        'ritual_get_15QtParseTemporal14ParsedTemporal5month',
    )

  @year.GET
  def _getYear(self) -> Optional[int]:
    """
    Reads Qt's data member 'std::optional<int>
    QtParseTemporal::ParsedTemporal::year'.
    """
    #  reads the data member std::optional<int>
    #      QtParseTemporal::ParsedTemporal::year
    address = self.uglySide.call(
        'ritual_get_15QtParseTemporal14ParsedTemporal4year',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  @overload(QCalendar)
  @overload(QCalendar, QDate)
  def date(self, cal: QCalendar, defaults: Optional[QDate] = None) -> QDate:
    """
    Calls Qt's 'QDate QtParseTemporal::ParsedTemporal::date(QCalendar cal,
    QDate defaults) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparsetemporal-parsedtemporal.html#date

    Parameters
    ----------

    cal : QCalendar
      Passed on as a value: Qt reads the C++ QCalendar, which stays Python's
      own.

    defaults : Optional[QDate]
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.
      May be left out, as in Qt: a new 'QDate()' is then passed on.

    Returns
    -------

    QDate
      A new cute QDate around the copy Qt gave back. Python owns it.
    """
    #  QDate QtParseTemporal::ParsedTemporal::date(QCalendar cal, QDate
    #      defaults) const
    if defaults is None:
      from . import QDate
      defaults = QDate()
    address = self.uglySide.call(
        'ritual_ZNK15QtParseTemporal14ParsedTemporal4dateE9QCalendar5QDate',
        self._valueOf(cal), self._valueOf(defaults),
    )
    from . import QDate
    return QDate._cuteOwning(address)

  @overload()
  @overload(QTime)
  def time(self, defaults: Optional[QTime] = None) -> QTime:
    """
    Calls Qt's 'QTime QtParseTemporal::ParsedTemporal::time(QTime defaults)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparsetemporal-parsedtemporal.html#time

    Parameters
    ----------

    defaults : Optional[QTime]
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.
      May be left out, as in Qt: a new 'QTime()' is then passed on.

    Returns
    -------

    QTime
      A new cute QTime around the copy Qt gave back. Python owns it.
    """
    #  QTime QtParseTemporal::ParsedTemporal::time(QTime defaults) const
    if defaults is None:
      from . import QTime
      defaults = QTime()
    address = self.uglySide.call(
        'ritual_ZNK15QtParseTemporal14ParsedTemporal4timeE5QTime',
        self._valueOf(defaults),
    )
    from . import QTime
    return QTime._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @millis.SET
  def _setMillis(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtParseTemporal::ParsedTemporal::millis'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('millis', value, int)
    #  writes the data member int QtParseTemporal::ParsedTemporal::millis
    self.uglySide.call(
        'ritual_set_15QtParseTemporal14ParsedTemporal6millis', value,
    )

  @second.SET
  def _setSecond(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtParseTemporal::ParsedTemporal::second'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('second', value, int)
    #  writes the data member int QtParseTemporal::ParsedTemporal::second
    self.uglySide.call(
        'ritual_set_15QtParseTemporal14ParsedTemporal6second', value,
    )

  @minute.SET
  def _setMinute(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtParseTemporal::ParsedTemporal::minute'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minute', value, int)
    #  writes the data member int QtParseTemporal::ParsedTemporal::minute
    self.uglySide.call(
        'ritual_set_15QtParseTemporal14ParsedTemporal6minute', value,
    )

  @hour.SET
  def _setHour(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtParseTemporal::ParsedTemporal::hour'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hour', value, int)
    #  writes the data member int QtParseTemporal::ParsedTemporal::hour
    self.uglySide.call(
        'ritual_set_15QtParseTemporal14ParsedTemporal4hour', value,
    )

  @dayOfWeek.SET
  def _setDayOfWeek(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtParseTemporal::ParsedTemporal::dayOfWeek'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dayOfWeek', value, int)
    #  writes the data member int QtParseTemporal::ParsedTemporal::dayOfWeek
    self.uglySide.call(
        'ritual_set_15QtParseTemporal14ParsedTemporal9dayOfWeek', value,
    )

  @dayOfMonth.SET
  def _setDayOfMonth(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QtParseTemporal::ParsedTemporal::dayOfMonth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dayOfMonth', value, int)
    #  writes the data member int QtParseTemporal::ParsedTemporal::dayOfMonth
    self.uglySide.call(
        'ritual_set_15QtParseTemporal14ParsedTemporal10dayOfMonth', value,
    )

  @month.SET
  def _setMonth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtParseTemporal::ParsedTemporal::month'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('month', value, int)
    #  writes the data member int QtParseTemporal::ParsedTemporal::month
    self.uglySide.call(
        'ritual_set_15QtParseTemporal14ParsedTemporal5month', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ParsedTemporal:
    """
    Gives a new QtParseTemporal::ParsedTemporal made by Qt's copy
    constructor: a C++ QtParseTemporal::ParsedTemporal of its own, which
    Python owns, holding what this one holds.
    """
    return ParsedTemporal(self)

  def __deepcopy__(self, memo: dict) -> ParsedTemporal:
    """As '__copy__': C++ copies a QtParseTemporal::ParsedTemporal whole."""
    return ParsedTemporal(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtParseTemporal::ParsedTemporal::ParsedTemporal()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparsetemporal-parsedtemporal.html#ParsedTemporal
    """
    #  QtParseTemporal::ParsedTemporal::ParsedTemporal()
    self._noteCreation(ParsedTemporal, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QtParseTemporal14ParsedTemporalC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ParsedTemporal) -> None:
    """
    Notes what was given, for Qt's
    'QtParseTemporal::ParsedTemporal::ParsedTemporal(const
    QtParseTemporal::ParsedTemporal &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparsetemporal-parsedtemporal.html#ParsedTemporal

    Parameters
    ----------

    other : ParsedTemporal
      Passed on as a value: Qt reads the C++ QtParseTemporal::ParsedTemporal,
      which stays Python's own.
    """
    #  QtParseTemporal::ParsedTemporal::ParsedTemporal(const
    #      QtParseTemporal::ParsedTemporal &other)
    self._noteCreation(ParsedTemporal, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QtParseTemporal14ParsedTemporalC1ERKS0_',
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
