"""
QtConcurrent::Median binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtConcurrent/qtconcurrentmedian.h, Qt 6.12.0. Changes made here are lost,
#  save 'Size', written by hand on 2026-12-13 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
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
  '__init__'.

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

  #  The enum Qt writes inside QtConcurrent::Median without a name of its
  #  own, with 'BufferSize = 7'. The name 'Size' is cutienator's, not Qt's.
  #  C++ has no name for this enum: its name is a name of
  #  QtConcurrent::Median alone, 'QtConcurrent::Median::BufferSize'. PySide6
  #  has no class for it either: where it has such a name at all, as
  #  'QGraphicsItem.UserType', it is a plain number. Here a name of an enum
  #  is never a plain number, so the enum has a class as every other, and a
  #  class needs a name (decided 2026-12-13). 'Size' says what the number is:
  #  how many values the median is taken of. As for every enum,
  #  'Median.BufferSize' is 'Median.Size.BufferSize', the very same member;
  #  Qt's documentation and C++ write only the first. The class statement
  #  says 'invented=True', and 'Median.Size.isInvented()' gives True; see
  #  ShortNameMeta. Written by hand on 2026-12-13; see
  #  bin/dev_tooling/by_hand.txt.
  class Size(CuteNum, invented=True):
    """
    The enum Qt writes in QtConcurrent::Median without a name, with the one
    name Qt gives in it. The name 'Size' is cutienator's own, not Qt's, and
    no documentation of Qt has it; the comment over this class says why. As
    for every enum, 'Median.BufferSize' is 'Median.Size.BufferSize', the very
    same member.
    """

    BufferSize = Kee[int](7)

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

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Calls Qt's 'QtConcurrent::Median::Median(const QtConcurrent::Median
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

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
    self._getUglySide()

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
