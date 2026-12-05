"""
Qt3DInput::Input::MovingAverage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/movingaverage_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::Input::MovingAverage to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class MovingAverage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::Input::MovingAverage: a plain Python
  object standing in front of one C++ Qt3DInput::Input::MovingAverage.

  C++ hands a Qt3DInput::Input::MovingAverage around as a copy, so every C++
  Qt3DInput::Input::MovingAverage behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::MovingAverage that has a ritual
  and that Python can call so far, 2 names in all: 'addSample', 'average'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's Qt3DInput::Input::MovingAverage that Python can read are attributes, 4
  in all: 'm_maxSampleCount', 'm_sampleCount', 'm_currentSample', 'm_total';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::Input::MovingAverage::~MovingAverage()': the destructor:
    Python removes its C++ Qt3DInput::Input::MovingAverage by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::MovingAverage is created at the first use, not
    by 'Qt3DInput::Input::MovingAverage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::Input::MovingAverage back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::Input::MovingAverage.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::MovingAverage'

  #  What C++ makes a Qt3DInput::Input::MovingAverage of, unasked, where a
  #  Qt3DInput::Input::MovingAverage is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a Qt3DInput::Input::MovingAverage is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~Qt3DInput::Input::MovingAverage()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::Input::MovingAverage behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput5Input13MovingAverageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::MovingAverage, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_maxSampleCount = Field()
  m_sampleCount = Field()
  m_currentSample = Field()
  m_total = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_maxSampleCount.GET
  def _getM_maxSampleCount(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    Qt3DInput::Input::MovingAverage::m_maxSampleCount'.
    """
    #  reads the data member unsigned int
    #      Qt3DInput::Input::MovingAverage::m_maxSampleCount
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input13MovingAverage16m_maxSampleCount',
    )

  @m_sampleCount.GET
  def _getM_sampleCount(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    Qt3DInput::Input::MovingAverage::m_sampleCount'.
    """
    #  reads the data member unsigned int
    #      Qt3DInput::Input::MovingAverage::m_sampleCount
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input13MovingAverage13m_sampleCount',
    )

  @m_currentSample.GET
  def _getM_currentSample(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    Qt3DInput::Input::MovingAverage::m_currentSample'.
    """
    #  reads the data member unsigned int
    #      Qt3DInput::Input::MovingAverage::m_currentSample
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input13MovingAverage15m_currentSample',
    )

  @m_total.GET
  def _getM_total(self) -> float:
    """
    Reads Qt's data member 'float Qt3DInput::Input::MovingAverage::m_total'.
    """
    #  reads the data member float Qt3DInput::Input::MovingAverage::m_total
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input13MovingAverage7m_total',
    )

  def average(self) -> float:
    """
    Calls Qt's 'float Qt3DInput::Input::MovingAverage::average() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-movingaverage.html#average
    """
    #  float Qt3DInput::Input::MovingAverage::average() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input13MovingAverage7averageEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_maxSampleCount.SET
  def _setM_maxSampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    Qt3DInput::Input::MovingAverage::m_maxSampleCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxSampleCount', value, int)
    #  writes the data member unsigned int
    #      Qt3DInput::Input::MovingAverage::m_maxSampleCount
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input13MovingAverage16m_maxSampleCount',
        value,
    )

  @m_sampleCount.SET
  def _setM_sampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    Qt3DInput::Input::MovingAverage::m_sampleCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sampleCount', value, int)
    #  writes the data member unsigned int
    #      Qt3DInput::Input::MovingAverage::m_sampleCount
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input13MovingAverage13m_sampleCount', value,
    )

  @m_currentSample.SET
  def _setM_currentSample(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    Qt3DInput::Input::MovingAverage::m_currentSample'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentSample', value, int)
    #  writes the data member unsigned int
    #      Qt3DInput::Input::MovingAverage::m_currentSample
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input13MovingAverage15m_currentSample', value,
    )

  @m_total.SET
  def _setM_total(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DInput::Input::MovingAverage::m_total'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_total', value, int, float)
    #  writes the data member float Qt3DInput::Input::MovingAverage::m_total
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input13MovingAverage7m_total', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MovingAverage:
    """
    Gives a new Qt3DInput::Input::MovingAverage made by Qt's copy
    constructor: a C++ Qt3DInput::Input::MovingAverage of its own, which
    Python owns, holding what this one holds.
    """
    return MovingAverage(self)

  def __deepcopy__(self, memo: dict) -> MovingAverage:
    """As '__copy__': C++ copies a Qt3DInput::Input::MovingAverage whole."""
    return MovingAverage(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  def __init__(self, samples: int = 3) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::Input::MovingAverage::MovingAverage(unsigned int samples)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-movingaverage.html#MovingAverage

    Parameters
    ----------

    samples : int
      Passed on as it is. May be left out, as in Qt: it is then 3.
    """
    #  Qt3DInput::Input::MovingAverage::MovingAverage(unsigned int samples)
    self._noteCreation(MovingAverage, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput5Input13MovingAverageC1Ej', samples,
    ))

  @overload(THIS)
  def __init__(self, other: MovingAverage) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::Input::MovingAverage::MovingAverage(const
    Qt3DInput::Input::MovingAverage &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-movingaverage.html#MovingAverage

    Parameters
    ----------

    other : MovingAverage
      Passed on as a value: Qt reads the C++ Qt3DInput::Input::MovingAverage,
      which stays Python's own.
    """
    #  Qt3DInput::Input::MovingAverage::MovingAverage(const
    #      Qt3DInput::Input::MovingAverage &other)
    self._noteCreation(MovingAverage, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput5Input13MovingAverageC1ERKS1_',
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

  @overload(float)
  def addSample(self, sample: float) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::MovingAverage::addSample(float
    sample)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-movingaverage.html#addSample

    Parameters
    ----------

    sample : float
      Passed on as it is.
    """
    #  void Qt3DInput::Input::MovingAverage::addSample(float sample)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input13MovingAverage9addSampleEf', sample,
    )
