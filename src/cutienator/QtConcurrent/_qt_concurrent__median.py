"""
QtConcurrent::Median binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtConcurrent/qtconcurrentmedian.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class Median(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtConcurrent::Median: a plain Python object standing
  in front of one C++ QtConcurrent::Median.

  C++ hands a QtConcurrent::Median around as a copy, so every C++
  QtConcurrent::Median behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtConcurrent::Median that has a ritual and that
  Python can call so far, 4 names in all: 'reset', 'addValue',
  'isMedianValid', 'median'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QtConcurrent::Median that Python can
  read are attributes, 4 in all: 'currentMedian', 'currentIndex', 'valid',
  'dirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtConcurrent::Median::~Median()': the destructor: Python removes
    its C++ QtConcurrent::Median by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtConcurrent::Median is created at the first use, not by
    'QtConcurrent::Median(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtConcurrent::Median back gives a copy the ritual
    made for Python, in a new cute QtConcurrent::Median.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtConcurrent::Median'

  #  Qt's '~QtConcurrent::Median()'. Naming it makes this a value class:
  #  Python owns every C++ QtConcurrent::Median behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QtConcurrent6MedianD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtConcurrent::Median, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  currentMedian = Field()
  currentIndex = Field()
  valid = Field()
  dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentMedian.GET
  def _getCurrentMedian(self) -> float:
    """
    Reads Qt's data member 'double QtConcurrent::Median::currentMedian'.
    """
    #  reads the data member double QtConcurrent::Median::currentMedian
    return self.uglySide.call(
        'ritual_get_12QtConcurrent6Median13currentMedian',
    )

  @currentIndex.GET
  def _getCurrentIndex(self) -> int:
    """
    Reads Qt's data member 'int QtConcurrent::Median::currentIndex'.
    """
    #  reads the data member int QtConcurrent::Median::currentIndex
    return self.uglySide.call(
        'ritual_get_12QtConcurrent6Median12currentIndex',
    )

  @valid.GET
  def _getValid(self) -> bool:
    """
    Reads Qt's data member 'bool QtConcurrent::Median::valid'.
    """
    #  reads the data member bool QtConcurrent::Median::valid
    return self.uglySide.call('ritual_get_12QtConcurrent6Median5valid')

  @dirty.GET
  def _getDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QtConcurrent::Median::dirty'.
    """
    #  reads the data member bool QtConcurrent::Median::dirty
    return self.uglySide.call('ritual_get_12QtConcurrent6Median5dirty')

  def isMedianValid(self) -> bool:
    """
    Calls Qt's 'bool QtConcurrent::Median::isMedianValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-median.html#isMedianValid
    """
    #  bool QtConcurrent::Median::isMedianValid() const
    return self.uglySide.call(
        'ritual_ZNK12QtConcurrent6Median13isMedianValidEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentMedian.SET
  def _setCurrentMedian(self, value: float) -> None:
    """
    Writes Qt's data member 'double QtConcurrent::Median::currentMedian'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('currentMedian', value, int, float)
    #  writes the data member double QtConcurrent::Median::currentMedian
    self.uglySide.call(
        'ritual_set_12QtConcurrent6Median13currentMedian', value,
    )

  @currentIndex.SET
  def _setCurrentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtConcurrent::Median::currentIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentIndex', value, int)
    #  writes the data member int QtConcurrent::Median::currentIndex
    self.uglySide.call(
        'ritual_set_12QtConcurrent6Median12currentIndex', value,
    )

  @valid.SET
  def _setValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtConcurrent::Median::valid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('valid', value, bool)
    #  writes the data member bool QtConcurrent::Median::valid
    self.uglySide.call('ritual_set_12QtConcurrent6Median5valid', value)

  @dirty.SET
  def _setDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtConcurrent::Median::dirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dirty', value, bool)
    #  writes the data member bool QtConcurrent::Median::dirty
    self.uglySide.call('ritual_set_12QtConcurrent6Median5dirty', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Median:
    """
    Gives a new QtConcurrent::Median made by Qt's copy constructor: a C++
    QtConcurrent::Median of its own, which Python owns, holding what this one
    holds.
    """
    return Median(self)

  def __deepcopy__(self, memo: dict) -> Median:
    """As '__copy__': C++ copies a QtConcurrent::Median whole."""
    return Median(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtConcurrent::Median::Median()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtconcurrent-median.html#Median
    """
    #  QtConcurrent::Median::Median()
    self._noteCreation(Median, lambda: Rituals.callFrom(
        'QtConcurrent', 'ritual_ZN12QtConcurrent6MedianC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Median) -> None:
    """
    Notes what was given, for Qt's 'QtConcurrent::Median::Median(const
    QtConcurrent::Median &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtconcurrent-median.html#Median

    Parameters
    ----------

    other : Median
      Passed on as a value: Qt reads the C++ QtConcurrent::Median, which
      stays Python's own.
    """
    #  QtConcurrent::Median::Median(const QtConcurrent::Median &other)
    self._noteCreation(Median, lambda: Rituals.callFrom(
        'QtConcurrent', 'ritual_ZN12QtConcurrent6MedianC1ERKS0_',
        self._valueOf(other),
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QtConcurrent::Median::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qtconcurrent-median.html#reset
    """
    #  void QtConcurrent::Median::reset()
    self.uglySide.call('ritual_ZN12QtConcurrent6Median5resetEv')

  @overload(float)
  def addValue(self, value: float) -> None:
    """
    Calls Qt's 'void QtConcurrent::Median::addValue(double value)'.

    Qt's own words: https://doc.qt.io/qt-6/qtconcurrent-median.html#addValue

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QtConcurrent::Median::addValue(double value)
    self.uglySide.call('ritual_ZN12QtConcurrent6Median8addValueEd', value)

  def median(self) -> float:
    """
    Calls Qt's 'double QtConcurrent::Median::median()'.

    Qt's own words: https://doc.qt.io/qt-6/qtconcurrent-median.html#median
    """
    #  double QtConcurrent::Median::median()
    return self.uglySide.call('ritual_ZN12QtConcurrent6Median6medianEv')
