"""
QDatePattern binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qttemporalpattern_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QDatePattern to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QtTemporalPattern, QList, QLocale

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QCalendar, QDate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCalendar = WAIT['QCalendar']
  QDate = WAIT['QDate']


class QDatePattern(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDatePattern: a plain Python object standing in front
  of one C++ QDatePattern.

  C++ hands a QDatePattern around as a copy, so every C++ QDatePattern behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDatePattern that has a ritual and that Python can
  call so far, 12 names in all: 'dateSupport', 'isValid', 'setLocale',
  'locale', 'setBaseYear', 'clearBaseYear', 'baseYear', 'setCalendar',
  'calendar', 'serialize', 'fromQtFormat', 'forLocale'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's QDatePattern
  that Python can read are attributes, 4 in all: 'm_fields', 'm_locale',
  'm_calendar', 'm_baseYear'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTemporalPattern::ParseResult<QDate>
    QDatePattern::parse(QStringView text, QDate defaults) const': gives a
    type Python has no way to take yet.
  - Qt's 'QDatePattern::~QDatePattern()': the destructor: Python removes its
    C++ QDatePattern by it, and has no other use for it.
  - Qt's 'writes the data member std::optional<int>
    QDatePattern::m_baseYear': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QDatePattern is created at the first use, not by
    'QDatePattern(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDatePattern back gives a copy the ritual made for
    Python, in a new cute QDatePattern.
  - Each name of Qt's QDatePattern that has no cute function yet, 'parse',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def fromQtFormat(format: str) -> QDatePattern:
    """
    Calls Qt's 'QDatePattern QDatePattern::fromQtFormat(QStringView format)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#fromQtFormat

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QDatePattern
      A new cute QDatePattern around the copy Qt gave back. Python owns it.
    """
    #  QDatePattern QDatePattern::fromQtFormat(QStringView format)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN12QDatePattern12fromQtFormatE11QStringView',
        format,
    )
    return QDatePattern._cuteOwning(address)

  @staticmethod
  @overload(QLocale)
  @overload(QLocale, QLocale.FormatType)
  def forLocale(
      locale: QLocale,
      format: QLocale.FormatType = QLocale.FormatType.LongFormat,
  ) -> QDatePattern:
    """
    Calls Qt's 'QDatePattern QDatePattern::forLocale(const QLocale &locale,
    QLocale::FormatType format)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#forLocale

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.

    format : QLocale.FormatType
      Passed on as its number. May be left out, as in Qt: it is then
      QLocale.FormatType.LongFormat.

    Returns
    -------

    QDatePattern
      A new cute QDatePattern around the copy Qt gave back. Python owns it.
    """
    #  QDatePattern QDatePattern::forLocale(const QLocale &locale,
    #      QLocale::FormatType format)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN12QDatePattern9forLocaleERK7QLocaleNS0_10FormatTypeE',
        CuteMixin._valueOf(locale), format.value,
    )
    return QDatePattern._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDatePattern'

  #  Qt's '~QDatePattern()'. Naming it makes this a value class: Python owns
  #  every C++ QDatePattern behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QDatePatternD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDatePattern, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_fields = Field()
  m_locale = Field()
  m_calendar = Field()
  m_baseYear = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fields.GET
  def _getM_fields(self) -> QList[QtTemporalPattern.TemporalField]:
    """
    Reads Qt's data member 'QList<QDatePattern::Field>
    QDatePattern::m_fields' in place: what it gives stands for the member
    itself, and a change made through it changes this QDatePattern. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<Field> QDatePattern::m_fields
    address = self.uglySide.call('ritual_get_12QDatePattern8m_fields')
    return QList[QtTemporalPattern.TemporalField]._cuteInside(address, self)

  @m_locale.GET
  def _getM_locale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QDatePattern::m_locale' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDatePattern. It keeps this object alive while it is held.
    """
    #  reads the data member QLocale QDatePattern::m_locale
    address = self.uglySide.call('ritual_get_12QDatePattern8m_locale')
    return QLocale._cuteInside(address, self)

  @m_calendar.GET
  def _getM_calendar(self) -> QCalendar:
    """
    Reads Qt's data member 'QCalendar QDatePattern::m_calendar' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDatePattern. It keeps this object alive while it is held.
    """
    #  reads the data member QCalendar QDatePattern::m_calendar
    address = self.uglySide.call('ritual_get_12QDatePattern10m_calendar')
    from . import QCalendar
    return QCalendar._cuteInside(address, self)

  @m_baseYear.GET
  def _getM_baseYear(self) -> Optional[int]:
    """
    Reads Qt's data member 'std::optional<int> QDatePattern::m_baseYear'.
    """
    #  reads the data member std::optional<int> QDatePattern::m_baseYear
    address = self.uglySide.call('ritual_get_12QDatePattern10m_baseYear')
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  def dateSupport(self) -> QtTemporalPattern.SupportType:
    """
    Calls Qt's 'QtTemporalPattern::SupportType QDatePattern::dateSupport()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#dateSupport

    Returns
    -------

    QtTemporalPattern.SupportType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtTemporalPattern.SupportType(number)' gives.
    """
    #  QtTemporalPattern::SupportType QDatePattern::dateSupport() const
    return QtTemporalPattern.SupportType(self.uglySide.call(
        'ritual_ZNK12QDatePattern11dateSupportEv',
    ))

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QDatePattern::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#isValid
    """
    #  bool QDatePattern::isValid() const
    return self.uglySide.call('ritual_ZNK12QDatePattern7isValidEv')

  def locale(self) -> QLocale:
    """
    Calls Qt's 'const QLocale &QDatePattern::locale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#locale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.
    """
    #  const QLocale &QDatePattern::locale() const
    address = self.uglySide.call('ritual_ZNK12QDatePattern6localeEv')
    return QLocale._cuteOwning(address)

  def baseYear(self) -> Optional[int]:
    """
    Calls Qt's 'std::optional<int> QDatePattern::baseYear() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#baseYear

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<int> QDatePattern::baseYear() const
    address = self.uglySide.call('ritual_ZNK12QDatePattern8baseYearEv')
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  def calendar(self) -> QCalendar:
    """
    Calls Qt's 'QCalendar QDatePattern::calendar() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#calendar

    Returns
    -------

    QCalendar
      A new cute QCalendar around the copy Qt gave back. Python owns it.
    """
    #  QCalendar QDatePattern::calendar() const
    address = self.uglySide.call('ritual_ZNK12QDatePattern8calendarEv')
    from . import QCalendar
    return QCalendar._cuteOwning(address)

  @overload(QDate)
  def serialize(self, date: QDate) -> str:
    """
    Calls Qt's 'QString QDatePattern::serialize(const QDate &date) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#serialize

    Parameters
    ----------

    date : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDatePattern::serialize(const QDate &date) const
    return self.uglySide.call(
        'ritual_ZNK12QDatePattern9serializeERK5QDate', self._valueOf(date),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fields.SET
  def _setM_fields(
      self,
      value: QList[QtTemporalPattern.TemporalField],
  ) -> None:
    """
    Writes Qt's data member 'QList<QDatePattern::Field>
    QDatePattern::m_fields'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QtTemporalPattern.TemporalField](value)
    if not isinstance(value, QList[QtTemporalPattern.TemporalField]):
      raise TypeException(
          'm_fields', value, QList[QtTemporalPattern.TemporalField])
    #  writes the data member QList<Field> QDatePattern::m_fields
    self.uglySide.call(
        'ritual_set_12QDatePattern8m_fields', self._valueOf(value),
    )

  @m_locale.SET
  def _setM_locale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QDatePattern::m_locale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QLocale):
      raise TypeException('m_locale', value, QLocale)
    #  writes the data member QLocale QDatePattern::m_locale
    self.uglySide.call(
        'ritual_set_12QDatePattern8m_locale', self._valueOf(value),
    )

  @m_calendar.SET
  def _setM_calendar(self, value: QCalendar) -> None:
    """
    Writes Qt's data member 'QCalendar QDatePattern::m_calendar'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QCalendar
    if not isinstance(value, QCalendar):
      raise TypeException('m_calendar', value, QCalendar)
    #  writes the data member QCalendar QDatePattern::m_calendar
    self.uglySide.call(
        'ritual_set_12QDatePattern10m_calendar', self._valueOf(value),
    )

  @overload(QLocale)
  def setLocale(self, loc: QLocale) -> None:
    """
    Calls Qt's 'void QDatePattern::setLocale(const QLocale &loc)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#setLocale

    Parameters
    ----------

    loc : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QDatePattern::setLocale(const QLocale &loc)
    self.uglySide.call(
        'ritual_ZN12QDatePattern9setLocaleERK7QLocale', self._valueOf(loc),
    )

  @overload(int)
  def setBaseYear(self, centuryStart: int) -> None:
    """
    Calls Qt's 'void QDatePattern::setBaseYear(int centuryStart)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#setBaseYear

    Parameters
    ----------

    centuryStart : int
      Passed on as it is.
    """
    #  void QDatePattern::setBaseYear(int centuryStart)
    self.uglySide.call(
        'ritual_ZN12QDatePattern11setBaseYearEi', centuryStart,
    )

  @overload(QCalendar)
  def setCalendar(self, cal: QCalendar) -> None:
    """
    Calls Qt's 'void QDatePattern::setCalendar(QCalendar cal)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#setCalendar

    Parameters
    ----------

    cal : QCalendar
      Passed on as a value: Qt reads the C++ QCalendar, which stays Python's
      own.
    """
    #  void QDatePattern::setCalendar(QCalendar cal)
    self.uglySide.call(
        'ritual_ZN12QDatePattern11setCalendarE9QCalendar',
        self._valueOf(cal),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDatePattern:
    """
    Gives a new QDatePattern made by Qt's copy constructor: a C++
    QDatePattern of its own, which Python owns, holding what this one holds.
    """
    return QDatePattern(self)

  def __deepcopy__(self, memo: dict) -> QDatePattern:
    """As '__copy__': C++ copies a QDatePattern whole."""
    return QDatePattern(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[WAIT['QtTemporalPattern.TemporalField']])
  def __init__(self, fs: QList[QtTemporalPattern.TemporalField]) -> None:
    """
    Notes what was given, for Qt's 'QDatePattern::QDatePattern(const
    QList<Field> &fs)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#QDatePattern

    Parameters
    ----------

    fs : QList[QtTemporalPattern.TemporalField]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QDatePattern::QDatePattern(const QList<Field> &fs)
    self._noteCreation(QDatePattern, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN12QDatePatternC1ERK5QListIN17QtTemporalPattern13TemporalF'
        'ieldEE',
        self._valueOf(fs),
    ))

  @overload(QList[WAIT['QtTemporalPattern.TemporalField']], int)
  def __init__(
      self,
      fs: QList[QtTemporalPattern.TemporalField],
      centuryStart: int,
  ) -> None:
    """
    Notes what was given, for Qt's 'QDatePattern::QDatePattern(const
    QList<Field> &fs, int centuryStart)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#QDatePattern

    Parameters
    ----------

    fs : QList[QtTemporalPattern.TemporalField]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    centuryStart : int
      Passed on as it is.
    """
    #  QDatePattern::QDatePattern(const QList<Field> &fs, int centuryStart)
    self._noteCreation(QDatePattern, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN12QDatePatternC1ERK5QListIN17QtTemporalPattern13TemporalF'
        'ieldEEi',
        self._valueOf(fs), centuryStart,
    ))

  @overload(THIS)
  def __init__(self, other: QDatePattern) -> None:
    """
    Notes what was given, for Qt's 'QDatePattern::QDatePattern(const
    QDatePattern &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#QDatePattern

    Parameters
    ----------

    other : QDatePattern
      Passed on as a value: Qt reads the C++ QDatePattern, which stays
      Python's own.
    """
    #  QDatePattern::QDatePattern(const QDatePattern &other)
    self._noteCreation(QDatePattern, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QDatePatternC1ERKS_', self._valueOf(other),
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

  def clearBaseYear(self) -> None:
    """
    Calls Qt's 'void QDatePattern::clearBaseYear()'.

    Qt's own words: https://doc.qt.io/qt-6/qdatepattern.html#clearBaseYear
    """
    #  void QDatePattern::clearBaseYear()
    self.uglySide.call('ritual_ZN12QDatePattern13clearBaseYearEv')

  @staticmethod
  def parse(*__, **_) -> Never:
    """
    Qt's 'QtTemporalPattern::ParseResult<QDate>
    QDatePattern::parse(QStringView text, QDate defaults) const': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QDatePattern.parse' has no cute function yet. Qt's "
        "'QtTemporalPattern::ParseResult<QDate> "
        "QDatePattern::parse(QStringView text, QDate defaults) const': "
        "gives a type Python has no way to take yet.")
