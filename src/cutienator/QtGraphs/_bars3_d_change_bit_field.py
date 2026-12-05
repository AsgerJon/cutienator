"""
Bars3DChangeBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsbars_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Bars3DChangeBitField to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class Bars3DChangeBitField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Bars3DChangeBitField: a plain Python object standing
  in front of one C++ Bars3DChangeBitField.

  C++ hands a Bars3DChangeBitField around as a copy, so every C++
  Bars3DChangeBitField behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Bars3DChangeBitField yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's Bars3DChangeBitField
  that Python can read are attributes, 9 in all: 'multiSeriesScalingChanged',
  'barSpecsChanged', 'selectedBarChanged', 'rowsChanged', 'itemChanged',
  'floorLevelChanged', 'barSeriesMarginChanged', 'axisRangeChanged',
  'floorChanged'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Bars3DChangeBitField::~Bars3DChangeBitField()': the destructor:
    Python removes its C++ Bars3DChangeBitField by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ Bars3DChangeBitField is created at the first use, not by
    'Bars3DChangeBitField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Bars3DChangeBitField back gives a copy the ritual
    made for Python, in a new cute Bars3DChangeBitField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Bars3DChangeBitField'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  Qt's '~Bars3DChangeBitField()'. Naming it makes this a value class:
  #  Python owns every C++ Bars3DChangeBitField behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20Bars3DChangeBitFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Bars3DChangeBitField, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  multiSeriesScalingChanged = Field()
  barSpecsChanged = Field()
  selectedBarChanged = Field()
  rowsChanged = Field()
  itemChanged = Field()
  floorLevelChanged = Field()
  barSeriesMarginChanged = Field()
  axisRangeChanged = Field()
  floorChanged = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @multiSeriesScalingChanged.GET
  def _getMultiSeriesScalingChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Bars3DChangeBitField::multiSeriesScalingChanged'.
    """
    #  reads the data member bool
    #      Bars3DChangeBitField::multiSeriesScalingChanged
    return self.uglySide.call(
        'ritual_get_20Bars3DChangeBitField25multiSeriesScalingChanged',
    )

  @barSpecsChanged.GET
  def _getBarSpecsChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DChangeBitField::barSpecsChanged'.
    """
    #  reads the data member bool Bars3DChangeBitField::barSpecsChanged
    return self.uglySide.call(
        'ritual_get_20Bars3DChangeBitField15barSpecsChanged',
    )

  @selectedBarChanged.GET
  def _getSelectedBarChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DChangeBitField::selectedBarChanged'.
    """
    #  reads the data member bool Bars3DChangeBitField::selectedBarChanged
    return self.uglySide.call(
        'ritual_get_20Bars3DChangeBitField18selectedBarChanged',
    )

  @rowsChanged.GET
  def _getRowsChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DChangeBitField::rowsChanged'.
    """
    #  reads the data member bool Bars3DChangeBitField::rowsChanged
    return self.uglySide.call(
        'ritual_get_20Bars3DChangeBitField11rowsChanged',
    )

  @itemChanged.GET
  def _getItemChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DChangeBitField::itemChanged'.
    """
    #  reads the data member bool Bars3DChangeBitField::itemChanged
    return self.uglySide.call(
        'ritual_get_20Bars3DChangeBitField11itemChanged',
    )

  @floorLevelChanged.GET
  def _getFloorLevelChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DChangeBitField::floorLevelChanged'.
    """
    #  reads the data member bool Bars3DChangeBitField::floorLevelChanged
    return self.uglySide.call(
        'ritual_get_20Bars3DChangeBitField17floorLevelChanged',
    )

  @barSeriesMarginChanged.GET
  def _getBarSeriesMarginChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Bars3DChangeBitField::barSeriesMarginChanged'.
    """
    #  reads the data member bool
    #      Bars3DChangeBitField::barSeriesMarginChanged
    return self.uglySide.call(
        'ritual_get_20Bars3DChangeBitField22barSeriesMarginChanged',
    )

  @axisRangeChanged.GET
  def _getAxisRangeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DChangeBitField::axisRangeChanged'.
    """
    #  reads the data member bool Bars3DChangeBitField::axisRangeChanged
    return self.uglySide.call(
        'ritual_get_20Bars3DChangeBitField16axisRangeChanged',
    )

  @floorChanged.GET
  def _getFloorChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DChangeBitField::floorChanged'.
    """
    #  reads the data member bool Bars3DChangeBitField::floorChanged
    return self.uglySide.call(
        'ritual_get_20Bars3DChangeBitField12floorChanged',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @multiSeriesScalingChanged.SET
  def _setMultiSeriesScalingChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Bars3DChangeBitField::multiSeriesScalingChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiSeriesScalingChanged', value, bool)
    #  writes the data member bool
    #      Bars3DChangeBitField::multiSeriesScalingChanged
    self.uglySide.call(
        'ritual_set_20Bars3DChangeBitField25multiSeriesScalingChanged',
        value,
    )

  @barSpecsChanged.SET
  def _setBarSpecsChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DChangeBitField::barSpecsChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('barSpecsChanged', value, bool)
    #  writes the data member bool Bars3DChangeBitField::barSpecsChanged
    self.uglySide.call(
        'ritual_set_20Bars3DChangeBitField15barSpecsChanged', value,
    )

  @selectedBarChanged.SET
  def _setSelectedBarChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DChangeBitField::selectedBarChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectedBarChanged', value, bool)
    #  writes the data member bool Bars3DChangeBitField::selectedBarChanged
    self.uglySide.call(
        'ritual_set_20Bars3DChangeBitField18selectedBarChanged', value,
    )

  @rowsChanged.SET
  def _setRowsChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DChangeBitField::rowsChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('rowsChanged', value, bool)
    #  writes the data member bool Bars3DChangeBitField::rowsChanged
    self.uglySide.call(
        'ritual_set_20Bars3DChangeBitField11rowsChanged', value,
    )

  @itemChanged.SET
  def _setItemChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DChangeBitField::itemChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('itemChanged', value, bool)
    #  writes the data member bool Bars3DChangeBitField::itemChanged
    self.uglySide.call(
        'ritual_set_20Bars3DChangeBitField11itemChanged', value,
    )

  @floorLevelChanged.SET
  def _setFloorLevelChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DChangeBitField::floorLevelChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('floorLevelChanged', value, bool)
    #  writes the data member bool Bars3DChangeBitField::floorLevelChanged
    self.uglySide.call(
        'ritual_set_20Bars3DChangeBitField17floorLevelChanged', value,
    )

  @barSeriesMarginChanged.SET
  def _setBarSeriesMarginChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Bars3DChangeBitField::barSeriesMarginChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('barSeriesMarginChanged', value, bool)
    #  writes the data member bool
    #      Bars3DChangeBitField::barSeriesMarginChanged
    self.uglySide.call(
        'ritual_set_20Bars3DChangeBitField22barSeriesMarginChanged', value,
    )

  @axisRangeChanged.SET
  def _setAxisRangeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DChangeBitField::axisRangeChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisRangeChanged', value, bool)
    #  writes the data member bool Bars3DChangeBitField::axisRangeChanged
    self.uglySide.call(
        'ritual_set_20Bars3DChangeBitField16axisRangeChanged', value,
    )

  @floorChanged.SET
  def _setFloorChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DChangeBitField::floorChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('floorChanged', value, bool)
    #  writes the data member bool Bars3DChangeBitField::floorChanged
    self.uglySide.call(
        'ritual_set_20Bars3DChangeBitField12floorChanged', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Bars3DChangeBitField:
    """
    Gives a new Bars3DChangeBitField made by Qt's copy constructor: a C++
    Bars3DChangeBitField of its own, which Python owns, holding what this one
    holds.
    """
    return Bars3DChangeBitField(self)

  def __deepcopy__(self, memo: dict) -> Bars3DChangeBitField:
    """As '__copy__': C++ copies a Bars3DChangeBitField whole."""
    return Bars3DChangeBitField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Bars3DChangeBitField::Bars3DChangeBitField()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3dchangebitfield.html#Bars3DChangeBitField
    """
    #  Bars3DChangeBitField::Bars3DChangeBitField()
    self._noteCreation(Bars3DChangeBitField, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN20Bars3DChangeBitFieldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Bars3DChangeBitField) -> None:
    """
    Notes what was given, for Qt's
    'Bars3DChangeBitField::Bars3DChangeBitField(const Bars3DChangeBitField
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3dchangebitfield.html#Bars3DChangeBitField

    Parameters
    ----------

    other : Bars3DChangeBitField
      Passed on as a value: Qt reads the C++ Bars3DChangeBitField, which
      stays Python's own.
    """
    #  Bars3DChangeBitField::Bars3DChangeBitField(const Bars3DChangeBitField
    #      &other)
    self._noteCreation(Bars3DChangeBitField, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN20Bars3DChangeBitFieldC1ERKS_',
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
