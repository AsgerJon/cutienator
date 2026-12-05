"""
Qt3DInput::QAxisAccumulatorData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qaxisaccumulator_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::QAxisAccumulatorData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DInput


class QAxisAccumulatorData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QAxisAccumulatorData: a plain Python
  object standing in front of one C++ Qt3DInput::QAxisAccumulatorData.

  C++ hands a Qt3DInput::QAxisAccumulatorData around as a copy, so every C++
  Qt3DInput::QAxisAccumulatorData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QAxisAccumulatorData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QAxisAccumulatorData that Python can read are attributes, 3 in
  all: 'sourceAxisId', 'sourceAxisType', 'scale'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QAxisAccumulatorData::~QAxisAccumulatorData()': the
    destructor: Python removes its C++ Qt3DInput::QAxisAccumulatorData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QAxisAccumulatorData is created at the first use, not
    by 'Qt3DInput::QAxisAccumulatorData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QAxisAccumulatorData back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::QAxisAccumulatorData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QAxisAccumulatorData'

  #  Qt's '~Qt3DInput::QAxisAccumulatorData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::QAxisAccumulatorData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput20QAxisAccumulatorDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QAxisAccumulatorData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sourceAxisId = Field()
  sourceAxisType = Field()
  scale = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceAxisId.GET
  def _getSourceAxisId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::QAxisAccumulatorData::sourceAxisId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::QAxisAccumulatorData. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DInput::QAxisAccumulatorData::sourceAxisId
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput20QAxisAccumulatorData12sourceAxisId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @sourceAxisType.GET
  def _getSourceAxisType(self) -> Qt3DInput.QAxisAccumulator.SourceAxisType:
    """
    Reads Qt's data member 'Qt3DInput::QAxisAccumulator::SourceAxisType
    Qt3DInput::QAxisAccumulatorData::sourceAxisType'.
    """
    #  reads the data member QAxisAccumulator::SourceAxisType
    #      Qt3DInput::QAxisAccumulatorData::sourceAxisType
    return Qt3DInput.QAxisAccumulator.SourceAxisType(self.uglySide.call(
        'ritual_get_9Qt3DInput20QAxisAccumulatorData14sourceAxisType',
    ))

  @scale.GET
  def _getScale(self) -> float:
    """
    Reads Qt's data member 'float Qt3DInput::QAxisAccumulatorData::scale'.
    """
    #  reads the data member float Qt3DInput::QAxisAccumulatorData::scale
    return self.uglySide.call(
        'ritual_get_9Qt3DInput20QAxisAccumulatorData5scale',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceAxisId.SET
  def _setSourceAxisId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::QAxisAccumulatorData::sourceAxisId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('sourceAxisId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DInput::QAxisAccumulatorData::sourceAxisId
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QAxisAccumulatorData12sourceAxisId',
        self._valueOf(value),
    )

  @sourceAxisType.SET
  def _setSourceAxisType(
      self,
      value: Qt3DInput.QAxisAccumulator.SourceAxisType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAxisAccumulator::SourceAxisType
    Qt3DInput::QAxisAccumulatorData::sourceAxisType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DInput.QAxisAccumulator.SourceAxisType):
      raise TypeException(
          'sourceAxisType', value, Qt3DInput.QAxisAccumulator.SourceAxisType)
    #  writes the data member QAxisAccumulator::SourceAxisType
    #      Qt3DInput::QAxisAccumulatorData::sourceAxisType
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QAxisAccumulatorData14sourceAxisType',
        value.value,
    )

  @scale.SET
  def _setScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DInput::QAxisAccumulatorData::scale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('scale', value, int, float)
    #  writes the data member float Qt3DInput::QAxisAccumulatorData::scale
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QAxisAccumulatorData5scale', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAxisAccumulatorData:
    """
    Gives a new Qt3DInput::QAxisAccumulatorData made by Qt's copy
    constructor: a C++ Qt3DInput::QAxisAccumulatorData of its own, which
    Python owns, holding what this one holds.
    """
    return QAxisAccumulatorData(self)

  def __deepcopy__(self, memo: dict) -> QAxisAccumulatorData:
    """As '__copy__': C++ copies a Qt3DInput::QAxisAccumulatorData whole."""
    return QAxisAccumulatorData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QAxisAccumulatorData::QAxisAccumulatorData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qaxisaccumulatordata.html
    """
    #  Qt3DInput::QAxisAccumulatorData::QAxisAccumulatorData()
    self._noteCreation(QAxisAccumulatorData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput20QAxisAccumulatorDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAxisAccumulatorData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QAxisAccumulatorData::QAxisAccumulatorData(const
    Qt3DInput::QAxisAccumulatorData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qaxisaccumulatordata.html

    Parameters
    ----------

    other : QAxisAccumulatorData
      Passed on as a value: Qt reads the C++ Qt3DInput::QAxisAccumulatorData,
      which stays Python's own.
    """
    #  Qt3DInput::QAxisAccumulatorData::QAxisAccumulatorData(const
    #      Qt3DInput::QAxisAccumulatorData &other)
    self._noteCreation(QAxisAccumulatorData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput20QAxisAccumulatorDataC1ERKS0_',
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
