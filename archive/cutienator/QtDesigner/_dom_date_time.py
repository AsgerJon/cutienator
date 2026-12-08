"""
DomDateTime binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomDateTime to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomDateTime(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomDateTime: a plain Python object standing in front
  of one C++ DomDateTime.

  What exists
  -----------

  Every function of Qt's DomDateTime that has a ritual and that Python can
  call so far, 26 names in all: 'read', 'write', 'elementHour',
  'setElementHour', 'hasElementHour', 'clearElementHour', 'elementMinute',
  'setElementMinute', 'hasElementMinute', 'clearElementMinute',
  'elementSecond', 'setElementSecond', 'hasElementSecond',
  'clearElementSecond', 'elementYear', 'setElementYear', 'hasElementYear',
  'clearElementYear', 'elementMonth', 'setElementMonth', 'hasElementMonth',
  'clearElementMonth', 'elementDay', 'setElementDay', 'hasElementDay',
  'clearElementDay'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's DomDateTime that Python can read are attributes, 7
  in all: 'm_children', 'm_hour', 'm_minute', 'm_second', 'm_year',
  'm_month', 'm_day'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomDateTime::~DomDateTime()': the destructor: Python never removes
    a C++ DomDateTime.

  What has no ritual
  ------------------

  4 of the 32 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomDateTime is created at the first use, not by
    'DomDateTime(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomDateTime.
  """

  #  The enums Qt writes inside DomDateTime, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomDateTime::Child' of Qt, with the 6 names Qt gives in it.
    """

    Hour = Kee[int](1)
    Minute = Kee[int](2)
    Second = Kee[int](4)
    Year = Kee[int](8)
    Month = Kee[int](16)
    Day = Kee[int](32)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomDateTime'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomDateTime, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_hour = Field()
  m_minute = Field()
  m_second = Field()
  m_year = Field()
  m_month = Field()
  m_day = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomDateTime::m_children'.
    """
    #  reads the data member uint DomDateTime::m_children
    return self.uglySide.call('ritual_get_11DomDateTime10m_children')

  @m_hour.GET
  def _getM_hour(self) -> int:
    """
    Reads Qt's data member 'int DomDateTime::m_hour'.
    """
    #  reads the data member int DomDateTime::m_hour
    return self.uglySide.call('ritual_get_11DomDateTime6m_hour')

  @m_minute.GET
  def _getM_minute(self) -> int:
    """
    Reads Qt's data member 'int DomDateTime::m_minute'.
    """
    #  reads the data member int DomDateTime::m_minute
    return self.uglySide.call('ritual_get_11DomDateTime8m_minute')

  @m_second.GET
  def _getM_second(self) -> int:
    """
    Reads Qt's data member 'int DomDateTime::m_second'.
    """
    #  reads the data member int DomDateTime::m_second
    return self.uglySide.call('ritual_get_11DomDateTime8m_second')

  @m_year.GET
  def _getM_year(self) -> int:
    """
    Reads Qt's data member 'int DomDateTime::m_year'.
    """
    #  reads the data member int DomDateTime::m_year
    return self.uglySide.call('ritual_get_11DomDateTime6m_year')

  @m_month.GET
  def _getM_month(self) -> int:
    """
    Reads Qt's data member 'int DomDateTime::m_month'.
    """
    #  reads the data member int DomDateTime::m_month
    return self.uglySide.call('ritual_get_11DomDateTime7m_month')

  @m_day.GET
  def _getM_day(self) -> int:
    """
    Reads Qt's data member 'int DomDateTime::m_day'.
    """
    #  reads the data member int DomDateTime::m_day
    return self.uglySide.call('ritual_get_11DomDateTime5m_day')

  def elementHour(self) -> int:
    """
    Calls Qt's 'int DomDateTime::elementHour() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#elementHour
    """
    #  int DomDateTime::elementHour() const
    return self.uglySide.call('ritual_ZNK11DomDateTime11elementHourEv')

  def hasElementHour(self) -> bool:
    """
    Calls Qt's 'bool DomDateTime::hasElementHour() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#hasElementHour
    """
    #  bool DomDateTime::hasElementHour() const
    return self.uglySide.call('ritual_ZNK11DomDateTime14hasElementHourEv')

  def elementMinute(self) -> int:
    """
    Calls Qt's 'int DomDateTime::elementMinute() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#elementMinute
    """
    #  int DomDateTime::elementMinute() const
    return self.uglySide.call('ritual_ZNK11DomDateTime13elementMinuteEv')

  def hasElementMinute(self) -> bool:
    """
    Calls Qt's 'bool DomDateTime::hasElementMinute() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#hasElementMinute
    """
    #  bool DomDateTime::hasElementMinute() const
    return self.uglySide.call('ritual_ZNK11DomDateTime16hasElementMinuteEv')

  def elementSecond(self) -> int:
    """
    Calls Qt's 'int DomDateTime::elementSecond() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#elementSecond
    """
    #  int DomDateTime::elementSecond() const
    return self.uglySide.call('ritual_ZNK11DomDateTime13elementSecondEv')

  def hasElementSecond(self) -> bool:
    """
    Calls Qt's 'bool DomDateTime::hasElementSecond() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#hasElementSecond
    """
    #  bool DomDateTime::hasElementSecond() const
    return self.uglySide.call('ritual_ZNK11DomDateTime16hasElementSecondEv')

  def elementYear(self) -> int:
    """
    Calls Qt's 'int DomDateTime::elementYear() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#elementYear
    """
    #  int DomDateTime::elementYear() const
    return self.uglySide.call('ritual_ZNK11DomDateTime11elementYearEv')

  def hasElementYear(self) -> bool:
    """
    Calls Qt's 'bool DomDateTime::hasElementYear() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#hasElementYear
    """
    #  bool DomDateTime::hasElementYear() const
    return self.uglySide.call('ritual_ZNK11DomDateTime14hasElementYearEv')

  def elementMonth(self) -> int:
    """
    Calls Qt's 'int DomDateTime::elementMonth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#elementMonth
    """
    #  int DomDateTime::elementMonth() const
    return self.uglySide.call('ritual_ZNK11DomDateTime12elementMonthEv')

  def hasElementMonth(self) -> bool:
    """
    Calls Qt's 'bool DomDateTime::hasElementMonth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#hasElementMonth
    """
    #  bool DomDateTime::hasElementMonth() const
    return self.uglySide.call('ritual_ZNK11DomDateTime15hasElementMonthEv')

  def elementDay(self) -> int:
    """
    Calls Qt's 'int DomDateTime::elementDay() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#elementDay
    """
    #  int DomDateTime::elementDay() const
    return self.uglySide.call('ritual_ZNK11DomDateTime10elementDayEv')

  def hasElementDay(self) -> bool:
    """
    Calls Qt's 'bool DomDateTime::hasElementDay() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#hasElementDay
    """
    #  bool DomDateTime::hasElementDay() const
    return self.uglySide.call('ritual_ZNK11DomDateTime13hasElementDayEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomDateTime::m_children'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomDateTime::m_children
    self.uglySide.call('ritual_set_11DomDateTime10m_children', value)

  @m_hour.SET
  def _setM_hour(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomDateTime::m_hour'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_hour', value, int)
    #  writes the data member int DomDateTime::m_hour
    self.uglySide.call('ritual_set_11DomDateTime6m_hour', value)

  @m_minute.SET
  def _setM_minute(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomDateTime::m_minute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minute', value, int)
    #  writes the data member int DomDateTime::m_minute
    self.uglySide.call('ritual_set_11DomDateTime8m_minute', value)

  @m_second.SET
  def _setM_second(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomDateTime::m_second'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_second', value, int)
    #  writes the data member int DomDateTime::m_second
    self.uglySide.call('ritual_set_11DomDateTime8m_second', value)

  @m_year.SET
  def _setM_year(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomDateTime::m_year'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_year', value, int)
    #  writes the data member int DomDateTime::m_year
    self.uglySide.call('ritual_set_11DomDateTime6m_year', value)

  @m_month.SET
  def _setM_month(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomDateTime::m_month'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_month', value, int)
    #  writes the data member int DomDateTime::m_month
    self.uglySide.call('ritual_set_11DomDateTime7m_month', value)

  @m_day.SET
  def _setM_day(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomDateTime::m_day'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_day', value, int)
    #  writes the data member int DomDateTime::m_day
    self.uglySide.call('ritual_set_11DomDateTime5m_day', value)

  @overload(int)
  def setElementHour(self, a: int) -> None:
    """
    Calls Qt's 'void DomDateTime::setElementHour(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#setElementHour

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomDateTime::setElementHour(int a)
    self.uglySide.call('ritual_ZN11DomDateTime14setElementHourEi', a)

  @overload(int)
  def setElementMinute(self, a: int) -> None:
    """
    Calls Qt's 'void DomDateTime::setElementMinute(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#setElementMinute

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomDateTime::setElementMinute(int a)
    self.uglySide.call('ritual_ZN11DomDateTime16setElementMinuteEi', a)

  @overload(int)
  def setElementSecond(self, a: int) -> None:
    """
    Calls Qt's 'void DomDateTime::setElementSecond(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#setElementSecond

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomDateTime::setElementSecond(int a)
    self.uglySide.call('ritual_ZN11DomDateTime16setElementSecondEi', a)

  @overload(int)
  def setElementYear(self, a: int) -> None:
    """
    Calls Qt's 'void DomDateTime::setElementYear(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#setElementYear

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomDateTime::setElementYear(int a)
    self.uglySide.call('ritual_ZN11DomDateTime14setElementYearEi', a)

  @overload(int)
  def setElementMonth(self, a: int) -> None:
    """
    Calls Qt's 'void DomDateTime::setElementMonth(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#setElementMonth

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomDateTime::setElementMonth(int a)
    self.uglySide.call('ritual_ZN11DomDateTime15setElementMonthEi', a)

  @overload(int)
  def setElementDay(self, a: int) -> None:
    """
    Calls Qt's 'void DomDateTime::setElementDay(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#setElementDay

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomDateTime::setElementDay(int a)
    self.uglySide.call('ritual_ZN11DomDateTime13setElementDayEi', a)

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
    Notes what was given, for Qt's 'DomDateTime::DomDateTime()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#DomDateTime
    """
    #  DomDateTime::DomDateTime()
    self._noteCreation(DomDateTime, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN11DomDateTimeC1Ev',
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

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomDateTime::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomDateTime::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN11DomDateTime4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomDateTime::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomDateTime::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK11DomDateTime5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearElementHour(self) -> None:
    """
    Calls Qt's 'void DomDateTime::clearElementHour()'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#clearElementHour
    """
    #  void DomDateTime::clearElementHour()
    self.uglySide.call('ritual_ZN11DomDateTime16clearElementHourEv')

  def clearElementMinute(self) -> None:
    """
    Calls Qt's 'void DomDateTime::clearElementMinute()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domdatetime.html#clearElementMinute
    """
    #  void DomDateTime::clearElementMinute()
    self.uglySide.call('ritual_ZN11DomDateTime18clearElementMinuteEv')

  def clearElementSecond(self) -> None:
    """
    Calls Qt's 'void DomDateTime::clearElementSecond()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domdatetime.html#clearElementSecond
    """
    #  void DomDateTime::clearElementSecond()
    self.uglySide.call('ritual_ZN11DomDateTime18clearElementSecondEv')

  def clearElementYear(self) -> None:
    """
    Calls Qt's 'void DomDateTime::clearElementYear()'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#clearElementYear
    """
    #  void DomDateTime::clearElementYear()
    self.uglySide.call('ritual_ZN11DomDateTime16clearElementYearEv')

  def clearElementMonth(self) -> None:
    """
    Calls Qt's 'void DomDateTime::clearElementMonth()'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#clearElementMonth
    """
    #  void DomDateTime::clearElementMonth()
    self.uglySide.call('ritual_ZN11DomDateTime17clearElementMonthEv')

  def clearElementDay(self) -> None:
    """
    Calls Qt's 'void DomDateTime::clearElementDay()'.

    Qt's own words: https://doc.qt.io/qt-6/domdatetime.html#clearElementDay
    """
    #  void DomDateTime::clearElementDay()
    self.uglySide.call('ritual_ZN11DomDateTime15clearElementDayEv')
