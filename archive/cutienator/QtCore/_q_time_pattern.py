"""
QTimePattern binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qttemporalpattern_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTimePattern to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QtTemporalPattern, QList, QLocale

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QTime
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTime = WAIT['QTime']


class QTimePattern(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTimePattern: a plain Python object standing in front
  of one C++ QTimePattern.

  C++ hands a QTimePattern around as a copy, so every C++ QTimePattern behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTimePattern that has a ritual and that Python can
  call so far, 7 names in all: 'timeSupport', 'isValid', 'setLocale',
  'locale', 'serialize', 'fromQtFormat', 'forLocale'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QTimePattern
  that Python can read are attributes, 2 in all: 'm_fields', 'm_locale'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTemporalPattern::ParseResult<QTime>
    QTimePattern::parse(QStringView text, QTime defaults) const': gives a
    type Python has no way to take yet.
  - Qt's 'QTimePattern::~QTimePattern()': the destructor: Python removes its
    C++ QTimePattern by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTimePattern is created at the first use, not by
    'QTimePattern(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTimePattern back gives a copy the ritual made for
    Python, in a new cute QTimePattern.
  - Each name of Qt's QTimePattern that has no cute function yet, 'parse',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def fromQtFormat(format: str) -> QTimePattern:
    """
    Calls Qt's 'QTimePattern QTimePattern::fromQtFormat(QStringView format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimepattern.html#fromQtFormat

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QTimePattern
      A new cute QTimePattern around the copy Qt gave back. Python owns it.
    """
    #  QTimePattern QTimePattern::fromQtFormat(QStringView format)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN12QTimePattern12fromQtFormatE11QStringView',
        format,
    )
    return QTimePattern._cuteOwning(address)

  @staticmethod
  @overload(QLocale)
  @overload(QLocale, QLocale.FormatType)
  def forLocale(
      locale: QLocale,
      format: QLocale.FormatType = QLocale.FormatType.LongFormat,
  ) -> QTimePattern:
    """
    Calls Qt's 'QTimePattern QTimePattern::forLocale(const QLocale &locale,
    QLocale::FormatType format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimepattern.html#forLocale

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

    QTimePattern
      A new cute QTimePattern around the copy Qt gave back. Python owns it.
    """
    #  QTimePattern QTimePattern::forLocale(const QLocale &locale,
    #      QLocale::FormatType format)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN12QTimePattern9forLocaleERK7QLocaleNS0_10FormatTypeE',
        CuteMixin._valueOf(locale), format.value,
    )
    return QTimePattern._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTimePattern'

  #  Qt's '~QTimePattern()'. Naming it makes this a value class: Python owns
  #  every C++ QTimePattern behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QTimePatternD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTimePattern, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_fields = Field()
  m_locale = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fields.GET
  def _getM_fields(self) -> QList[QtTemporalPattern.TemporalField]:
    """
    Reads Qt's data member 'QList<QTimePattern::Field>
    QTimePattern::m_fields' in place: what it gives stands for the member
    itself, and a change made through it changes this QTimePattern. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<Field> QTimePattern::m_fields
    address = self.uglySide.call('ritual_get_12QTimePattern8m_fields')
    return QList[QtTemporalPattern.TemporalField]._cuteInside(address, self)

  @m_locale.GET
  def _getM_locale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QTimePattern::m_locale' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTimePattern. It keeps this object alive while it is held.
    """
    #  reads the data member QLocale QTimePattern::m_locale
    address = self.uglySide.call('ritual_get_12QTimePattern8m_locale')
    return QLocale._cuteInside(address, self)

  def timeSupport(self) -> QtTemporalPattern.SupportType:
    """
    Calls Qt's 'QtTemporalPattern::SupportType QTimePattern::timeSupport()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimepattern.html#timeSupport

    Returns
    -------

    QtTemporalPattern.SupportType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtTemporalPattern.SupportType(number)' gives.
    """
    #  QtTemporalPattern::SupportType QTimePattern::timeSupport() const
    return QtTemporalPattern.SupportType(self.uglySide.call(
        'ritual_ZNK12QTimePattern11timeSupportEv',
    ))

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QTimePattern::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimepattern.html#isValid
    """
    #  bool QTimePattern::isValid() const
    return self.uglySide.call('ritual_ZNK12QTimePattern7isValidEv')

  def locale(self) -> QLocale:
    """
    Calls Qt's 'const QLocale &QTimePattern::locale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimepattern.html#locale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.
    """
    #  const QLocale &QTimePattern::locale() const
    address = self.uglySide.call('ritual_ZNK12QTimePattern6localeEv')
    return QLocale._cuteOwning(address)

  @overload(QTime)
  def serialize(self, time: QTime) -> str:
    """
    Calls Qt's 'QString QTimePattern::serialize(const QTime &time) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimepattern.html#serialize

    Parameters
    ----------

    time : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTimePattern::serialize(const QTime &time) const
    return self.uglySide.call(
        'ritual_ZNK12QTimePattern9serializeERK5QTime', self._valueOf(time),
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
    Writes Qt's data member 'QList<QTimePattern::Field>
    QTimePattern::m_fields'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QtTemporalPattern.TemporalField](value)
    if not isinstance(value, QList[QtTemporalPattern.TemporalField]):
      raise TypeException(
          'm_fields', value, QList[QtTemporalPattern.TemporalField])
    #  writes the data member QList<Field> QTimePattern::m_fields
    self.uglySide.call(
        'ritual_set_12QTimePattern8m_fields', self._valueOf(value),
    )

  @m_locale.SET
  def _setM_locale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QTimePattern::m_locale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QLocale):
      raise TypeException('m_locale', value, QLocale)
    #  writes the data member QLocale QTimePattern::m_locale
    self.uglySide.call(
        'ritual_set_12QTimePattern8m_locale', self._valueOf(value),
    )

  @overload(QLocale)
  def setLocale(self, loc: QLocale) -> None:
    """
    Calls Qt's 'void QTimePattern::setLocale(const QLocale &loc)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimepattern.html#setLocale

    Parameters
    ----------

    loc : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QTimePattern::setLocale(const QLocale &loc)
    self.uglySide.call(
        'ritual_ZN12QTimePattern9setLocaleERK7QLocale', self._valueOf(loc),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTimePattern:
    """
    Gives a new QTimePattern made by Qt's copy constructor: a C++
    QTimePattern of its own, which Python owns, holding what this one holds.
    """
    return QTimePattern(self)

  def __deepcopy__(self, memo: dict) -> QTimePattern:
    """As '__copy__': C++ copies a QTimePattern whole."""
    return QTimePattern(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[WAIT['QtTemporalPattern.TemporalField']])
  def __init__(self, fs: QList[QtTemporalPattern.TemporalField]) -> None:
    """
    Notes what was given, for Qt's 'QTimePattern::QTimePattern(const
    QList<Field> &fs)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimepattern.html#QTimePattern

    Parameters
    ----------

    fs : QList[QtTemporalPattern.TemporalField]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QTimePattern::QTimePattern(const QList<Field> &fs)
    self._noteCreation(QTimePattern, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN12QTimePatternC1ERK5QListIN17QtTemporalPattern13TemporalF'
        'ieldEE',
        self._valueOf(fs),
    ))

  @overload(THIS)
  def __init__(self, other: QTimePattern) -> None:
    """
    Notes what was given, for Qt's 'QTimePattern::QTimePattern(const
    QTimePattern &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimepattern.html#QTimePattern

    Parameters
    ----------

    other : QTimePattern
      Passed on as a value: Qt reads the C++ QTimePattern, which stays
      Python's own.
    """
    #  QTimePattern::QTimePattern(const QTimePattern &other)
    self._noteCreation(QTimePattern, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QTimePatternC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def parse(*__, **_) -> Never:
    """
    Qt's 'QtTemporalPattern::ParseResult<QTime>
    QTimePattern::parse(QStringView text, QTime defaults) const': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QTimePattern.parse' has no cute function yet. Qt's "
        "'QtTemporalPattern::ParseResult<QTime> "
        "QTimePattern::parse(QStringView text, QTime defaults) const': "
        "gives a type Python has no way to take yet.")
