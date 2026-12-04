"""
WanderData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickwander_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means WanderData to be private: it declares the class in a header it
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
from ..QtCore import QHash


class WanderData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's WanderData: a plain Python object standing in front
  of one C++ WanderData.

  C++ hands a WanderData around as a copy, so every C++ WanderData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's WanderData yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's WanderData that Python can read
  are attributes, 6 in all: 'x_vel', 'y_vel', 'x_peak', 'x_var', 'y_peak',
  'y_var'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'WanderData::~WanderData()': the destructor: Python removes its C++
    WanderData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ WanderData is created at the first use, not by 'WanderData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a WanderData back gives a copy the ritual made for
    Python, in a new cute WanderData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'WanderData'

  #  Qt's '~WanderData()'. Naming it makes this a value class: Python owns
  #  every C++ WanderData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10WanderDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's WanderData, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  x_vel = Field()
  y_vel = Field()
  x_peak = Field()
  x_var = Field()
  y_peak = Field()
  y_var = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x_vel.GET
  def _getX_vel(self) -> float:
    """
    Reads Qt's data member 'qreal WanderData::x_vel'.
    """
    #  reads the data member qreal WanderData::x_vel
    return self.uglySide.call('ritual_get_10WanderData5x_vel')

  @y_vel.GET
  def _getY_vel(self) -> float:
    """
    Reads Qt's data member 'qreal WanderData::y_vel'.
    """
    #  reads the data member qreal WanderData::y_vel
    return self.uglySide.call('ritual_get_10WanderData5y_vel')

  @x_peak.GET
  def _getX_peak(self) -> float:
    """
    Reads Qt's data member 'qreal WanderData::x_peak'.
    """
    #  reads the data member qreal WanderData::x_peak
    return self.uglySide.call('ritual_get_10WanderData6x_peak')

  @x_var.GET
  def _getX_var(self) -> float:
    """
    Reads Qt's data member 'qreal WanderData::x_var'.
    """
    #  reads the data member qreal WanderData::x_var
    return self.uglySide.call('ritual_get_10WanderData5x_var')

  @y_peak.GET
  def _getY_peak(self) -> float:
    """
    Reads Qt's data member 'qreal WanderData::y_peak'.
    """
    #  reads the data member qreal WanderData::y_peak
    return self.uglySide.call('ritual_get_10WanderData6y_peak')

  @y_var.GET
  def _getY_var(self) -> float:
    """
    Reads Qt's data member 'qreal WanderData::y_var'.
    """
    #  reads the data member qreal WanderData::y_var
    return self.uglySide.call('ritual_get_10WanderData5y_var')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x_vel.SET
  def _setX_vel(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal WanderData::x_vel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x_vel', value, int, float)
    #  writes the data member qreal WanderData::x_vel
    self.uglySide.call('ritual_set_10WanderData5x_vel', value)

  @y_vel.SET
  def _setY_vel(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal WanderData::y_vel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y_vel', value, int, float)
    #  writes the data member qreal WanderData::y_vel
    self.uglySide.call('ritual_set_10WanderData5y_vel', value)

  @x_peak.SET
  def _setX_peak(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal WanderData::x_peak'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x_peak', value, int, float)
    #  writes the data member qreal WanderData::x_peak
    self.uglySide.call('ritual_set_10WanderData6x_peak', value)

  @x_var.SET
  def _setX_var(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal WanderData::x_var'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x_var', value, int, float)
    #  writes the data member qreal WanderData::x_var
    self.uglySide.call('ritual_set_10WanderData5x_var', value)

  @y_peak.SET
  def _setY_peak(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal WanderData::y_peak'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y_peak', value, int, float)
    #  writes the data member qreal WanderData::y_peak
    self.uglySide.call('ritual_set_10WanderData6y_peak', value)

  @y_var.SET
  def _setY_var(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal WanderData::y_var'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y_var', value, int, float)
    #  writes the data member qreal WanderData::y_var
    self.uglySide.call('ritual_set_10WanderData5y_var', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> WanderData:
    """
    Gives a new WanderData made by Qt's copy constructor: a C++ WanderData of
    its own, which Python owns, holding what this one holds.
    """
    return WanderData(self)

  def __deepcopy__(self, memo: dict) -> WanderData:
    """As '__copy__': C++ copies a WanderData whole."""
    return WanderData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'WanderData::WanderData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/wanderdata.html#WanderData
    """
    #  WanderData::WanderData()
    self._noteCreation(WanderData, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN10WanderDataC1Ev'))

  @overload(THIS)
  def __init__(self, other: WanderData) -> None:
    """
    Notes what was given, for Qt's 'WanderData::WanderData(const WanderData
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/wanderdata.html#WanderData

    Parameters
    ----------

    other : WanderData
      Passed on as a value: Qt reads the C++ WanderData, which stays Python's
      own.
    """
    #  WanderData::WanderData(const WanderData &other)
    self._noteCreation(WanderData, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN10WanderDataC1ERKS_',
        self._valueOf(other)))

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


#  Qt's 'QHash<int, WanderData *>': the QHash from a number to WanderData,
#  which 'QHash[int, WanderData]' gives. It is completed here, in the file of
#  the class of its values.
QHash.createKind(
    int, WanderData, 'address',
    make='ritual_map_make_QHash_int_WanderData_ptr',
    put='ritual_map_put_QHash_int_WanderData_ptr',
    size='ritual_map_size_QHash_int_WanderData_ptr',
    key='ritual_map_key_QHash_int_WanderData_ptr',
    value='ritual_map_value_QHash_int_WanderData_ptr',
    has='ritual_map_has_QHash_int_WanderData_ptr',
    get='ritual_map_get_QHash_int_WanderData_ptr',
    drop='ritual_map_drop_QHash_int_WanderData_ptr',
)
