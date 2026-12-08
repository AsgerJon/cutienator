"""
Qt3DInput::QButtonAxisInputData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qbuttonaxisinput_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::QButtonAxisInputData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DInput


class QButtonAxisInputData(Qt3DInput.QAbstractAxisInputData):
  """
  The cute side of Qt's Qt3DInput::QButtonAxisInputData: a plain Python
  object standing in front of one C++ Qt3DInput::QButtonAxisInputData.

  It is built on the cute 'Qt3DInput::QAbstractAxisInputData', as Qt's
  Qt3DInput::QButtonAxisInputData is built on Qt's
  Qt3DInput::QAbstractAxisInputData, and has everything that class has.

  C++ hands a Qt3DInput::QButtonAxisInputData around as a copy, so every C++
  Qt3DInput::QButtonAxisInputData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QButtonAxisInputData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QButtonAxisInputData that Python can read are attributes, 4 in
  all: 'buttons', 'scale', 'acceleration', 'deceleration'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QButtonAxisInputData::~QButtonAxisInputData()': the
    destructor: Python removes its C++ Qt3DInput::QButtonAxisInputData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QButtonAxisInputData is created at the first use, not
    by 'Qt3DInput::QButtonAxisInputData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QButtonAxisInputData back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::QButtonAxisInputData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QButtonAxisInputData'

  #  Qt's '~Qt3DInput::QButtonAxisInputData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::QButtonAxisInputData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput20QButtonAxisInputDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QButtonAxisInputData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  buttons = Field()
  scale = Field()
  acceleration = Field()
  deceleration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttons.GET
  def _getButtons(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    Qt3DInput::QButtonAxisInputData::buttons' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DInput::QButtonAxisInputData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int>
    #      Qt3DInput::QButtonAxisInputData::buttons
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput20QButtonAxisInputData7buttons',
    )
    return QList[int]._cuteInside(address, self)

  @scale.GET
  def _getScale(self) -> float:
    """
    Reads Qt's data member 'float Qt3DInput::QButtonAxisInputData::scale'.
    """
    #  reads the data member float Qt3DInput::QButtonAxisInputData::scale
    return self.uglySide.call(
        'ritual_get_9Qt3DInput20QButtonAxisInputData5scale',
    )

  @acceleration.GET
  def _getAcceleration(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::QButtonAxisInputData::acceleration'.
    """
    #  reads the data member float
    #      Qt3DInput::QButtonAxisInputData::acceleration
    return self.uglySide.call(
        'ritual_get_9Qt3DInput20QButtonAxisInputData12acceleration',
    )

  @deceleration.GET
  def _getDeceleration(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::QButtonAxisInputData::deceleration'.
    """
    #  reads the data member float
    #      Qt3DInput::QButtonAxisInputData::deceleration
    return self.uglySide.call(
        'ritual_get_9Qt3DInput20QButtonAxisInputData12deceleration',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttons.SET
  def _setButtons(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    Qt3DInput::QButtonAxisInputData::buttons'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('buttons', value, QList[int])
    #  writes the data member QList<int>
    #      Qt3DInput::QButtonAxisInputData::buttons
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QButtonAxisInputData7buttons',
        self._valueOf(value),
    )

  @scale.SET
  def _setScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DInput::QButtonAxisInputData::scale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('scale', value, int, float)
    #  writes the data member float Qt3DInput::QButtonAxisInputData::scale
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QButtonAxisInputData5scale', value,
    )

  @acceleration.SET
  def _setAcceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::QButtonAxisInputData::acceleration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('acceleration', value, int, float)
    #  writes the data member float
    #      Qt3DInput::QButtonAxisInputData::acceleration
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QButtonAxisInputData12acceleration', value,
    )

  @deceleration.SET
  def _setDeceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::QButtonAxisInputData::deceleration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('deceleration', value, int, float)
    #  writes the data member float
    #      Qt3DInput::QButtonAxisInputData::deceleration
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QButtonAxisInputData12deceleration', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QButtonAxisInputData:
    """
    Gives a new Qt3DInput::QButtonAxisInputData made by Qt's copy
    constructor: a C++ Qt3DInput::QButtonAxisInputData of its own, which
    Python owns, holding what this one holds.
    """
    return QButtonAxisInputData(self)

  def __deepcopy__(self, memo: dict) -> QButtonAxisInputData:
    """As '__copy__': C++ copies a Qt3DInput::QButtonAxisInputData whole."""
    return QButtonAxisInputData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QButtonAxisInputData::QButtonAxisInputData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qbuttonaxisinputdata.html
    """
    #  Qt3DInput::QButtonAxisInputData::QButtonAxisInputData()
    self._noteCreation(QButtonAxisInputData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput20QButtonAxisInputDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QButtonAxisInputData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QButtonAxisInputData::QButtonAxisInputData(const
    Qt3DInput::QButtonAxisInputData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qbuttonaxisinputdata.html

    Parameters
    ----------

    other : QButtonAxisInputData
      Passed on as a value: Qt reads the C++ Qt3DInput::QButtonAxisInputData,
      which stays Python's own.
    """
    #  Qt3DInput::QButtonAxisInputData::QButtonAxisInputData(const
    #      Qt3DInput::QButtonAxisInputData &other)
    self._noteCreation(QButtonAxisInputData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput20QButtonAxisInputDataC1ERKS0_',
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
