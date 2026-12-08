"""
PieSliceData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/pieslicedata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means PieSliceData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QPieSlice


class PieSliceData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's PieSliceData: a plain Python object standing in front
  of one C++ PieSliceData.

  C++ hands a PieSliceData around as a copy, so every C++ PieSliceData behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's PieSliceData that has a ritual and that Python can
  call so far, 1 name in all: '__ne__'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's PieSliceData that Python can
  read are attributes, 13 in all: 'm_value', 'm_isExploded',
  'm_explodeDistanceFactor', 'm_isLabelVisible', 'm_labelText',
  'm_labelPosition', 'm_labelArmLengthFactor', 'm_percentage', 'm_center',
  'm_radius', 'm_startAngle', 'm_angleSpan', 'm_holeRadius'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'PieSliceData::~PieSliceData()': the destructor: Python removes its
    C++ PieSliceData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ PieSliceData is created at the first use, not by
    'PieSliceData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a PieSliceData back gives a copy the ritual made for
    Python, in a new cute PieSliceData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'PieSliceData'

  #  Qt's '~PieSliceData()'. Naming it makes this a value class: Python owns
  #  every C++ PieSliceData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12PieSliceDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's PieSliceData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_value = Field()
  m_isExploded = Field()
  m_explodeDistanceFactor = Field()
  m_isLabelVisible = Field()
  m_labelText = Field()
  m_labelPosition = Field()
  m_labelArmLengthFactor = Field()
  m_percentage = Field()
  m_center = Field()
  m_radius = Field()
  m_startAngle = Field()
  m_angleSpan = Field()
  m_holeRadius = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_value.GET
  def _getM_value(self) -> float:
    """
    Reads Qt's data member 'qreal PieSliceData::m_value'.
    """
    #  reads the data member qreal PieSliceData::m_value
    return self.uglySide.call('ritual_get_12PieSliceData7m_value')

  @m_isExploded.GET
  def _getM_isExploded(self) -> bool:
    """
    Reads Qt's data member 'bool PieSliceData::m_isExploded'.
    """
    #  reads the data member bool PieSliceData::m_isExploded
    return self.uglySide.call('ritual_get_12PieSliceData12m_isExploded')

  @m_explodeDistanceFactor.GET
  def _getM_explodeDistanceFactor(self) -> float:
    """
    Reads Qt's data member 'qreal PieSliceData::m_explodeDistanceFactor'.
    """
    #  reads the data member qreal PieSliceData::m_explodeDistanceFactor
    return self.uglySide.call(
        'ritual_get_12PieSliceData23m_explodeDistanceFactor',
    )

  @m_isLabelVisible.GET
  def _getM_isLabelVisible(self) -> bool:
    """
    Reads Qt's data member 'bool PieSliceData::m_isLabelVisible'.
    """
    #  reads the data member bool PieSliceData::m_isLabelVisible
    return self.uglySide.call('ritual_get_12PieSliceData16m_isLabelVisible')

  @m_labelText.GET
  def _getM_labelText(self) -> str:
    """
    Reads Qt's data member 'QString PieSliceData::m_labelText'.
    """
    #  reads the data member QString PieSliceData::m_labelText
    return self.uglySide.call('ritual_get_12PieSliceData11m_labelText')

  @m_labelPosition.GET
  def _getM_labelPosition(self) -> QPieSlice.LabelPosition:
    """
    Reads Qt's data member 'QPieSlice::LabelPosition
    PieSliceData::m_labelPosition'.
    """
    #  reads the data member QPieSlice::LabelPosition
    #      PieSliceData::m_labelPosition
    return QPieSlice.LabelPosition(self.uglySide.call(
        'ritual_get_12PieSliceData15m_labelPosition',
    ))

  @m_labelArmLengthFactor.GET
  def _getM_labelArmLengthFactor(self) -> float:
    """
    Reads Qt's data member 'qreal PieSliceData::m_labelArmLengthFactor'.
    """
    #  reads the data member qreal PieSliceData::m_labelArmLengthFactor
    return self.uglySide.call(
        'ritual_get_12PieSliceData22m_labelArmLengthFactor',
    )

  @m_percentage.GET
  def _getM_percentage(self) -> float:
    """
    Reads Qt's data member 'qreal PieSliceData::m_percentage'.
    """
    #  reads the data member qreal PieSliceData::m_percentage
    return self.uglySide.call('ritual_get_12PieSliceData12m_percentage')

  @m_center.GET
  def _getM_center(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF PieSliceData::m_center' in place: what it
    gives stands for the member itself, and a change made through it changes
    this PieSliceData. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF PieSliceData::m_center
    address = self.uglySide.call('ritual_get_12PieSliceData8m_center')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_radius.GET
  def _getM_radius(self) -> float:
    """
    Reads Qt's data member 'qreal PieSliceData::m_radius'.
    """
    #  reads the data member qreal PieSliceData::m_radius
    return self.uglySide.call('ritual_get_12PieSliceData8m_radius')

  @m_startAngle.GET
  def _getM_startAngle(self) -> float:
    """
    Reads Qt's data member 'qreal PieSliceData::m_startAngle'.
    """
    #  reads the data member qreal PieSliceData::m_startAngle
    return self.uglySide.call('ritual_get_12PieSliceData12m_startAngle')

  @m_angleSpan.GET
  def _getM_angleSpan(self) -> float:
    """
    Reads Qt's data member 'qreal PieSliceData::m_angleSpan'.
    """
    #  reads the data member qreal PieSliceData::m_angleSpan
    return self.uglySide.call('ritual_get_12PieSliceData11m_angleSpan')

  @m_holeRadius.GET
  def _getM_holeRadius(self) -> float:
    """
    Reads Qt's data member 'qreal PieSliceData::m_holeRadius'.
    """
    #  reads the data member qreal PieSliceData::m_holeRadius
    return self.uglySide.call('ritual_get_12PieSliceData12m_holeRadius')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_value.SET
  def _setM_value(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PieSliceData::m_value'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_value', value, int, float)
    #  writes the data member qreal PieSliceData::m_value
    self.uglySide.call('ritual_set_12PieSliceData7m_value', value)

  @m_isExploded.SET
  def _setM_isExploded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool PieSliceData::m_isExploded'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isExploded', value, bool)
    #  writes the data member bool PieSliceData::m_isExploded
    self.uglySide.call('ritual_set_12PieSliceData12m_isExploded', value)

  @m_explodeDistanceFactor.SET
  def _setM_explodeDistanceFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PieSliceData::m_explodeDistanceFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_explodeDistanceFactor', value, int, float)
    #  writes the data member qreal PieSliceData::m_explodeDistanceFactor
    self.uglySide.call(
        'ritual_set_12PieSliceData23m_explodeDistanceFactor', value,
    )

  @m_isLabelVisible.SET
  def _setM_isLabelVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool PieSliceData::m_isLabelVisible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isLabelVisible', value, bool)
    #  writes the data member bool PieSliceData::m_isLabelVisible
    self.uglySide.call('ritual_set_12PieSliceData16m_isLabelVisible', value)

  @m_labelText.SET
  def _setM_labelText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString PieSliceData::m_labelText'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_labelText', value, str)
    #  writes the data member QString PieSliceData::m_labelText
    self.uglySide.call('ritual_set_12PieSliceData11m_labelText', value)

  @m_labelPosition.SET
  def _setM_labelPosition(self, value: QPieSlice.LabelPosition) -> None:
    """
    Writes Qt's data member 'QPieSlice::LabelPosition
    PieSliceData::m_labelPosition'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPieSlice.LabelPosition):
      raise TypeException('m_labelPosition', value, QPieSlice.LabelPosition)
    #  writes the data member QPieSlice::LabelPosition
    #      PieSliceData::m_labelPosition
    self.uglySide.call(
        'ritual_set_12PieSliceData15m_labelPosition', value.value,
    )

  @m_labelArmLengthFactor.SET
  def _setM_labelArmLengthFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PieSliceData::m_labelArmLengthFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_labelArmLengthFactor', value, int, float)
    #  writes the data member qreal PieSliceData::m_labelArmLengthFactor
    self.uglySide.call(
        'ritual_set_12PieSliceData22m_labelArmLengthFactor', value,
    )

  @m_percentage.SET
  def _setM_percentage(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PieSliceData::m_percentage'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_percentage', value, int, float)
    #  writes the data member qreal PieSliceData::m_percentage
    self.uglySide.call('ritual_set_12PieSliceData12m_percentage', value)

  @m_center.SET
  def _setM_center(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF PieSliceData::m_center'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_center', value, QPointF)
    #  writes the data member QPointF PieSliceData::m_center
    self.uglySide.call(
        'ritual_set_12PieSliceData8m_center',
        self._valueOf(value, 'QPointF'),
    )

  @m_radius.SET
  def _setM_radius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PieSliceData::m_radius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radius', value, int, float)
    #  writes the data member qreal PieSliceData::m_radius
    self.uglySide.call('ritual_set_12PieSliceData8m_radius', value)

  @m_startAngle.SET
  def _setM_startAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PieSliceData::m_startAngle'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_startAngle', value, int, float)
    #  writes the data member qreal PieSliceData::m_startAngle
    self.uglySide.call('ritual_set_12PieSliceData12m_startAngle', value)

  @m_angleSpan.SET
  def _setM_angleSpan(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PieSliceData::m_angleSpan'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_angleSpan', value, int, float)
    #  writes the data member qreal PieSliceData::m_angleSpan
    self.uglySide.call('ritual_set_12PieSliceData11m_angleSpan', value)

  @m_holeRadius.SET
  def _setM_holeRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PieSliceData::m_holeRadius'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_holeRadius', value, int, float)
    #  writes the data member qreal PieSliceData::m_holeRadius
    self.uglySide.call('ritual_set_12PieSliceData12m_holeRadius', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PieSliceData:
    """
    Gives a new PieSliceData made by Qt's copy constructor: a C++
    PieSliceData of its own, which Python owns, holding what this one holds.
    """
    return PieSliceData(self)

  def __deepcopy__(self, memo: dict) -> PieSliceData:
    """As '__copy__': C++ copies a PieSliceData whole."""
    return PieSliceData(self)

  @overload(THIS)
  def __ne__(self, other: PieSliceData) -> bool:
    """
    Calls Qt's 'bool PieSliceData::operator!=(const PieSliceData &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/pieslicedata.html#operator!=

    Parameters
    ----------

    other : PieSliceData
      Passed on as a value: Qt reads the C++ PieSliceData, which stays
      Python's own.
    """
    #  bool PieSliceData::operator!=(const PieSliceData &other) const
    return self.uglySide.call(
        'ritual_ZNK12PieSliceDataneERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'PieSliceData::PieSliceData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/pieslicedata.html#PieSliceData
    """
    #  PieSliceData::PieSliceData()
    self._noteCreation(PieSliceData, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN12PieSliceDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PieSliceData) -> None:
    """
    Notes what was given, for Qt's 'PieSliceData::PieSliceData(const
    PieSliceData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/pieslicedata.html#PieSliceData

    Parameters
    ----------

    other : PieSliceData
      Passed on as a value: Qt reads the C++ PieSliceData, which stays
      Python's own.
    """
    #  PieSliceData::PieSliceData(const PieSliceData &other)
    self._noteCreation(PieSliceData, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN12PieSliceDataC1ERKS_', self._valueOf(other),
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
