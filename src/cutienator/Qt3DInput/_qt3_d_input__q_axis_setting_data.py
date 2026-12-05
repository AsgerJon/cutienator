"""
Qt3DInput::QAxisSettingData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qaxissetting_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QAxisSettingData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QAxisSettingData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QAxisSettingData: a plain Python object
  standing in front of one C++ Qt3DInput::QAxisSettingData.

  C++ hands a Qt3DInput::QAxisSettingData around as a copy, so every C++
  Qt3DInput::QAxisSettingData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QAxisSettingData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QAxisSettingData that Python can read are attributes, 3 in all:
  'deadZoneRadius', 'axes', 'smooth'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QAxisSettingData::~QAxisSettingData()': the destructor:
    Python removes its C++ Qt3DInput::QAxisSettingData by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QAxisSettingData is created at the first use, not by
    'Qt3DInput::QAxisSettingData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QAxisSettingData back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::QAxisSettingData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QAxisSettingData'

  #  Qt's '~Qt3DInput::QAxisSettingData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::QAxisSettingData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput16QAxisSettingDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QAxisSettingData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  deadZoneRadius = Field()
  axes = Field()
  smooth = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deadZoneRadius.GET
  def _getDeadZoneRadius(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::QAxisSettingData::deadZoneRadius'.
    """
    #  reads the data member float
    #      Qt3DInput::QAxisSettingData::deadZoneRadius
    return self.uglySide.call(
        'ritual_get_9Qt3DInput16QAxisSettingData14deadZoneRadius',
    )

  @axes.GET
  def _getAxes(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> Qt3DInput::QAxisSettingData::axes' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DInput::QAxisSettingData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<int> Qt3DInput::QAxisSettingData::axes
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput16QAxisSettingData4axes',
    )
    return QList[int]._cuteInside(address, self)

  @smooth.GET
  def _getSmooth(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DInput::QAxisSettingData::smooth'.
    """
    #  reads the data member bool Qt3DInput::QAxisSettingData::smooth
    return self.uglySide.call(
        'ritual_get_9Qt3DInput16QAxisSettingData6smooth',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deadZoneRadius.SET
  def _setDeadZoneRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::QAxisSettingData::deadZoneRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('deadZoneRadius', value, int, float)
    #  writes the data member float
    #      Qt3DInput::QAxisSettingData::deadZoneRadius
    self.uglySide.call(
        'ritual_set_9Qt3DInput16QAxisSettingData14deadZoneRadius', value,
    )

  @axes.SET
  def _setAxes(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> Qt3DInput::QAxisSettingData::axes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('axes', value, QList[int])
    #  writes the data member QList<int> Qt3DInput::QAxisSettingData::axes
    self.uglySide.call(
        'ritual_set_9Qt3DInput16QAxisSettingData4axes', self._valueOf(value),
    )

  @smooth.SET
  def _setSmooth(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DInput::QAxisSettingData::smooth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('smooth', value, bool)
    #  writes the data member bool Qt3DInput::QAxisSettingData::smooth
    self.uglySide.call(
        'ritual_set_9Qt3DInput16QAxisSettingData6smooth', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAxisSettingData:
    """
    Gives a new Qt3DInput::QAxisSettingData made by Qt's copy constructor: a
    C++ Qt3DInput::QAxisSettingData of its own, which Python owns, holding
    what this one holds.
    """
    return QAxisSettingData(self)

  def __deepcopy__(self, memo: dict) -> QAxisSettingData:
    """As '__copy__': C++ copies a Qt3DInput::QAxisSettingData whole."""
    return QAxisSettingData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QAxisSettingData::QAxisSettingData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qaxissettingdata.html#QAxisSettingData
    """
    #  Qt3DInput::QAxisSettingData::QAxisSettingData()
    self._noteCreation(QAxisSettingData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput16QAxisSettingDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAxisSettingData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QAxisSettingData::QAxisSettingData(const
    Qt3DInput::QAxisSettingData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qaxissettingdata.html#QAxisSettingData

    Parameters
    ----------

    other : QAxisSettingData
      Passed on as a value: Qt reads the C++ Qt3DInput::QAxisSettingData,
      which stays Python's own.
    """
    #  Qt3DInput::QAxisSettingData::QAxisSettingData(const
    #      Qt3DInput::QAxisSettingData &other)
    self._noteCreation(QAxisSettingData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput16QAxisSettingDataC1ERKS0_',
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
