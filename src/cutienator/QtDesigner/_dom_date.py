"""
DomDate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomDate to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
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


class DomDate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomDate: a plain Python object standing in front of
  one C++ DomDate.

  What exists
  -----------

  Every function of Qt's DomDate that has a ritual and that Python can call
  so far, 14 names in all: 'read', 'write', 'elementYear', 'setElementYear',
  'hasElementYear', 'clearElementYear', 'elementMonth', 'setElementMonth',
  'hasElementMonth', 'clearElementMonth', 'elementDay', 'setElementDay',
  'hasElementDay', 'clearElementDay'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's DomDate that Python can read are
  attributes, 4 in all: 'm_children', 'm_year', 'm_month', 'm_day'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomDate::~DomDate()': the destructor: Python never removes a C++
    DomDate.

  What has no ritual
  ------------------

  4 of the 20 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomDate is created at the first use, not by 'DomDate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomDate.
  """

  #  The enums Qt writes inside DomDate, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomDate::Child' of Qt, with the 3 names Qt gives in it."""

    Year = Kee[int](1)
    Month = Kee[int](2)
    Day = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomDate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomDate, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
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
    Reads Qt's data member 'uint DomDate::m_children'.
    """
    #  reads the data member uint DomDate::m_children
    return self.uglySide.call('ritual_get_7DomDate10m_children')

  @m_year.GET
  def _getM_year(self) -> int:
    """
    Reads Qt's data member 'int DomDate::m_year'.
    """
    #  reads the data member int DomDate::m_year
    return self.uglySide.call('ritual_get_7DomDate6m_year')

  @m_month.GET
  def _getM_month(self) -> int:
    """
    Reads Qt's data member 'int DomDate::m_month'.
    """
    #  reads the data member int DomDate::m_month
    return self.uglySide.call('ritual_get_7DomDate7m_month')

  @m_day.GET
  def _getM_day(self) -> int:
    """
    Reads Qt's data member 'int DomDate::m_day'.
    """
    #  reads the data member int DomDate::m_day
    return self.uglySide.call('ritual_get_7DomDate5m_day')

  def elementYear(self) -> int:
    """
    Calls Qt's 'int DomDate::elementYear() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#elementYear
    """
    #  int DomDate::elementYear() const
    return self.uglySide.call('ritual_ZNK7DomDate11elementYearEv')

  def hasElementYear(self) -> bool:
    """
    Calls Qt's 'bool DomDate::hasElementYear() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#hasElementYear
    """
    #  bool DomDate::hasElementYear() const
    return self.uglySide.call('ritual_ZNK7DomDate14hasElementYearEv')

  def elementMonth(self) -> int:
    """
    Calls Qt's 'int DomDate::elementMonth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#elementMonth
    """
    #  int DomDate::elementMonth() const
    return self.uglySide.call('ritual_ZNK7DomDate12elementMonthEv')

  def hasElementMonth(self) -> bool:
    """
    Calls Qt's 'bool DomDate::hasElementMonth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#hasElementMonth
    """
    #  bool DomDate::hasElementMonth() const
    return self.uglySide.call('ritual_ZNK7DomDate15hasElementMonthEv')

  def elementDay(self) -> int:
    """
    Calls Qt's 'int DomDate::elementDay() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#elementDay
    """
    #  int DomDate::elementDay() const
    return self.uglySide.call('ritual_ZNK7DomDate10elementDayEv')

  def hasElementDay(self) -> bool:
    """
    Calls Qt's 'bool DomDate::hasElementDay() const'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#hasElementDay
    """
    #  bool DomDate::hasElementDay() const
    return self.uglySide.call('ritual_ZNK7DomDate13hasElementDayEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomDate::m_children'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomDate::m_children
    self.uglySide.call('ritual_set_7DomDate10m_children', value)

  @m_year.SET
  def _setM_year(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomDate::m_year'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_year', value, int)
    #  writes the data member int DomDate::m_year
    self.uglySide.call('ritual_set_7DomDate6m_year', value)

  @m_month.SET
  def _setM_month(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomDate::m_month'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_month', value, int)
    #  writes the data member int DomDate::m_month
    self.uglySide.call('ritual_set_7DomDate7m_month', value)

  @m_day.SET
  def _setM_day(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomDate::m_day'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_day', value, int)
    #  writes the data member int DomDate::m_day
    self.uglySide.call('ritual_set_7DomDate5m_day', value)

  @overload(int)
  def setElementYear(self, a: int) -> None:
    """
    Calls Qt's 'void DomDate::setElementYear(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#setElementYear

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomDate::setElementYear(int a)
    self.uglySide.call('ritual_ZN7DomDate14setElementYearEi', a)

  @overload(int)
  def setElementMonth(self, a: int) -> None:
    """
    Calls Qt's 'void DomDate::setElementMonth(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#setElementMonth

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomDate::setElementMonth(int a)
    self.uglySide.call('ritual_ZN7DomDate15setElementMonthEi', a)

  @overload(int)
  def setElementDay(self, a: int) -> None:
    """
    Calls Qt's 'void DomDate::setElementDay(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#setElementDay

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomDate::setElementDay(int a)
    self.uglySide.call('ritual_ZN7DomDate13setElementDayEi', a)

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
    Notes what was given, for Qt's 'DomDate::DomDate()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#DomDate
    """
    #  DomDate::DomDate()
    self._noteCreation(DomDate, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN7DomDateC1Ev',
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
    Calls Qt's 'void DomDate::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomDate::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN7DomDate4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomDate::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomDate::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK7DomDate5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearElementYear(self) -> None:
    """
    Calls Qt's 'void DomDate::clearElementYear()'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#clearElementYear
    """
    #  void DomDate::clearElementYear()
    self.uglySide.call('ritual_ZN7DomDate16clearElementYearEv')

  def clearElementMonth(self) -> None:
    """
    Calls Qt's 'void DomDate::clearElementMonth()'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#clearElementMonth
    """
    #  void DomDate::clearElementMonth()
    self.uglySide.call('ritual_ZN7DomDate17clearElementMonthEv')

  def clearElementDay(self) -> None:
    """
    Calls Qt's 'void DomDate::clearElementDay()'.

    Qt's own words: https://doc.qt.io/qt-6/domdate.html#clearElementDay
    """
    #  void DomDate::clearElementDay()
    self.uglySide.call('ritual_ZN7DomDate15clearElementDayEv')
