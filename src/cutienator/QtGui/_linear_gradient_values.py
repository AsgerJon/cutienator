"""
LinearGradientValues binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means LinearGradientValues to be private: it declares the class in a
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


class LinearGradientValues(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's LinearGradientValues: a plain Python object standing
  in front of one C++ LinearGradientValues.

  C++ hands a LinearGradientValues around as a copy, so every C++
  LinearGradientValues behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's LinearGradientValues yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's LinearGradientValues
  that Python can read are attributes, 4 in all: 'dx', 'dy', 'l', 'off'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'LinearGradientValues::~LinearGradientValues()': the destructor:
    Python removes its C++ LinearGradientValues by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ LinearGradientValues is created at the first use, not by
    'LinearGradientValues(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a LinearGradientValues back gives a copy the ritual
    made for Python, in a new cute LinearGradientValues.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'LinearGradientValues'

  #  Qt's '~LinearGradientValues()'. Naming it makes this a value class:
  #  Python owns every C++ LinearGradientValues behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20LinearGradientValuesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's LinearGradientValues, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  dx = Field()
  dy = Field()
  l = Field()
  off = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dx.GET
  def _getDx(self) -> float:
    """
    Reads Qt's data member 'qreal LinearGradientValues::dx'.
    """
    #  reads the data member qreal LinearGradientValues::dx
    return self.uglySide.call('ritual_get_20LinearGradientValues2dx')

  @dy.GET
  def _getDy(self) -> float:
    """
    Reads Qt's data member 'qreal LinearGradientValues::dy'.
    """
    #  reads the data member qreal LinearGradientValues::dy
    return self.uglySide.call('ritual_get_20LinearGradientValues2dy')

  @l.GET
  def _getL(self) -> float:
    """
    Reads Qt's data member 'qreal LinearGradientValues::l'.
    """
    #  reads the data member qreal LinearGradientValues::l
    return self.uglySide.call('ritual_get_20LinearGradientValues1l')

  @off.GET
  def _getOff(self) -> float:
    """
    Reads Qt's data member 'qreal LinearGradientValues::off'.
    """
    #  reads the data member qreal LinearGradientValues::off
    return self.uglySide.call('ritual_get_20LinearGradientValues3off')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dx.SET
  def _setDx(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LinearGradientValues::dx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dx', value, int, float)
    #  writes the data member qreal LinearGradientValues::dx
    self.uglySide.call('ritual_set_20LinearGradientValues2dx', value)

  @dy.SET
  def _setDy(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LinearGradientValues::dy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dy', value, int, float)
    #  writes the data member qreal LinearGradientValues::dy
    self.uglySide.call('ritual_set_20LinearGradientValues2dy', value)

  @l.SET
  def _setL(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LinearGradientValues::l'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('l', value, int, float)
    #  writes the data member qreal LinearGradientValues::l
    self.uglySide.call('ritual_set_20LinearGradientValues1l', value)

  @off.SET
  def _setOff(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LinearGradientValues::off'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('off', value, int, float)
    #  writes the data member qreal LinearGradientValues::off
    self.uglySide.call('ritual_set_20LinearGradientValues3off', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> LinearGradientValues:
    """
    Gives a new LinearGradientValues made by Qt's copy constructor: a C++
    LinearGradientValues of its own, which Python owns, holding what this one
    holds.
    """
    return LinearGradientValues(self)

  def __deepcopy__(self, memo: dict) -> LinearGradientValues:
    """As '__copy__': C++ copies a LinearGradientValues whole."""
    return LinearGradientValues(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'LinearGradientValues::LinearGradientValues()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/lineargradientvalues.html#LinearGradientValues
    """
    #  LinearGradientValues::LinearGradientValues()
    self._noteCreation(LinearGradientValues, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20LinearGradientValuesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: LinearGradientValues) -> None:
    """
    Notes what was given, for Qt's
    'LinearGradientValues::LinearGradientValues(const LinearGradientValues
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/lineargradientvalues.html#LinearGradientValues

    Parameters
    ----------

    other : LinearGradientValues
      Passed on as a value: Qt reads the C++ LinearGradientValues, which
      stays Python's own.
    """
    #  LinearGradientValues::LinearGradientValues(const LinearGradientValues
    #      &other)
    self._noteCreation(LinearGradientValues, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20LinearGradientValuesC1ERKS_',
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
