"""
Qt3DAnimation::QClockData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qclock_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DAnimation::QClockData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QClockData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QClockData: a plain Python object
  standing in front of one C++ Qt3DAnimation::QClockData.

  C++ hands a Qt3DAnimation::QClockData around as a copy, so every C++
  Qt3DAnimation::QClockData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QClockData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QClockData that Python can read are attributes, 1 in all:
  'playbackRate'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::QClockData::~QClockData()': the destructor: Python
    removes its C++ Qt3DAnimation::QClockData by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QClockData is created at the first use, not by
    'Qt3DAnimation::QClockData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QClockData back gives a copy the
    ritual made for Python, in a new cute Qt3DAnimation::QClockData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QClockData'

  #  Qt's '~Qt3DAnimation::QClockData()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DAnimation::QClockData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation10QClockDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QClockData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  playbackRate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @playbackRate.GET
  def _getPlaybackRate(self) -> float:
    """
    Reads Qt's data member 'double Qt3DAnimation::QClockData::playbackRate'.
    """
    #  reads the data member double Qt3DAnimation::QClockData::playbackRate
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation10QClockData12playbackRate',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @playbackRate.SET
  def _setPlaybackRate(self, value: float) -> None:
    """
    Writes Qt's data member 'double Qt3DAnimation::QClockData::playbackRate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('playbackRate', value, int, float)
    #  writes the data member double Qt3DAnimation::QClockData::playbackRate
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation10QClockData12playbackRate', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QClockData:
    """
    Gives a new Qt3DAnimation::QClockData made by Qt's copy constructor: a
    C++ Qt3DAnimation::QClockData of its own, which Python owns, holding what
    this one holds.
    """
    return QClockData(self)

  def __deepcopy__(self, memo: dict) -> QClockData:
    """As '__copy__': C++ copies a Qt3DAnimation::QClockData whole."""
    return QClockData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Qt3DAnimation::QClockData::QClockData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qclockdata.html#QClockData
    """
    #  Qt3DAnimation::QClockData::QClockData()
    self._noteCreation(QClockData, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation10QClockDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QClockData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QClockData::QClockData(const Qt3DAnimation::QClockData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qclockdata.html#QClockData

    Parameters
    ----------

    other : QClockData
      Passed on as a value: Qt reads the C++ Qt3DAnimation::QClockData, which
      stays Python's own.
    """
    #  Qt3DAnimation::QClockData::QClockData(const Qt3DAnimation::QClockData
    #      &other)
    self._noteCreation(QClockData, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation10QClockDataC1ERKS0_',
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
