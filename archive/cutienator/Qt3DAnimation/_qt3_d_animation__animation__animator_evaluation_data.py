"""
Qt3DAnimation::Animation::AnimatorEvaluationData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::AnimatorEvaluationData to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class AnimatorEvaluationData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::AnimatorEvaluationData: a
  plain Python object standing in front of one C++
  Qt3DAnimation::Animation::AnimatorEvaluationData.

  C++ hands a Qt3DAnimation::Animation::AnimatorEvaluationData around as a
  copy, so every C++ Qt3DAnimation::Animation::AnimatorEvaluationData behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::Animation::AnimatorEvaluationData yet.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's Qt3DAnimation::Animation::AnimatorEvaluationData that Python can read
  are attributes, 6 in all: 'elapsedTime', 'currentTime', 'loopCount',
  'currentLoop', 'playbackRate', 'normalizedLocalTime'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::Animation::AnimatorEvaluationData::
    ~AnimatorEvaluationData()': the destructor: Python removes its C++
    Qt3DAnimation::Animation::AnimatorEvaluationData by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::AnimatorEvaluationData is created at
    the first use, not by
    'Qt3DAnimation::Animation::AnimatorEvaluationData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::AnimatorEvaluationData back
    gives a copy the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::AnimatorEvaluationData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::AnimatorEvaluationData'

  #  Qt's '~Qt3DAnimation::Animation::AnimatorEvaluationData()'. Naming it
  #  makes this a value class: Python owns every C++
  #  Qt3DAnimation::Animation::AnimatorEvaluationData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation9Animation22AnimatorEvaluationDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DAnimation::Animation::AnimatorEvaluationData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  elapsedTime = Field()
  currentTime = Field()
  loopCount = Field()
  currentLoop = Field()
  playbackRate = Field()
  normalizedLocalTime = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elapsedTime.GET
  def _getElapsedTime(self) -> float:
    """
    Reads Qt's data member 'double
    Qt3DAnimation::Animation::AnimatorEvaluationData::elapsedTime'.
    """
    #  reads the data member double
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::elapsedTime
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData11elap'
        'sedTime',
    )

  @currentTime.GET
  def _getCurrentTime(self) -> float:
    """
    Reads Qt's data member 'double
    Qt3DAnimation::Animation::AnimatorEvaluationData::currentTime'.
    """
    #  reads the data member double
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::currentTime
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData11curr'
        'entTime',
    )

  @loopCount.GET
  def _getLoopCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::Animation::AnimatorEvaluationData::loopCount'.
    """
    #  reads the data member int
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::loopCount
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData9loopC'
        'ount',
    )

  @currentLoop.GET
  def _getCurrentLoop(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::Animation::AnimatorEvaluationData::currentLoop'.
    """
    #  reads the data member int
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::currentLoop
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData11curr'
        'entLoop',
    )

  @playbackRate.GET
  def _getPlaybackRate(self) -> float:
    """
    Reads Qt's data member 'double
    Qt3DAnimation::Animation::AnimatorEvaluationData::playbackRate'.
    """
    #  reads the data member double
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::playbackRate
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData12play'
        'backRate',
    )

  @normalizedLocalTime.GET
  def _getNormalizedLocalTime(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::Animation::AnimatorEvaluationData::normalizedLocalTime'.
    """
    #  reads the data member float
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::
    #      normalizedLocalTime
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation22AnimatorEvaluationData19norm'
        'alizedLocalTime',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elapsedTime.SET
  def _setElapsedTime(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    Qt3DAnimation::Animation::AnimatorEvaluationData::elapsedTime'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('elapsedTime', value, int, float)
    #  writes the data member double
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::elapsedTime
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData11elap'
        'sedTime',
        value,
    )

  @currentTime.SET
  def _setCurrentTime(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    Qt3DAnimation::Animation::AnimatorEvaluationData::currentTime'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('currentTime', value, int, float)
    #  writes the data member double
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::currentTime
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData11curr'
        'entTime',
        value,
    )

  @loopCount.SET
  def _setLoopCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::AnimatorEvaluationData::loopCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('loopCount', value, int)
    #  writes the data member int
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::loopCount
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData9loopC'
        'ount',
        value,
    )

  @currentLoop.SET
  def _setCurrentLoop(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::AnimatorEvaluationData::currentLoop'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentLoop', value, int)
    #  writes the data member int
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::currentLoop
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData11curr'
        'entLoop',
        value,
    )

  @playbackRate.SET
  def _setPlaybackRate(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    Qt3DAnimation::Animation::AnimatorEvaluationData::playbackRate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('playbackRate', value, int, float)
    #  writes the data member double
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::playbackRate
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData12play'
        'backRate',
        value,
    )

  @normalizedLocalTime.SET
  def _setNormalizedLocalTime(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::Animation::AnimatorEvaluationData::normalizedLocalTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('normalizedLocalTime', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::Animation::AnimatorEvaluationData::
    #      normalizedLocalTime
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation22AnimatorEvaluationData19norm'
        'alizedLocalTime',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AnimatorEvaluationData:
    """
    Gives a new Qt3DAnimation::Animation::AnimatorEvaluationData made by Qt's
    copy constructor: a C++ Qt3DAnimation::Animation::AnimatorEvaluationData
    of its own, which Python owns, holding what this one holds.
    """
    return AnimatorEvaluationData(self)

  def __deepcopy__(self, memo: dict) -> AnimatorEvaluationData:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::AnimatorEvaluationData whole."""
    return AnimatorEvaluationData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::AnimatorEvaluationData::
    AnimatorEvaluationData()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animatorevaluationdata.html
    """
    #  Qt3DAnimation::Animation::AnimatorEvaluationData::
    #      AnimatorEvaluationData()
    self._noteCreation(AnimatorEvaluationData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation22AnimatorEvaluationDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AnimatorEvaluationData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::AnimatorEvaluationData::
    AnimatorEvaluationData(const
    Qt3DAnimation::Animation::AnimatorEvaluationData &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animatorevaluationdata.html

    Parameters
    ----------

    other : AnimatorEvaluationData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::AnimatorEvaluationData, which stays Python's
      own.
    """
    #  Qt3DAnimation::Animation::AnimatorEvaluationData::
    #      AnimatorEvaluationData(const
    #      Qt3DAnimation::Animation::AnimatorEvaluationData &other)
    self._noteCreation(AnimatorEvaluationData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation22AnimatorEvaluationDataC1ERKS1_',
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
