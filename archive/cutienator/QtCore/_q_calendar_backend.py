"""
QCalendarBackend binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qcalendarbackend_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCalendarBackend to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QCalendar, QLocale, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QCalendarLocale, QDate, QDateTime, QTime
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDate = WAIT['QDate']
  QDateTime = WAIT['QDateTime']
  QTime = WAIT['QTime']


class QCalendarBackend(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCalendarBackend: a plain Python object standing in
  front of one C++ QCalendarBackend.

  What exists
  -----------

  Every function of Qt's QCalendarBackend that has a ritual and that Python
  can call so far, 36 names in all: 'name', 'names', 'calendarSystem',
  'calendarId', 'daysInMonth', 'daysInYear', 'monthsInYear', 'isDateValid',
  'isLeapYear', 'isLunar', 'isLuniSolar', 'isSolar', 'isProleptic',
  'hasYearZero', 'maximumDaysInMonth', 'minimumDaysInMonth',
  'maximumMonthsInYear', 'dateToJulianDay', 'julianDayToDate', 'dayOfWeek',
  'matchCenturyToWeekday', 'monthName', 'standaloneMonthName', 'weekDayName',
  'standaloneWeekDayName', 'dateTimeToString', 'isGregorian',
  'registerCustomBackend', 'availableCalendars', 'localeMonthIndexData',
  'localeMonthData', 'setIndex', 'fromName', 'fromId', 'fromEnum',
  'gregorian'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QCalendarBackend that Python can read are attributes, 1 in
  all: 'm_id'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCalendarBackend::~QCalendarBackend()': the destructor: Python
    never removes a C++ QCalendarBackend.

  What has no ritual
  ------------------

  4 of the 42 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QCalendarBackend is created at the first use, not by
    'QCalendarBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCalendarBackend.
  - A class of a program built on QCalendarBackend writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def availableCalendars() -> QStringList:
    """
    Calls Qt's 'QStringList QCalendarBackend::availableCalendars()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#availableCalendars

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QCalendarBackend::availableCalendars()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCalendarBackend18availableCalendarsEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(str)
  def fromName(name: str) -> Optional[QCalendarBackend]:
    """
    Calls Qt's 'const QCalendarBackend
    *QCalendarBackend::fromName(QAnyStringView name)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#fromName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QCalendarBackend]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QCalendarBackend *QCalendarBackend::fromName(QAnyStringView
    #      name)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCalendarBackend8fromNameE14QAnyStringView',
        name,
    )
    return QCalendarBackend._cuteAt(address)

  @staticmethod
  @overload(QCalendar.SystemId)
  def fromId(id: QCalendar.SystemId) -> Optional[QCalendarBackend]:
    """
    Calls Qt's 'const QCalendarBackend
    *QCalendarBackend::fromId(QCalendar::SystemId id)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#fromId

    Parameters
    ----------

    id : QCalendar.SystemId
      Passed on as a value: Qt reads the C++ QCalendar::SystemId, which stays
      Python's own.

    Returns
    -------

    Optional[QCalendarBackend]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QCalendarBackend *QCalendarBackend::fromId(QCalendar::SystemId
    #      id)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCalendarBackend6fromIdEN9QCalendar8SystemIdE',
        CuteMixin._valueOf(id),
    )
    return QCalendarBackend._cuteAt(address)

  @staticmethod
  @overload(QCalendar.System)
  def fromEnum(system: QCalendar.System) -> Optional[QCalendarBackend]:
    """
    Calls Qt's 'const QCalendarBackend
    *QCalendarBackend::fromEnum(QCalendar::System system)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#fromEnum

    Parameters
    ----------

    system : QCalendar.System
      Passed on as its number.

    Returns
    -------

    Optional[QCalendarBackend]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QCalendarBackend *QCalendarBackend::fromEnum(QCalendar::System
    #      system)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCalendarBackend8fromEnumEN9QCalendar6SystemE',
        system.value,
    )
    return QCalendarBackend._cuteAt(address)

  @staticmethod
  def gregorian() -> Optional[QCalendarBackend]:
    """
    Calls Qt's 'const QCalendarBackend *QCalendarBackend::gregorian()'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#gregorian

    Returns
    -------

    Optional[QCalendarBackend]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QCalendarBackend *QCalendarBackend::gregorian()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCalendarBackend9gregorianEv',
    )
    return QCalendarBackend._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCalendarBackend'

  #  A C++ QCalendarBackend Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCalendarBackend'

  #  The functions Qt calls itself that QCalendarBackend is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'dateTimeToString': (
          'QString QCalendarBackend::dateTimeToString(QStringView, const '
          'QDateTime &, QDate, QTime, const QLocale &) const',
      ),
  }

  #  The functions Qt calls itself that QCalendarBackend is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'name': (
          ('_ZNK16QCalendarBackend4nameEv',
           ('address', 'text', ''),
           ()),
      ),
      'daysInMonth': (
          ('_ZNK16QCalendarBackend11daysInMonthEii',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'daysInYear': (
          ('_ZNK16QCalendarBackend10daysInYearEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'monthsInYear': (
          ('_ZNK16QCalendarBackend12monthsInYearEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'isDateValid': (
          ('_ZNK16QCalendarBackend11isDateValidEiii',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'isLeapYear': (
          ('_ZNK16QCalendarBackend10isLeapYearEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'isLunar': (
          ('_ZNK16QCalendarBackend7isLunarEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isLuniSolar': (
          ('_ZNK16QCalendarBackend11isLuniSolarEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isSolar': (
          ('_ZNK16QCalendarBackend7isSolarEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isProleptic': (
          ('_ZNK16QCalendarBackend11isProlepticEv',
           ('bool', 'number', ''),
           ()),
      ),
      'hasYearZero': (
          ('_ZNK16QCalendarBackend11hasYearZeroEv',
           ('bool', 'number', ''),
           ()),
      ),
      'maximumDaysInMonth': (
          ('_ZNK16QCalendarBackend18maximumDaysInMonthEv',
           ('int', 'number', ''),
           ()),
      ),
      'minimumDaysInMonth': (
          ('_ZNK16QCalendarBackend18minimumDaysInMonthEv',
           ('int', 'number', ''),
           ()),
      ),
      'maximumMonthsInYear': (
          ('_ZNK16QCalendarBackend19maximumMonthsInYearEv',
           ('int', 'number', ''),
           ()),
      ),
      'dateToJulianDay': (
          ('_ZNK16QCalendarBackend15dateToJulianDayEiiiPx',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'number given back', 'long long'),
           )),
      ),
      'julianDayToDate': (
          ('_ZNK16QCalendarBackend15julianDayToDateEx',
           ('address', 'value', 'QtCore:QCalendar.YearMonthDay'),
           (
               ('long long', 'number', ''),
           )),
      ),
      'dayOfWeek': (
          ('_ZNK16QCalendarBackend9dayOfWeekEx',
           ('int', 'number', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'matchCenturyToWeekday': (
          ('_ZNK16QCalendarBackend21matchCenturyToWeekdayERKN9QCalendar12Ye'
           'arMonthDayEi',
           ('long long', 'number', ''),
           (
               ('address', 'value', 'QtCore:QCalendar.YearMonthDay'),
               ('int', 'number', ''),
           )),
      ),
      'monthName': (
          ('_ZNK16QCalendarBackend9monthNameERK7QLocaleiiNS0_10FormatTypeE',
           ('address', 'text', ''),
           (
               ('address', 'value', 'QtCore:QLocale'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'enum', 'QtCore:QLocale.FormatType'),
           )),
      ),
      'standaloneMonthName': (
          ('_ZNK16QCalendarBackend19standaloneMonthNameERK7QLocaleiiNS0_10F'
           'ormatTypeE',
           ('address', 'text', ''),
           (
               ('address', 'value', 'QtCore:QLocale'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'enum', 'QtCore:QLocale.FormatType'),
           )),
      ),
      'weekDayName': (
          ('_ZNK16QCalendarBackend11weekDayNameERK7QLocaleiNS0_10FormatType'
           'E',
           ('address', 'text', ''),
           (
               ('address', 'value', 'QtCore:QLocale'),
               ('int', 'number', ''),
               ('int', 'enum', 'QtCore:QLocale.FormatType'),
           )),
      ),
      'standaloneWeekDayName': (
          ('_ZNK16QCalendarBackend21standaloneWeekDayNameERK7QLocaleiNS0_10'
           'FormatTypeE',
           ('address', 'text', ''),
           (
               ('address', 'value', 'QtCore:QLocale'),
               ('int', 'number', ''),
               ('int', 'enum', 'QtCore:QLocale.FormatType'),
           )),
      ),
      'localeMonthIndexData': (
          ('_ZNK16QCalendarBackend20localeMonthIndexDataEv',
           ('address', 'address', 'QtCore:QCalendarLocale'),
           ()),
      ),
      'localeMonthData': (
          ('_ZNK16QCalendarBackend15localeMonthDataEv',
           ('address', 'memory', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCalendarBackend, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.GET
  def _getM_id(self) -> QCalendar.SystemId:
    """
    Reads Qt's data member 'QCalendar::SystemId QCalendarBackend::m_id' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCalendarBackend. It keeps this object alive
    while it is held.
    """
    #  reads the data member QCalendar::SystemId QCalendarBackend::m_id
    address = self.uglySide.call('ritual_get_16QCalendarBackend4m_id')
    return QCalendar.SystemId._cuteInside(address, self)

  @abstract
  def name(self) -> str:
    """
    Qt's 'QString QCalendarBackend::name() const', an abstract method: a
    class built on QCalendarBackend writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """

  def names(self) -> QStringList:
    """
    Calls Qt's 'QStringList QCalendarBackend::names() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#names

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QCalendarBackend::names() const
    address = self.uglySide.call('ritual_ZNK16QCalendarBackend5namesEv')
    return QStringList._cuteOwning(address)

  def calendarSystem(self) -> QCalendar.System:
    """
    Calls Qt's 'QCalendar::System QCalendarBackend::calendarSystem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#calendarSystem

    Returns
    -------

    QCalendar.System
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QCalendar.System(number)'
      gives.
    """
    #  QCalendar::System QCalendarBackend::calendarSystem() const
    return QCalendar.System(self.uglySide.call(
        'ritual_ZNK16QCalendarBackend14calendarSystemEv',
    ))

  def calendarId(self) -> QCalendar.SystemId:
    """
    Calls Qt's 'QCalendar::SystemId QCalendarBackend::calendarId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#calendarId

    Returns
    -------

    QCalendar.SystemId
      A new cute QCalendar::SystemId around the copy Qt gave back. Python
      owns it.
    """
    #  QCalendar::SystemId QCalendarBackend::calendarId() const
    address = self.uglySide.call(
        'ritual_ZNK16QCalendarBackend10calendarIdEv',
    )
    return QCalendar.SystemId._cuteOwning(address)

  @overload(int, int)
  @abstract
  def daysInMonth(self, month: int, year: int) -> int:
    """
    Qt's 'int QCalendarBackend::daysInMonth(int month, int year) const', an
    abstract method: a class built on QCalendarBackend writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#daysInMonth

    Parameters
    ----------

    month : int
      Passed on as it is.

    year : int
      Passed on as it is.
    """

  @overload(int)
  def daysInYear(self, year: int) -> int:
    """
    Calls Qt's 'int QCalendarBackend::daysInYear(int year) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#daysInYear

    Parameters
    ----------

    year : int
      Passed on as it is.
    """
    #  int QCalendarBackend::daysInYear(int year) const
    ritual = 'ritual_ZNK16QCalendarBackend10daysInYearEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QCalendarBackend10daysInYearEi'
    return self.uglySide.call(ritual, year)

  @overload(int)
  def monthsInYear(self, year: int) -> int:
    """
    Calls Qt's 'int QCalendarBackend::monthsInYear(int year) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#monthsInYear

    Parameters
    ----------

    year : int
      Passed on as it is.
    """
    #  int QCalendarBackend::monthsInYear(int year) const
    ritual = 'ritual_ZNK16QCalendarBackend12monthsInYearEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QCalendarBackend12monthsInYearEi'
    return self.uglySide.call(ritual, year)

  @overload(int, int, int)
  def isDateValid(self, year: int, month: int, day: int) -> bool:
    """
    Calls Qt's 'bool QCalendarBackend::isDateValid(int year, int month, int
    day) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#isDateValid

    Parameters
    ----------

    year : int
      Passed on as it is.

    month : int
      Passed on as it is.

    day : int
      Passed on as it is.
    """
    #  bool QCalendarBackend::isDateValid(int year, int month, int day) const
    ritual = 'ritual_ZNK16QCalendarBackend11isDateValidEiii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QCalendarBackend11isDateValidEiii'
    return self.uglySide.call(ritual, year, month, day)

  @overload(int)
  @abstract
  def isLeapYear(self, year: int) -> bool:
    """
    Qt's 'bool QCalendarBackend::isLeapYear(int year) const', an abstract
    method: a class built on QCalendarBackend writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#isLeapYear

    Parameters
    ----------

    year : int
      Passed on as it is.
    """

  @abstract
  def isLunar(self) -> bool:
    """
    Qt's 'bool QCalendarBackend::isLunar() const', an abstract method: a
    class built on QCalendarBackend writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#isLunar
    """

  @abstract
  def isLuniSolar(self) -> bool:
    """
    Qt's 'bool QCalendarBackend::isLuniSolar() const', an abstract method: a
    class built on QCalendarBackend writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#isLuniSolar
    """

  @abstract
  def isSolar(self) -> bool:
    """
    Qt's 'bool QCalendarBackend::isSolar() const', an abstract method: a
    class built on QCalendarBackend writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#isSolar
    """

  def isProleptic(self) -> bool:
    """
    Calls Qt's 'bool QCalendarBackend::isProleptic() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#isProleptic
    """
    #  bool QCalendarBackend::isProleptic() const
    ritual = 'ritual_ZNK16QCalendarBackend11isProlepticEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QCalendarBackend11isProlepticEv'
    return self.uglySide.call(ritual)

  def hasYearZero(self) -> bool:
    """
    Calls Qt's 'bool QCalendarBackend::hasYearZero() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#hasYearZero
    """
    #  bool QCalendarBackend::hasYearZero() const
    ritual = 'ritual_ZNK16QCalendarBackend11hasYearZeroEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QCalendarBackend11hasYearZeroEv'
    return self.uglySide.call(ritual)

  def maximumDaysInMonth(self) -> int:
    """
    Calls Qt's 'int QCalendarBackend::maximumDaysInMonth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#maximumDaysInMonth
    """
    #  int QCalendarBackend::maximumDaysInMonth() const
    ritual = 'ritual_ZNK16QCalendarBackend18maximumDaysInMonthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QCalendarBackend18maximumDaysInMonthEv'
    return self.uglySide.call(ritual)

  def minimumDaysInMonth(self) -> int:
    """
    Calls Qt's 'int QCalendarBackend::minimumDaysInMonth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#minimumDaysInMonth
    """
    #  int QCalendarBackend::minimumDaysInMonth() const
    ritual = 'ritual_ZNK16QCalendarBackend18minimumDaysInMonthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QCalendarBackend18minimumDaysInMonthEv'
    return self.uglySide.call(ritual)

  def maximumMonthsInYear(self) -> int:
    """
    Calls Qt's 'int QCalendarBackend::maximumMonthsInYear() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#maximumMonthsInYear
    """
    #  int QCalendarBackend::maximumMonthsInYear() const
    ritual = 'ritual_ZNK16QCalendarBackend19maximumMonthsInYearEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QCalendarBackend19maximumMonthsInYearEv'
    return self.uglySide.call(ritual)

  @overload(int, int, int)
  @abstract
  def dateToJulianDay(
      self,
      year: int,
      month: int,
      day: int,
  ) -> Tuple[bool, int]:
    """
    Qt's 'bool QCalendarBackend::dateToJulianDay(int year, int month, int
    day, qint64 *jd) const', an abstract method: a class built on
    QCalendarBackend writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#dateToJulianDay

    Parameters
    ----------

    year : int
      Passed on as it is.

    month : int
      Passed on as it is.

    day : int
      Passed on as it is.

    Returns
    -------

    Tuple[bool, int]
      The result Qt takes, then the number Qt takes back for 'jd', written
      nowhere where Qt hands no place for it.
    """

  @overload(int)
  @abstract
  def julianDayToDate(self, jd: int) -> QCalendar.YearMonthDay:
    """
    Qt's 'QCalendar::YearMonthDay QCalendarBackend::julianDayToDate(qint64
    jd) const', an abstract method: a class built on QCalendarBackend writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#julianDayToDate

    Parameters
    ----------

    jd : int
      Passed on as it is.

    Returns
    -------

    QCalendar.YearMonthDay
      A new cute QCalendar::YearMonthDay around the copy Qt gave back. Python
      owns it.
    """

  @overload(int)
  def dayOfWeek(self, jd: int) -> int:
    """
    Calls Qt's 'int QCalendarBackend::dayOfWeek(qint64 jd) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#dayOfWeek

    Parameters
    ----------

    jd : int
      Passed on as it is.
    """
    #  int QCalendarBackend::dayOfWeek(qint64 jd) const
    ritual = 'ritual_ZNK16QCalendarBackend9dayOfWeekEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QCalendarBackend9dayOfWeekEx'
    return self.uglySide.call(ritual, jd)

  @overload(QCalendar.YearMonthDay, int)
  def matchCenturyToWeekday(
      self,
      parts: QCalendar.YearMonthDay,
      dow: int,
  ) -> int:
    """
    Calls Qt's 'qint64 QCalendarBackend::matchCenturyToWeekday(const
    QCalendar::YearMonthDay &parts, int dow) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#matchCenturyToWeekday

    Parameters
    ----------

    parts : QCalendar.YearMonthDay
      Passed on as a value: Qt reads the C++ QCalendar::YearMonthDay, which
      stays Python's own.

    dow : int
      Passed on as it is.
    """
    #  qint64 QCalendarBackend::matchCenturyToWeekday(const
    #      QCalendar::YearMonthDay &parts, int dow) const
    ritual = (
        'ritual_ZNK16QCalendarBackend21matchCenturyToWeekdayERKN9QCalendar1'
        '2YearMonthDayEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QCalendarBackend21matchCenturyToWeekdayERKN9QCal'
          'endar12YearMonthDayEi')
    return self.uglySide.call(ritual, self._valueOf(parts), dow)

  @overload(QLocale, int, int, QLocale.FormatType)
  def monthName(
      self,
      locale: QLocale,
      month: int,
      year: int,
      format: QLocale.FormatType,
  ) -> str:
    """
    Calls Qt's 'QString QCalendarBackend::monthName(const QLocale &locale,
    int month, int year, QLocale::FormatType format) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#monthName

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.

    month : int
      Passed on as it is.

    year : int
      Passed on as it is.

    format : QLocale.FormatType
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCalendarBackend::monthName(const QLocale &locale, int month,
    #      int year, QLocale::FormatType format) const
    ritual = (
        'ritual_ZNK16QCalendarBackend9monthNameERK7QLocaleiiNS0_10FormatTyp'
        'eE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QCalendarBackend9monthNameERK7QLocaleiiNS0_10For'
          'matTypeE')
    return self.uglySide.call(
        ritual, self._valueOf(locale), month, year, format.value,
    )

  @overload(QLocale, int, int, QLocale.FormatType)
  def standaloneMonthName(
      self,
      locale: QLocale,
      month: int,
      year: int,
      format: QLocale.FormatType,
  ) -> str:
    """
    Calls Qt's 'QString QCalendarBackend::standaloneMonthName(const QLocale
    &locale, int month, int year, QLocale::FormatType format) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#standaloneMonthName

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.

    month : int
      Passed on as it is.

    year : int
      Passed on as it is.

    format : QLocale.FormatType
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCalendarBackend::standaloneMonthName(const QLocale &locale,
    #      int month, int year, QLocale::FormatType format) const
    ritual = (
        'ritual_ZNK16QCalendarBackend19standaloneMonthNameERK7QLocaleiiNS0_'
        '10FormatTypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QCalendarBackend19standaloneMonthNameERK7QLocale'
          'iiNS0_10FormatTypeE')
    return self.uglySide.call(
        ritual, self._valueOf(locale), month, year, format.value,
    )

  @overload(QLocale, int, QLocale.FormatType)
  def weekDayName(
      self,
      locale: QLocale,
      day: int,
      format: QLocale.FormatType,
  ) -> str:
    """
    Calls Qt's 'QString QCalendarBackend::weekDayName(const QLocale &locale,
    int day, QLocale::FormatType format) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#weekDayName

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.

    day : int
      Passed on as it is.

    format : QLocale.FormatType
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCalendarBackend::weekDayName(const QLocale &locale, int day,
    #      QLocale::FormatType format) const
    ritual = (
        'ritual_ZNK16QCalendarBackend11weekDayNameERK7QLocaleiNS0_10FormatT'
        'ypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QCalendarBackend11weekDayNameERK7QLocaleiNS0_10F'
          'ormatTypeE')
    return self.uglySide.call(
        ritual, self._valueOf(locale), day, format.value,
    )

  @overload(QLocale, int, QLocale.FormatType)
  def standaloneWeekDayName(
      self,
      locale: QLocale,
      day: int,
      format: QLocale.FormatType,
  ) -> str:
    """
    Calls Qt's 'QString QCalendarBackend::standaloneWeekDayName(const QLocale
    &locale, int day, QLocale::FormatType format) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#standaloneWeekDayName

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.

    day : int
      Passed on as it is.

    format : QLocale.FormatType
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCalendarBackend::standaloneWeekDayName(const QLocale &locale,
    #      int day, QLocale::FormatType format) const
    ritual = (
        'ritual_ZNK16QCalendarBackend21standaloneWeekDayNameERK7QLocaleiNS0'
        '_10FormatTypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QCalendarBackend21standaloneWeekDayNameERK7QLoca'
          'leiNS0_10FormatTypeE')
    return self.uglySide.call(
        ritual, self._valueOf(locale), day, format.value,
    )

  @overload(str, QDateTime, QDate, QTime, QLocale)
  def dateTimeToString(
      self,
      format: str,
      datetime: QDateTime,
      dateOnly: QDate,
      timeOnly: QTime,
      locale: QLocale,
  ) -> str:
    """
    Calls Qt's 'QString QCalendarBackend::dateTimeToString(QStringView
    format, const QDateTime &datetime, QDate dateOnly, QTime timeOnly, const
    QLocale &locale) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#dateTimeToString

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.

    datetime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    dateOnly : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.

    timeOnly : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCalendarBackend::dateTimeToString(QStringView format, const
    #      QDateTime &datetime, QDate dateOnly, QTime timeOnly, const QLocale
    #      &locale) const
    return self.uglySide.call(
        'ritual_ZNK16QCalendarBackend16dateTimeToStringE11QStringViewRK9QDa'
        'teTime5QDate5QTimeRK7QLocale',
        format, self._valueOf(datetime), self._valueOf(dateOnly),
        self._valueOf(timeOnly), self._valueOf(locale),
    )

  def isGregorian(self) -> bool:
    """
    Calls Qt's 'bool QCalendarBackend::isGregorian() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#isGregorian
    """
    #  bool QCalendarBackend::isGregorian() const
    return self.uglySide.call('ritual_ZNK16QCalendarBackend11isGregorianEv')

  @abstract
  def localeMonthIndexData(self) -> Optional[QCalendarLocale]:
    """
    Qt's 'const QCalendarLocale *QCalendarBackend::localeMonthIndexData()
    const', an abstract method: a class built on QCalendarBackend writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#localeMonthIndexData

    Returns
    -------

    Optional[QCalendarLocale]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def localeMonthData(self) -> Optional[int]:
    """
    Qt's 'const char16_t *QCalendarBackend::localeMonthData() const', an
    abstract method: a class built on QCalendarBackend writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#localeMonthData

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.SET
  def _setM_id(self, value: QCalendar.SystemId) -> None:
    """
    Writes Qt's data member 'QCalendar::SystemId QCalendarBackend::m_id'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCalendar.SystemId):
      raise TypeException('m_id', value, QCalendar.SystemId)
    #  writes the data member QCalendar::SystemId QCalendarBackend::m_id
    self.uglySide.call(
        'ritual_set_16QCalendarBackend4m_id', self._valueOf(value),
    )

  @overload(int)
  def setIndex(self, index: int) -> None:
    """
    Calls Qt's 'void QCalendarBackend::setIndex(size_t index)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarbackend.html#setIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QCalendarBackend::setIndex(size_t index)
    self.uglySide.call('ritual_ZN16QCalendarBackend8setIndexEm', index)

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCalendarBackend::QCalendarBackend()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#QCalendarBackend
    """
    #  QCalendarBackend::QCalendarBackend()
    self._noteCreation(QCalendarBackend, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCalendarBackendC1Ev',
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

  @overload(QStringList)
  def registerCustomBackend(self, names: QStringList) -> QCalendar.SystemId:
    """
    Calls Qt's 'QCalendar::SystemId
    QCalendarBackend::registerCustomBackend(const QStringList &names)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarbackend.html#registerCustomBackend

    Parameters
    ----------

    names : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QCalendar.SystemId
      A new cute QCalendar::SystemId around the copy Qt gave back. Python
      owns it.
    """
    #  QCalendar::SystemId QCalendarBackend::registerCustomBackend(const
    #      QStringList &names)
    address = self.uglySide.call(
        'ritual_ZN16QCalendarBackend21registerCustomBackendERK5QListI7QStri'
        'ngE',
        self._valueOf(names),
    )
    return QCalendar.SystemId._cuteOwning(address)
