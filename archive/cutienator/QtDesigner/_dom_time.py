"""
DomTime binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomTime to be private: it declares the class in a header it calls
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


class DomTime(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomTime: a plain Python object standing in front of
  one C++ DomTime.

  What exists
  -----------

  Every function of Qt's DomTime that has a ritual and that Python can call
  so far, 14 names in all: 'read', 'write', 'elementHour', 'setElementHour',
  'hasElementHour', 'clearElementHour', 'elementMinute', 'setElementMinute',
  'hasElementMinute', 'clearElementMinute', 'elementSecond',
  'setElementSecond', 'hasElementSecond', 'clearElementSecond'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  DomTime that Python can read are attributes, 4 in all: 'm_children',
  'm_hour', 'm_minute', 'm_second'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomTime::~DomTime()': the destructor: Python never removes a C++
    DomTime.

  What has no ritual
  ------------------

  4 of the 20 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomTime is created at the first use, not by 'DomTime(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomTime.
  """

  #  The enums Qt writes inside DomTime, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomTime::Child' of Qt, with the 3 names Qt gives in it."""

    Hour = Kee[int](1)
    Minute = Kee[int](2)
    Second = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomTime'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomTime, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_hour = Field()
  m_minute = Field()
  m_second = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomTime::m_children'.
    """
    #  reads the data member uint DomTime::m_children
    return self.uglySide.call('ritual_get_7DomTime10m_children')

  @m_hour.GET
  def _getM_hour(self) -> int:
    """
    Reads Qt's data member 'int DomTime::m_hour'.
    """
    #  reads the data member int DomTime::m_hour
    return self.uglySide.call('ritual_get_7DomTime6m_hour')

  @m_minute.GET
  def _getM_minute(self) -> int:
    """
    Reads Qt's data member 'int DomTime::m_minute'.
    """
    #  reads the data member int DomTime::m_minute
    return self.uglySide.call('ritual_get_7DomTime8m_minute')

  @m_second.GET
  def _getM_second(self) -> int:
    """
    Reads Qt's data member 'int DomTime::m_second'.
    """
    #  reads the data member int DomTime::m_second
    return self.uglySide.call('ritual_get_7DomTime8m_second')

  def elementHour(self) -> int:
    """
    Calls Qt's 'int DomTime::elementHour() const'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#elementHour
    """
    #  int DomTime::elementHour() const
    return self.uglySide.call('ritual_ZNK7DomTime11elementHourEv')

  def hasElementHour(self) -> bool:
    """
    Calls Qt's 'bool DomTime::hasElementHour() const'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#hasElementHour
    """
    #  bool DomTime::hasElementHour() const
    return self.uglySide.call('ritual_ZNK7DomTime14hasElementHourEv')

  def elementMinute(self) -> int:
    """
    Calls Qt's 'int DomTime::elementMinute() const'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#elementMinute
    """
    #  int DomTime::elementMinute() const
    return self.uglySide.call('ritual_ZNK7DomTime13elementMinuteEv')

  def hasElementMinute(self) -> bool:
    """
    Calls Qt's 'bool DomTime::hasElementMinute() const'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#hasElementMinute
    """
    #  bool DomTime::hasElementMinute() const
    return self.uglySide.call('ritual_ZNK7DomTime16hasElementMinuteEv')

  def elementSecond(self) -> int:
    """
    Calls Qt's 'int DomTime::elementSecond() const'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#elementSecond
    """
    #  int DomTime::elementSecond() const
    return self.uglySide.call('ritual_ZNK7DomTime13elementSecondEv')

  def hasElementSecond(self) -> bool:
    """
    Calls Qt's 'bool DomTime::hasElementSecond() const'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#hasElementSecond
    """
    #  bool DomTime::hasElementSecond() const
    return self.uglySide.call('ritual_ZNK7DomTime16hasElementSecondEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomTime::m_children'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomTime::m_children
    self.uglySide.call('ritual_set_7DomTime10m_children', value)

  @m_hour.SET
  def _setM_hour(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomTime::m_hour'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_hour', value, int)
    #  writes the data member int DomTime::m_hour
    self.uglySide.call('ritual_set_7DomTime6m_hour', value)

  @m_minute.SET
  def _setM_minute(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomTime::m_minute'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minute', value, int)
    #  writes the data member int DomTime::m_minute
    self.uglySide.call('ritual_set_7DomTime8m_minute', value)

  @m_second.SET
  def _setM_second(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomTime::m_second'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_second', value, int)
    #  writes the data member int DomTime::m_second
    self.uglySide.call('ritual_set_7DomTime8m_second', value)

  @overload(int)
  def setElementHour(self, a: int) -> None:
    """
    Calls Qt's 'void DomTime::setElementHour(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#setElementHour

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomTime::setElementHour(int a)
    self.uglySide.call('ritual_ZN7DomTime14setElementHourEi', a)

  @overload(int)
  def setElementMinute(self, a: int) -> None:
    """
    Calls Qt's 'void DomTime::setElementMinute(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#setElementMinute

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomTime::setElementMinute(int a)
    self.uglySide.call('ritual_ZN7DomTime16setElementMinuteEi', a)

  @overload(int)
  def setElementSecond(self, a: int) -> None:
    """
    Calls Qt's 'void DomTime::setElementSecond(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#setElementSecond

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomTime::setElementSecond(int a)
    self.uglySide.call('ritual_ZN7DomTime16setElementSecondEi', a)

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
    Notes what was given, for Qt's 'DomTime::DomTime()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#DomTime
    """
    #  DomTime::DomTime()
    self._noteCreation(DomTime, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN7DomTimeC1Ev',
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
    Calls Qt's 'void DomTime::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomTime::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN7DomTime4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomTime::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomTime::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK7DomTime5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearElementHour(self) -> None:
    """
    Calls Qt's 'void DomTime::clearElementHour()'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#clearElementHour
    """
    #  void DomTime::clearElementHour()
    self.uglySide.call('ritual_ZN7DomTime16clearElementHourEv')

  def clearElementMinute(self) -> None:
    """
    Calls Qt's 'void DomTime::clearElementMinute()'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#clearElementMinute
    """
    #  void DomTime::clearElementMinute()
    self.uglySide.call('ritual_ZN7DomTime18clearElementMinuteEv')

  def clearElementSecond(self) -> None:
    """
    Calls Qt's 'void DomTime::clearElementSecond()'.

    Qt's own words: https://doc.qt.io/qt-6/domtime.html#clearElementSecond
    """
    #  void DomTime::clearElementSecond()
    self.uglySide.call('ritual_ZN7DomTime18clearElementSecondEv')
