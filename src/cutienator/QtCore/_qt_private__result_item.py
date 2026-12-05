"""
QtPrivate::ResultItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qresultstore.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class ResultItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::ResultItem: a plain Python object standing
  in front of one C++ QtPrivate::ResultItem.

  C++ hands a QtPrivate::ResultItem around as a copy, so every C++
  QtPrivate::ResultItem behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::ResultItem that has a ritual and that
  Python can call so far, 3 names in all: 'isValid', 'isVector', 'count'. It
  can be made from Python, in 4 ways; see '__init__'. The data members of
  Qt's QtPrivate::ResultItem that Python can read are attributes, 2 in all:
  'm_count', 'result'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::ResultItem::~ResultItem()': the destructor: Python
    removes its C++ QtPrivate::ResultItem by it, and has no other use for it.
  - Qt's 'writes the data member const void * QtPrivate::ResultItem::result':
    a data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtPrivate::ResultItem is created at the first use, not by
    'QtPrivate::ResultItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::ResultItem back gives a copy the ritual
    made for Python, in a new cute QtPrivate::ResultItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::ResultItem'

  #  Qt's '~QtPrivate::ResultItem()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::ResultItem behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate10ResultItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::ResultItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_count = Field()
  result = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'int QtPrivate::ResultItem::m_count'.
    """
    #  reads the data member int QtPrivate::ResultItem::m_count
    return self.uglySide.call('ritual_get_9QtPrivate10ResultItem7m_count')

  @result.GET
  def _getResult(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void * QtPrivate::ResultItem::result'.
    """
    #  reads the data member const void * QtPrivate::ResultItem::result
    return self.uglySide.call('ritual_get_9QtPrivate10ResultItem6result')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ResultItem::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-resultitem.html#isValid
    """
    #  bool QtPrivate::ResultItem::isValid() const
    return self.uglySide.call('ritual_ZNK9QtPrivate10ResultItem7isValidEv')

  def isVector(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ResultItem::isVector() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-resultitem.html#isVector
    """
    #  bool QtPrivate::ResultItem::isVector() const
    return self.uglySide.call('ritual_ZNK9QtPrivate10ResultItem8isVectorEv')

  def count(self) -> int:
    """
    Calls Qt's 'int QtPrivate::ResultItem::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-resultitem.html#count
    """
    #  int QtPrivate::ResultItem::count() const
    return self.uglySide.call('ritual_ZNK9QtPrivate10ResultItem5countEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtPrivate::ResultItem::m_count'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member int QtPrivate::ResultItem::m_count
    self.uglySide.call('ritual_set_9QtPrivate10ResultItem7m_count', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ResultItem:
    """
    Gives a new QtPrivate::ResultItem made by Qt's copy constructor: a C++
    QtPrivate::ResultItem of its own, which Python owns, holding what this
    one holds.
    """
    return ResultItem(self)

  def __deepcopy__(self, memo: dict) -> ResultItem:
    """As '__copy__': C++ copies a QtPrivate::ResultItem whole."""
    return ResultItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::ResultItem::ResultItem()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultitem.html#ResultItem
    """
    #  QtPrivate::ResultItem::ResultItem()
    self._noteCreation(ResultItem, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate10ResultItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ResultItem) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::ResultItem::ResultItem(const
    QtPrivate::ResultItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultitem.html#ResultItem

    Parameters
    ----------

    other : ResultItem
      Passed on as a value: Qt reads the C++ QtPrivate::ResultItem, which
      stays Python's own.
    """
    #  QtPrivate::ResultItem::ResultItem(const QtPrivate::ResultItem &other)
    self._noteCreation(ResultItem, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate10ResultItemC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(object, int)
  def __init__(self, _result: object, _count: int) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::ResultItem::ResultItem(const
    void *_result, int _count)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultitem.html#ResultItem

    Parameters
    ----------

    _result : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    _count : int
      Passed on as it is.
    """
    #  QtPrivate::ResultItem::ResultItem(const void *_result, int _count)
    _result = self._memoryOf(_result, None, False)
    self._noteCreation(ResultItem, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate10ResultItemC1EPKvi',
        _result[0], _count,
    ))

  @overload(object)
  def __init__(self, _result: object) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::ResultItem::ResultItem(const
    void *_result)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultitem.html#ResultItem

    Parameters
    ----------

    _result : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  QtPrivate::ResultItem::ResultItem(const void *_result)
    _result = self._memoryOf(_result, None, False)
    self._noteCreation(ResultItem, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate10ResultItemC1EPKv', _result[0],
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
