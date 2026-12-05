"""
RadialGradientValues binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means RadialGradientValues to be private: it declares the class in a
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


class RadialGradientValues(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's RadialGradientValues: a plain Python object standing
  in front of one C++ RadialGradientValues.

  C++ hands a RadialGradientValues around as a copy, so every C++
  RadialGradientValues behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's RadialGradientValues yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's RadialGradientValues
  that Python can read are attributes, 6 in all: 'dx', 'dy', 'dr', 'sqrfr',
  'a', 'extended'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'RadialGradientValues::~RadialGradientValues()': the destructor:
    Python removes its C++ RadialGradientValues by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ RadialGradientValues is created at the first use, not by
    'RadialGradientValues(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a RadialGradientValues back gives a copy the ritual
    made for Python, in a new cute RadialGradientValues.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'RadialGradientValues'

  #  Qt's '~RadialGradientValues()'. Naming it makes this a value class:
  #  Python owns every C++ RadialGradientValues behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20RadialGradientValuesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's RadialGradientValues, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  dx = Field()
  dy = Field()
  dr = Field()
  sqrfr = Field()
  a = Field()
  extended = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dx.GET
  def _getDx(self) -> float:
    """
    Reads Qt's data member 'qreal RadialGradientValues::dx'.
    """
    #  reads the data member qreal RadialGradientValues::dx
    return self.uglySide.call('ritual_get_20RadialGradientValues2dx')

  @dy.GET
  def _getDy(self) -> float:
    """
    Reads Qt's data member 'qreal RadialGradientValues::dy'.
    """
    #  reads the data member qreal RadialGradientValues::dy
    return self.uglySide.call('ritual_get_20RadialGradientValues2dy')

  @dr.GET
  def _getDr(self) -> float:
    """
    Reads Qt's data member 'qreal RadialGradientValues::dr'.
    """
    #  reads the data member qreal RadialGradientValues::dr
    return self.uglySide.call('ritual_get_20RadialGradientValues2dr')

  @sqrfr.GET
  def _getSqrfr(self) -> float:
    """
    Reads Qt's data member 'qreal RadialGradientValues::sqrfr'.
    """
    #  reads the data member qreal RadialGradientValues::sqrfr
    return self.uglySide.call('ritual_get_20RadialGradientValues5sqrfr')

  @a.GET
  def _getA(self) -> float:
    """
    Reads Qt's data member 'qreal RadialGradientValues::a'.
    """
    #  reads the data member qreal RadialGradientValues::a
    return self.uglySide.call('ritual_get_20RadialGradientValues1a')

  @extended.GET
  def _getExtended(self) -> bool:
    """
    Reads Qt's data member 'bool RadialGradientValues::extended'.
    """
    #  reads the data member bool RadialGradientValues::extended
    return self.uglySide.call('ritual_get_20RadialGradientValues8extended')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dx.SET
  def _setDx(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal RadialGradientValues::dx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dx', value, int, float)
    #  writes the data member qreal RadialGradientValues::dx
    self.uglySide.call('ritual_set_20RadialGradientValues2dx', value)

  @dy.SET
  def _setDy(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal RadialGradientValues::dy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dy', value, int, float)
    #  writes the data member qreal RadialGradientValues::dy
    self.uglySide.call('ritual_set_20RadialGradientValues2dy', value)

  @dr.SET
  def _setDr(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal RadialGradientValues::dr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dr', value, int, float)
    #  writes the data member qreal RadialGradientValues::dr
    self.uglySide.call('ritual_set_20RadialGradientValues2dr', value)

  @sqrfr.SET
  def _setSqrfr(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal RadialGradientValues::sqrfr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('sqrfr', value, int, float)
    #  writes the data member qreal RadialGradientValues::sqrfr
    self.uglySide.call('ritual_set_20RadialGradientValues5sqrfr', value)

  @a.SET
  def _setA(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal RadialGradientValues::a'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('a', value, int, float)
    #  writes the data member qreal RadialGradientValues::a
    self.uglySide.call('ritual_set_20RadialGradientValues1a', value)

  @extended.SET
  def _setExtended(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool RadialGradientValues::extended'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('extended', value, bool)
    #  writes the data member bool RadialGradientValues::extended
    self.uglySide.call('ritual_set_20RadialGradientValues8extended', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RadialGradientValues:
    """
    Gives a new RadialGradientValues made by Qt's copy constructor: a C++
    RadialGradientValues of its own, which Python owns, holding what this one
    holds.
    """
    return RadialGradientValues(self)

  def __deepcopy__(self, memo: dict) -> RadialGradientValues:
    """As '__copy__': C++ copies a RadialGradientValues whole."""
    return RadialGradientValues(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'RadialGradientValues::RadialGradientValues()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/radialgradientvalues.html#RadialGradientValues
    """
    #  RadialGradientValues::RadialGradientValues()
    self._noteCreation(RadialGradientValues, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20RadialGradientValuesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RadialGradientValues) -> None:
    """
    Notes what was given, for Qt's
    'RadialGradientValues::RadialGradientValues(const RadialGradientValues
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/radialgradientvalues.html#RadialGradientValues

    Parameters
    ----------

    other : RadialGradientValues
      Passed on as a value: Qt reads the C++ RadialGradientValues, which
      stays Python's own.
    """
    #  RadialGradientValues::RadialGradientValues(const RadialGradientValues
    #      &other)
    self._noteCreation(RadialGradientValues, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20RadialGradientValuesC1ERKS_',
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
