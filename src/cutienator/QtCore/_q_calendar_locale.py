"""
QCalendarLocale binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qcalendarbackend_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCalendarLocale to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QLocale, QLocaleData


class QCalendarLocale(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCalendarLocale: a plain Python object standing in
  front of one C++ QCalendarLocale.

  C++ hands a QCalendarLocale around as a copy, so every C++ QCalendarLocale
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCalendarLocale that has a ritual and that Python
  can call so far, 2 names in all: 'monthName', 'standaloneMonthName'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QCalendarLocale that Python can read are attributes, 15 in all:
  'm_language_id', 'm_script_id', 'm_territory_id',
  'm_longMonthStandalone_idx', 'm_longMonth_idx',
  'm_shortMonthStandalone_idx', 'm_shortMonth_idx',
  'm_narrowMonthStandalone_idx', 'm_narrowMonth_idx',
  'm_longMonthStandalone_size', 'm_longMonth_size',
  'm_shortMonthStandalone_size', 'm_shortMonth_size',
  'm_narrowMonthStandalone_size', 'm_narrowMonth_size'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCalendarLocale::~QCalendarLocale()': the destructor: Python
    removes its C++ QCalendarLocale by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCalendarLocale is created at the first use, not by
    'QCalendarLocale(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCalendarLocale back gives a copy the ritual made for
    Python, in a new cute QCalendarLocale.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCalendarLocale'

  #  Qt's '~QCalendarLocale()'. Naming it makes this a value class: Python
  #  owns every C++ QCalendarLocale behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QCalendarLocaleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCalendarLocale, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_language_id = Field()
  m_script_id = Field()
  m_territory_id = Field()
  m_longMonthStandalone_idx = Field()
  m_longMonth_idx = Field()
  m_shortMonthStandalone_idx = Field()
  m_shortMonth_idx = Field()
  m_narrowMonthStandalone_idx = Field()
  m_narrowMonth_idx = Field()
  m_longMonthStandalone_size = Field()
  m_longMonth_size = Field()
  m_shortMonthStandalone_size = Field()
  m_shortMonth_size = Field()
  m_narrowMonthStandalone_size = Field()
  m_narrowMonth_size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_language_id.GET
  def _getM_language_id(self) -> int:
    """
    Reads Qt's data member 'quint16 QCalendarLocale::m_language_id'.
    """
    #  reads the data member quint16 QCalendarLocale::m_language_id
    return self.uglySide.call('ritual_get_15QCalendarLocale13m_language_id')

  @m_script_id.GET
  def _getM_script_id(self) -> int:
    """
    Reads Qt's data member 'quint16 QCalendarLocale::m_script_id'.
    """
    #  reads the data member quint16 QCalendarLocale::m_script_id
    return self.uglySide.call('ritual_get_15QCalendarLocale11m_script_id')

  @m_territory_id.GET
  def _getM_territory_id(self) -> int:
    """
    Reads Qt's data member 'quint16 QCalendarLocale::m_territory_id'.
    """
    #  reads the data member quint16 QCalendarLocale::m_territory_id
    return self.uglySide.call('ritual_get_15QCalendarLocale14m_territory_id')

  @m_longMonthStandalone_idx.GET
  def _getM_longMonthStandalone_idx(self) -> int:
    """
    Reads Qt's data member 'quint16
    QCalendarLocale::m_longMonthStandalone_idx'.
    """
    #  reads the data member quint16
    #      QCalendarLocale::m_longMonthStandalone_idx
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale25m_longMonthStandalone_idx',
    )

  @m_longMonth_idx.GET
  def _getM_longMonth_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QCalendarLocale::m_longMonth_idx'.
    """
    #  reads the data member quint16 QCalendarLocale::m_longMonth_idx
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale15m_longMonth_idx',
    )

  @m_shortMonthStandalone_idx.GET
  def _getM_shortMonthStandalone_idx(self) -> int:
    """
    Reads Qt's data member 'quint16
    QCalendarLocale::m_shortMonthStandalone_idx'.
    """
    #  reads the data member quint16
    #      QCalendarLocale::m_shortMonthStandalone_idx
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale26m_shortMonthStandalone_idx',
    )

  @m_shortMonth_idx.GET
  def _getM_shortMonth_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QCalendarLocale::m_shortMonth_idx'.
    """
    #  reads the data member quint16 QCalendarLocale::m_shortMonth_idx
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale16m_shortMonth_idx',
    )

  @m_narrowMonthStandalone_idx.GET
  def _getM_narrowMonthStandalone_idx(self) -> int:
    """
    Reads Qt's data member 'quint16
    QCalendarLocale::m_narrowMonthStandalone_idx'.
    """
    #  reads the data member quint16
    #      QCalendarLocale::m_narrowMonthStandalone_idx
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale27m_narrowMonthStandalone_idx',
    )

  @m_narrowMonth_idx.GET
  def _getM_narrowMonth_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QCalendarLocale::m_narrowMonth_idx'.
    """
    #  reads the data member quint16 QCalendarLocale::m_narrowMonth_idx
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale17m_narrowMonth_idx',
    )

  @m_longMonthStandalone_size.GET
  def _getM_longMonthStandalone_size(self) -> int:
    """
    Reads Qt's data member 'quint16
    QCalendarLocale::m_longMonthStandalone_size'.
    """
    #  reads the data member quint16
    #      QCalendarLocale::m_longMonthStandalone_size
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale26m_longMonthStandalone_size',
    )

  @m_longMonth_size.GET
  def _getM_longMonth_size(self) -> int:
    """
    Reads Qt's data member 'quint16 QCalendarLocale::m_longMonth_size'.
    """
    #  reads the data member quint16 QCalendarLocale::m_longMonth_size
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale16m_longMonth_size',
    )

  @m_shortMonthStandalone_size.GET
  def _getM_shortMonthStandalone_size(self) -> int:
    """
    Reads Qt's data member 'quint8
    QCalendarLocale::m_shortMonthStandalone_size'.
    """
    #  reads the data member quint8
    #      QCalendarLocale::m_shortMonthStandalone_size
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale27m_shortMonthStandalone_size',
    )

  @m_shortMonth_size.GET
  def _getM_shortMonth_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QCalendarLocale::m_shortMonth_size'.
    """
    #  reads the data member quint8 QCalendarLocale::m_shortMonth_size
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale17m_shortMonth_size',
    )

  @m_narrowMonthStandalone_size.GET
  def _getM_narrowMonthStandalone_size(self) -> int:
    """
    Reads Qt's data member 'quint8
    QCalendarLocale::m_narrowMonthStandalone_size'.
    """
    #  reads the data member quint8
    #      QCalendarLocale::m_narrowMonthStandalone_size
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale28m_narrowMonthStandalone_size',
    )

  @m_narrowMonth_size.GET
  def _getM_narrowMonth_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QCalendarLocale::m_narrowMonth_size'.
    """
    #  reads the data member quint8 QCalendarLocale::m_narrowMonth_size
    return self.uglySide.call(
        'ritual_get_15QCalendarLocale18m_narrowMonth_size',
    )

  @overload(QLocale.FormatType)
  def monthName(self, type: QLocale.FormatType) -> QLocaleData.DataRange:
    """
    Calls Qt's 'QLocaleData::DataRange
    QCalendarLocale::monthName(QLocale::FormatType type) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarlocale.html#monthName

    Parameters
    ----------

    type : QLocale.FormatType
      Passed on as its number.

    Returns
    -------

    QLocaleData.DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  QLocaleData::DataRange QCalendarLocale::monthName(QLocale::FormatType
    #      type) const
    address = self.uglySide.call(
        'ritual_ZNK15QCalendarLocale9monthNameEN7QLocale10FormatTypeE',
        type.value,
    )
    return QLocaleData.DataRange._cuteOwning(address)

  @overload(QLocale.FormatType)
  def standaloneMonthName(
      self,
      type: QLocale.FormatType,
  ) -> QLocaleData.DataRange:
    """
    Calls Qt's 'QLocaleData::DataRange
    QCalendarLocale::standaloneMonthName(QLocale::FormatType type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarlocale.html#standaloneMonthName

    Parameters
    ----------

    type : QLocale.FormatType
      Passed on as its number.

    Returns
    -------

    QLocaleData.DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  QLocaleData::DataRange
    #      QCalendarLocale::standaloneMonthName(QLocale::FormatType type)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK15QCalendarLocale19standaloneMonthNameEN7QLocale10Format'
        'TypeE',
        type.value,
    )
    return QLocaleData.DataRange._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_language_id.SET
  def _setM_language_id(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QCalendarLocale::m_language_id'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_language_id', value, int)
    #  writes the data member quint16 QCalendarLocale::m_language_id
    self.uglySide.call('ritual_set_15QCalendarLocale13m_language_id', value)

  @m_script_id.SET
  def _setM_script_id(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QCalendarLocale::m_script_id'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_script_id', value, int)
    #  writes the data member quint16 QCalendarLocale::m_script_id
    self.uglySide.call('ritual_set_15QCalendarLocale11m_script_id', value)

  @m_territory_id.SET
  def _setM_territory_id(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QCalendarLocale::m_territory_id'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_territory_id', value, int)
    #  writes the data member quint16 QCalendarLocale::m_territory_id
    self.uglySide.call('ritual_set_15QCalendarLocale14m_territory_id', value)

  @m_longMonthStandalone_idx.SET
  def _setM_longMonthStandalone_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QCalendarLocale::m_longMonthStandalone_idx'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longMonthStandalone_idx', value, int)
    #  writes the data member quint16
    #      QCalendarLocale::m_longMonthStandalone_idx
    self.uglySide.call(
        'ritual_set_15QCalendarLocale25m_longMonthStandalone_idx', value,
    )

  @m_longMonth_idx.SET
  def _setM_longMonth_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QCalendarLocale::m_longMonth_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longMonth_idx', value, int)
    #  writes the data member quint16 QCalendarLocale::m_longMonth_idx
    self.uglySide.call(
        'ritual_set_15QCalendarLocale15m_longMonth_idx', value,
    )

  @m_shortMonthStandalone_idx.SET
  def _setM_shortMonthStandalone_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QCalendarLocale::m_shortMonthStandalone_idx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortMonthStandalone_idx', value, int)
    #  writes the data member quint16
    #      QCalendarLocale::m_shortMonthStandalone_idx
    self.uglySide.call(
        'ritual_set_15QCalendarLocale26m_shortMonthStandalone_idx', value,
    )

  @m_shortMonth_idx.SET
  def _setM_shortMonth_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QCalendarLocale::m_shortMonth_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortMonth_idx', value, int)
    #  writes the data member quint16 QCalendarLocale::m_shortMonth_idx
    self.uglySide.call(
        'ritual_set_15QCalendarLocale16m_shortMonth_idx', value,
    )

  @m_narrowMonthStandalone_idx.SET
  def _setM_narrowMonthStandalone_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QCalendarLocale::m_narrowMonthStandalone_idx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_narrowMonthStandalone_idx', value, int)
    #  writes the data member quint16
    #      QCalendarLocale::m_narrowMonthStandalone_idx
    self.uglySide.call(
        'ritual_set_15QCalendarLocale27m_narrowMonthStandalone_idx', value,
    )

  @m_narrowMonth_idx.SET
  def _setM_narrowMonth_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QCalendarLocale::m_narrowMonth_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_narrowMonth_idx', value, int)
    #  writes the data member quint16 QCalendarLocale::m_narrowMonth_idx
    self.uglySide.call(
        'ritual_set_15QCalendarLocale17m_narrowMonth_idx', value,
    )

  @m_longMonthStandalone_size.SET
  def _setM_longMonthStandalone_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QCalendarLocale::m_longMonthStandalone_size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longMonthStandalone_size', value, int)
    #  writes the data member quint16
    #      QCalendarLocale::m_longMonthStandalone_size
    self.uglySide.call(
        'ritual_set_15QCalendarLocale26m_longMonthStandalone_size', value,
    )

  @m_longMonth_size.SET
  def _setM_longMonth_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QCalendarLocale::m_longMonth_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longMonth_size', value, int)
    #  writes the data member quint16 QCalendarLocale::m_longMonth_size
    self.uglySide.call(
        'ritual_set_15QCalendarLocale16m_longMonth_size', value,
    )

  @m_shortMonthStandalone_size.SET
  def _setM_shortMonthStandalone_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QCalendarLocale::m_shortMonthStandalone_size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortMonthStandalone_size', value, int)
    #  writes the data member quint8
    #      QCalendarLocale::m_shortMonthStandalone_size
    self.uglySide.call(
        'ritual_set_15QCalendarLocale27m_shortMonthStandalone_size', value,
    )

  @m_shortMonth_size.SET
  def _setM_shortMonth_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCalendarLocale::m_shortMonth_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortMonth_size', value, int)
    #  writes the data member quint8 QCalendarLocale::m_shortMonth_size
    self.uglySide.call(
        'ritual_set_15QCalendarLocale17m_shortMonth_size', value,
    )

  @m_narrowMonthStandalone_size.SET
  def _setM_narrowMonthStandalone_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QCalendarLocale::m_narrowMonthStandalone_size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_narrowMonthStandalone_size', value, int)
    #  writes the data member quint8
    #      QCalendarLocale::m_narrowMonthStandalone_size
    self.uglySide.call(
        'ritual_set_15QCalendarLocale28m_narrowMonthStandalone_size', value,
    )

  @m_narrowMonth_size.SET
  def _setM_narrowMonth_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCalendarLocale::m_narrowMonth_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_narrowMonth_size', value, int)
    #  writes the data member quint8 QCalendarLocale::m_narrowMonth_size
    self.uglySide.call(
        'ritual_set_15QCalendarLocale18m_narrowMonth_size', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCalendarLocale:
    """
    Gives a new QCalendarLocale made by Qt's copy constructor: a C++
    QCalendarLocale of its own, which Python owns, holding what this one
    holds.
    """
    return QCalendarLocale(self)

  def __deepcopy__(self, memo: dict) -> QCalendarLocale:
    """As '__copy__': C++ copies a QCalendarLocale whole."""
    return QCalendarLocale(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCalendarLocale::QCalendarLocale()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarlocale.html#QCalendarLocale
    """
    #  QCalendarLocale::QCalendarLocale()
    self._noteCreation(QCalendarLocale, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QCalendarLocaleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCalendarLocale) -> None:
    """
    Notes what was given, for Qt's 'QCalendarLocale::QCalendarLocale(const
    QCalendarLocale &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarlocale.html#QCalendarLocale

    Parameters
    ----------

    other : QCalendarLocale
      Passed on as a value: Qt reads the C++ QCalendarLocale, which stays
      Python's own.
    """
    #  QCalendarLocale::QCalendarLocale(const QCalendarLocale &other)
    self._noteCreation(QCalendarLocale, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QCalendarLocaleC1ERKS_', self._valueOf(other),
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
