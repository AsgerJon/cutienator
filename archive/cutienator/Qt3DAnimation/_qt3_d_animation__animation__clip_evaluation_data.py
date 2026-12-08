"""
Qt3DAnimation::Animation::ClipEvaluationData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::ClipEvaluationData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ClipEvaluationData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::ClipEvaluationData: a plain
  Python object standing in front of one C++
  Qt3DAnimation::Animation::ClipEvaluationData.

  C++ hands a Qt3DAnimation::Animation::ClipEvaluationData around as a copy,
  so every C++ Qt3DAnimation::Animation::ClipEvaluationData behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::Animation::ClipEvaluationData yet. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's Qt3DAnimation::Animation::ClipEvaluationData that Python can read are
  attributes, 4 in all: 'currentLoop', 'normalizedLocalTime', 'localTime',
  'isFinalFrame'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DAnimation::Animation::ClipEvaluationData::~ClipEvaluationData()':
    the destructor: Python removes its C++
    Qt3DAnimation::Animation::ClipEvaluationData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::ClipEvaluationData is created at the
    first use, not by 'Qt3DAnimation::Animation::ClipEvaluationData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::ClipEvaluationData back
    gives a copy the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::ClipEvaluationData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::ClipEvaluationData'

  #  Qt's '~Qt3DAnimation::Animation::ClipEvaluationData()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DAnimation::Animation::ClipEvaluationData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation9Animation18ClipEvaluationDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::ClipEvaluationData,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  currentLoop = Field()
  normalizedLocalTime = Field()
  localTime = Field()
  isFinalFrame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentLoop.GET
  def _getCurrentLoop(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::Animation::ClipEvaluationData::currentLoop'.
    """
    #  reads the data member int
    #      Qt3DAnimation::Animation::ClipEvaluationData::currentLoop
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation18ClipEvaluationData11currentL'
        'oop',
    )

  @normalizedLocalTime.GET
  def _getNormalizedLocalTime(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::Animation::ClipEvaluationData::normalizedLocalTime'.
    """
    #  reads the data member float
    #      Qt3DAnimation::Animation::ClipEvaluationData::normalizedLocalTime
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation18ClipEvaluationData19normaliz'
        'edLocalTime',
    )

  @localTime.GET
  def _getLocalTime(self) -> float:
    """
    Reads Qt's data member 'double
    Qt3DAnimation::Animation::ClipEvaluationData::localTime'.
    """
    #  reads the data member double
    #      Qt3DAnimation::Animation::ClipEvaluationData::localTime
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation18ClipEvaluationData9localTime',
    )

  @isFinalFrame.GET
  def _getIsFinalFrame(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DAnimation::Animation::ClipEvaluationData::isFinalFrame'.
    """
    #  reads the data member bool
    #      Qt3DAnimation::Animation::ClipEvaluationData::isFinalFrame
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation18ClipEvaluationData12isFinalF'
        'rame',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentLoop.SET
  def _setCurrentLoop(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::ClipEvaluationData::currentLoop'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentLoop', value, int)
    #  writes the data member int
    #      Qt3DAnimation::Animation::ClipEvaluationData::currentLoop
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation18ClipEvaluationData11currentL'
        'oop',
        value,
    )

  @normalizedLocalTime.SET
  def _setNormalizedLocalTime(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::Animation::ClipEvaluationData::normalizedLocalTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('normalizedLocalTime', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::Animation::ClipEvaluationData::normalizedLocalTime
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation18ClipEvaluationData19normaliz'
        'edLocalTime',
        value,
    )

  @localTime.SET
  def _setLocalTime(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    Qt3DAnimation::Animation::ClipEvaluationData::localTime'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('localTime', value, int, float)
    #  writes the data member double
    #      Qt3DAnimation::Animation::ClipEvaluationData::localTime
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation18ClipEvaluationData9localTime',
        value,
    )

  @isFinalFrame.SET
  def _setIsFinalFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DAnimation::Animation::ClipEvaluationData::isFinalFrame'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isFinalFrame', value, bool)
    #  writes the data member bool
    #      Qt3DAnimation::Animation::ClipEvaluationData::isFinalFrame
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation18ClipEvaluationData12isFinalF'
        'rame',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ClipEvaluationData:
    """
    Gives a new Qt3DAnimation::Animation::ClipEvaluationData made by Qt's
    copy constructor: a C++ Qt3DAnimation::Animation::ClipEvaluationData of
    its own, which Python owns, holding what this one holds.
    """
    return ClipEvaluationData(self)

  def __deepcopy__(self, memo: dict) -> ClipEvaluationData:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::ClipEvaluationData whole."""
    return ClipEvaluationData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ClipEvaluationData::ClipEvaluationData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipevaluationdata.html
    """
    #  Qt3DAnimation::Animation::ClipEvaluationData::ClipEvaluationData()
    self._noteCreation(ClipEvaluationData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation18ClipEvaluationDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ClipEvaluationData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ClipEvaluationData::ClipEvaluationData(const
    Qt3DAnimation::Animation::ClipEvaluationData &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipevaluationdata.html

    Parameters
    ----------

    other : ClipEvaluationData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::ClipEvaluationData, which stays Python's own.
    """
    #  Qt3DAnimation::Animation::ClipEvaluationData::ClipEvaluationData(const
    #      Qt3DAnimation::Animation::ClipEvaluationData &other)
    self._noteCreation(ClipEvaluationData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation18ClipEvaluationDataC1ERKS1_',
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
