"""
QJulianCalendar binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qjuliancalendar_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QJulianCalendar to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from . import QCalendar, QRomanCalendar, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple


class QJulianCalendar(QRomanCalendar):
  """
  The cute side of Qt's QJulianCalendar: a plain Python object standing in
  front of one C++ QJulianCalendar.

  It is built on the cute 'QRomanCalendar', as Qt's QJulianCalendar is built
  on Qt's QRomanCalendar, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QJulianCalendar that has a ritual and that Python
  can call so far, 5 names in all: 'name', 'nameList', 'isLeapYear',
  'dateToJulianDay', 'julianDayToDate'. It can be made from Python, in 1 way;
  see '__init__'.

  What to expect
  --------------

  - The C++ QJulianCalendar is created at the first use, not by
    'QJulianCalendar(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QJulianCalendar.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def nameList() -> QStringList:
    """
    Calls Qt's 'QStringList QJulianCalendar::nameList()'.

    Qt's own words: https://doc.qt.io/qt-6/qjuliancalendar.html#nameList

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QJulianCalendar::nameList()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN15QJulianCalendar8nameListEv',
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJulianCalendar'

  #  A C++ QJulianCalendar Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QJulianCalendar'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def name(self) -> str:
    """
    Calls Qt's 'QString QJulianCalendar::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjuliancalendar.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJulianCalendar::name() const
    ritual = 'ritual_ZNK15QJulianCalendar4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QJulianCalendar4nameEv'
    return self.uglySide.call(ritual)

  @overload(int)
  def isLeapYear(self, year: int) -> bool:
    """
    Calls Qt's 'bool QJulianCalendar::isLeapYear(int year) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjuliancalendar.html#isLeapYear

    Parameters
    ----------

    year : int
      Passed on as it is.
    """
    #  bool QJulianCalendar::isLeapYear(int year) const
    ritual = 'ritual_ZNK15QJulianCalendar10isLeapYearEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QJulianCalendar10isLeapYearEi'
    return self.uglySide.call(ritual, year)

  @overload(int, int, int)
  def dateToJulianDay(
      self,
      year: int,
      month: int,
      day: int,
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QJulianCalendar::dateToJulianDay(int year, int month,
    int day, qint64 *jd) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjuliancalendar.html#dateToJulianDay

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
      What Qt gave back. Then what Qt left in 'jd'.
    """
    #  bool QJulianCalendar::dateToJulianDay(int year, int month, int day,
    #      qint64 *jd) const
    jd = ctypes.c_longlong()
    ritual = 'ritual_ZNK15QJulianCalendar15dateToJulianDayEiiiPx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QJulianCalendar15dateToJulianDayEiiiPx'
    given = self.uglySide.call(
        ritual, year, month, day, ctypes.addressof(jd),
    )
    return given, jd.value

  @overload(int)
  def julianDayToDate(self, jd: int) -> QCalendar.YearMonthDay:
    """
    Calls Qt's 'QCalendar::YearMonthDay
    QJulianCalendar::julianDayToDate(qint64 jd) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjuliancalendar.html#julianDayToDate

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
    #  QCalendar::YearMonthDay QJulianCalendar::julianDayToDate(qint64 jd)
    #      const
    ritual = 'ritual_ZNK15QJulianCalendar15julianDayToDateEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QJulianCalendar15julianDayToDateEx'
    address = self.uglySide.call(ritual, jd)
    return QCalendar.YearMonthDay._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QJulianCalendar::QJulianCalendar()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjuliancalendar.html#QJulianCalendar
    """
    #  QJulianCalendar::QJulianCalendar()
    self._noteCreation(QJulianCalendar, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QJulianCalendarC1Ev',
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
