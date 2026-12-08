"""
QDateTimePattern binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qttemporalpattern_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QDateTimePattern to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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

  from . import QCalendar, QDateTime
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCalendar = WAIT['QCalendar']
  QDateTime = WAIT['QDateTime']


class QDateTimePattern(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDateTimePattern: a plain Python object standing in
  front of one C++ QDateTimePattern.

  C++ hands a QDateTimePattern around as a copy, so every C++
  QDateTimePattern behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDateTimePattern that has a ritual and that Python
  can call so far, 12 names in all: 'dateTimeSupport', 'isValid',
  'setLocale', 'locale', 'setBaseYear', 'clearBaseYear', 'baseYear',
  'setCalendar', 'calendar', 'serialize', 'fromQtFormat', 'forLocale'. It can
  be made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QDateTimePattern that Python can read are attributes, 4 in all: 'm_fields',
  'm_locale', 'm_calendar', 'm_baseYear'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTemporalPattern::ParseResult<QDateTime>
    QDateTimePattern::parse(QStringView text, const QDateTime &defaults)
    const': gives a type Python has no way to take yet.
  - Qt's 'QDateTimePattern::~QDateTimePattern()': the destructor: Python
    removes its C++ QDateTimePattern by it, and has no other use for it.
  - Qt's 'writes the data member std::optional<int>
    QDateTimePattern::m_baseYear': a data member of a type Python has no way
    to hand over yet.

  What to expect
  --------------

  - The C++ QDateTimePattern is created at the first use, not by
    'QDateTimePattern(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDateTimePattern back gives a copy the ritual made
    for Python, in a new cute QDateTimePattern.
  - Each name of Qt's QDateTimePattern that has no cute function yet,
    'parse', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def fromQtFormat(format: str) -> QDateTimePattern:
    """
    Calls Qt's 'QDateTimePattern QDateTimePattern::fromQtFormat(QStringView
    format)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimepattern.html#fromQtFormat

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QDateTimePattern
      A new cute QDateTimePattern around the copy Qt gave back. Python owns
      it.
    """
    #  QDateTimePattern QDateTimePattern::fromQtFormat(QStringView format)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QDateTimePattern12fromQtFormatE11QStringView',
        format,
    )
    return QDateTimePattern._cuteOwning(address)

  @staticmethod
  @overload(QLocale)
  @overload(QLocale, QLocale.FormatType)
  def forLocale(
      locale: QLocale,
      format: QLocale.FormatType = QLocale.FormatType.LongFormat,
  ) -> QDateTimePattern:
    """
    Calls Qt's 'QDateTimePattern QDateTimePattern::forLocale(const QLocale
    &locale, QLocale::FormatType format)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimepattern.html#forLocale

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

    QDateTimePattern
      A new cute QDateTimePattern around the copy Qt gave back. Python owns
      it.
    """
    #  QDateTimePattern QDateTimePattern::forLocale(const QLocale &locale,
    #      QLocale::FormatType format)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QDateTimePattern9forLocaleERK7QLocaleNS0_10FormatTypeE',
        CuteMixin._valueOf(locale), format.value,
    )
    return QDateTimePattern._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDateTimePattern'

  #  Qt's '~QDateTimePattern()'. Naming it makes this a value class: Python
  #  owns every C++ QDateTimePattern behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QDateTimePatternD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDateTimePattern, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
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
    Reads Qt's data member 'QList<QDateTimePattern::Field>
    QDateTimePattern::m_fields' in place: what it gives stands for the member
    itself, and a change made through it changes this QDateTimePattern. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<Field> QDateTimePattern::m_fields
    address = self.uglySide.call('ritual_get_16QDateTimePattern8m_fields')
    return QList[QtTemporalPattern.TemporalField]._cuteInside(address, self)

  @m_locale.GET
  def _getM_locale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QDateTimePattern::m_locale' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDateTimePattern. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLocale QDateTimePattern::m_locale
    address = self.uglySide.call('ritual_get_16QDateTimePattern8m_locale')
    return QLocale._cuteInside(address, self)

  @m_calendar.GET
  def _getM_calendar(self) -> QCalendar:
    """
    Reads Qt's data member 'QCalendar QDateTimePattern::m_calendar' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDateTimePattern. It keeps this object alive while it is
    held.
    """
    #  reads the data member QCalendar QDateTimePattern::m_calendar
    address = self.uglySide.call('ritual_get_16QDateTimePattern10m_calendar')
    from . import QCalendar
    return QCalendar._cuteInside(address, self)

  @m_baseYear.GET
  def _getM_baseYear(self) -> Optional[int]:
    """
    Reads Qt's data member 'std::optional<int> QDateTimePattern::m_baseYear'.
    """
    #  reads the data member std::optional<int> QDateTimePattern::m_baseYear
    address = self.uglySide.call('ritual_get_16QDateTimePattern10m_baseYear')
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  def dateTimeSupport(self) -> QtTemporalPattern.SupportType:
    """
    Calls Qt's 'QtTemporalPattern::SupportType
    QDateTimePattern::dateTimeSupport() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimepattern.html#dateTimeSupport

    Returns
    -------

    QtTemporalPattern.SupportType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtTemporalPattern.SupportType(number)' gives.
    """
    #  QtTemporalPattern::SupportType QDateTimePattern::dateTimeSupport()
    #      const
    return QtTemporalPattern.SupportType(self.uglySide.call(
        'ritual_ZNK16QDateTimePattern15dateTimeSupportEv',
    ))

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QDateTimePattern::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimepattern.html#isValid
    """
    #  bool QDateTimePattern::isValid() const
    return self.uglySide.call('ritual_ZNK16QDateTimePattern7isValidEv')

  def locale(self) -> QLocale:
    """
    Calls Qt's 'const QLocale &QDateTimePattern::locale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimepattern.html#locale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.
    """
    #  const QLocale &QDateTimePattern::locale() const
    address = self.uglySide.call('ritual_ZNK16QDateTimePattern6localeEv')
    return QLocale._cuteOwning(address)

  def baseYear(self) -> Optional[int]:
    """
    Calls Qt's 'std::optional<int> QDateTimePattern::baseYear() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimepattern.html#baseYear

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<int> QDateTimePattern::baseYear() const
    address = self.uglySide.call('ritual_ZNK16QDateTimePattern8baseYearEv')
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  def calendar(self) -> QCalendar:
    """
    Calls Qt's 'QCalendar QDateTimePattern::calendar() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimepattern.html#calendar

    Returns
    -------

    QCalendar
      A new cute QCalendar around the copy Qt gave back. Python owns it.
    """
    #  QCalendar QDateTimePattern::calendar() const
    address = self.uglySide.call('ritual_ZNK16QDateTimePattern8calendarEv')
    from . import QCalendar
    return QCalendar._cuteOwning(address)

  @overload(QDateTime)
  def serialize(self, datetime: QDateTime) -> str:
    """
    Calls Qt's 'QString QDateTimePattern::serialize(const QDateTime
    &datetime) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimepattern.html#serialize

    Parameters
    ----------

    datetime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDateTimePattern::serialize(const QDateTime &datetime) const
    return self.uglySide.call(
        'ritual_ZNK16QDateTimePattern9serializeERK9QDateTime',
        self._valueOf(datetime),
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
    Writes Qt's data member 'QList<QDateTimePattern::Field>
    QDateTimePattern::m_fields'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QtTemporalPattern.TemporalField](value)
    if not isinstance(value, QList[QtTemporalPattern.TemporalField]):
      raise TypeException(
          'm_fields', value, QList[QtTemporalPattern.TemporalField])
    #  writes the data member QList<Field> QDateTimePattern::m_fields
    self.uglySide.call(
        'ritual_set_16QDateTimePattern8m_fields', self._valueOf(value),
    )

  @m_locale.SET
  def _setM_locale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QDateTimePattern::m_locale'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QLocale):
      raise TypeException('m_locale', value, QLocale)
    #  writes the data member QLocale QDateTimePattern::m_locale
    self.uglySide.call(
        'ritual_set_16QDateTimePattern8m_locale', self._valueOf(value),
    )

  @m_calendar.SET
  def _setM_calendar(self, value: QCalendar) -> None:
    """
    Writes Qt's data member 'QCalendar QDateTimePattern::m_calendar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCalendar
    if not isinstance(value, QCalendar):
      raise TypeException('m_calendar', value, QCalendar)
    #  writes the data member QCalendar QDateTimePattern::m_calendar
    self.uglySide.call(
        'ritual_set_16QDateTimePattern10m_calendar', self._valueOf(value),
    )

  @overload(QLocale)
  def setLocale(self, loc: QLocale) -> None:
    """
    Calls Qt's 'void QDateTimePattern::setLocale(const QLocale &loc)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimepattern.html#setLocale

    Parameters
    ----------

    loc : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QDateTimePattern::setLocale(const QLocale &loc)
    self.uglySide.call(
        'ritual_ZN16QDateTimePattern9setLocaleERK7QLocale',
        self._valueOf(loc),
    )

  @overload(int)
  def setBaseYear(self, centuryStart: int) -> None:
    """
    Calls Qt's 'void QDateTimePattern::setBaseYear(int centuryStart)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimepattern.html#setBaseYear

    Parameters
    ----------

    centuryStart : int
      Passed on as it is.
    """
    #  void QDateTimePattern::setBaseYear(int centuryStart)
    self.uglySide.call(
        'ritual_ZN16QDateTimePattern11setBaseYearEi', centuryStart,
    )

  @overload(QCalendar)
  def setCalendar(self, cal: QCalendar) -> None:
    """
    Calls Qt's 'void QDateTimePattern::setCalendar(QCalendar cal)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimepattern.html#setCalendar

    Parameters
    ----------

    cal : QCalendar
      Passed on as a value: Qt reads the C++ QCalendar, which stays Python's
      own.
    """
    #  void QDateTimePattern::setCalendar(QCalendar cal)
    self.uglySide.call(
        'ritual_ZN16QDateTimePattern11setCalendarE9QCalendar',
        self._valueOf(cal),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDateTimePattern:
    """
    Gives a new QDateTimePattern made by Qt's copy constructor: a C++
    QDateTimePattern of its own, which Python owns, holding what this one
    holds.
    """
    return QDateTimePattern(self)

  def __deepcopy__(self, memo: dict) -> QDateTimePattern:
    """As '__copy__': C++ copies a QDateTimePattern whole."""
    return QDateTimePattern(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[WAIT['QtTemporalPattern.TemporalField']])
  def __init__(self, fs: QList[QtTemporalPattern.TemporalField]) -> None:
    """
    Notes what was given, for Qt's 'QDateTimePattern::QDateTimePattern(const
    QList<Field> &fs)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimepattern.html#QDateTimePattern

    Parameters
    ----------

    fs : QList[QtTemporalPattern.TemporalField]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QDateTimePattern::QDateTimePattern(const QList<Field> &fs)
    self._noteCreation(QDateTimePattern, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QDateTimePatternC1ERK5QListIN17QtTemporalPattern13Tempo'
        'ralFieldEE',
        self._valueOf(fs),
    ))

  @overload(QList[WAIT['QtTemporalPattern.TemporalField']], int)
  def __init__(
      self,
      fs: QList[QtTemporalPattern.TemporalField],
      centuryStart: int,
  ) -> None:
    """
    Notes what was given, for Qt's 'QDateTimePattern::QDateTimePattern(const
    QList<Field> &fs, int centuryStart)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimepattern.html#QDateTimePattern

    Parameters
    ----------

    fs : QList[QtTemporalPattern.TemporalField]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    centuryStart : int
      Passed on as it is.
    """
    #  QDateTimePattern::QDateTimePattern(const QList<Field> &fs, int
    #      centuryStart)
    self._noteCreation(QDateTimePattern, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QDateTimePatternC1ERK5QListIN17QtTemporalPattern13Tempo'
        'ralFieldEEi',
        self._valueOf(fs), centuryStart,
    ))

  @overload(THIS)
  def __init__(self, other: QDateTimePattern) -> None:
    """
    Notes what was given, for Qt's 'QDateTimePattern::QDateTimePattern(const
    QDateTimePattern &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimepattern.html#QDateTimePattern

    Parameters
    ----------

    other : QDateTimePattern
      Passed on as a value: Qt reads the C++ QDateTimePattern, which stays
      Python's own.
    """
    #  QDateTimePattern::QDateTimePattern(const QDateTimePattern &other)
    self._noteCreation(QDateTimePattern, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QDateTimePatternC1ERKS_', self._valueOf(other),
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
    Calls Qt's 'void QDateTimePattern::clearBaseYear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimepattern.html#clearBaseYear
    """
    #  void QDateTimePattern::clearBaseYear()
    self.uglySide.call('ritual_ZN16QDateTimePattern13clearBaseYearEv')

  @staticmethod
  def parse(*__, **_) -> Never:
    """
    Qt's 'QtTemporalPattern::ParseResult<QDateTime>
    QDateTimePattern::parse(QStringView text, const QDateTime &defaults)
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QDateTimePattern.parse' has no cute function yet. Qt's "
        "'QtTemporalPattern::ParseResult<QDateTime> "
        "QDateTimePattern::parse(QStringView text, const QDateTime "
        "&defaults) const': gives a type Python has no way to take yet.")
