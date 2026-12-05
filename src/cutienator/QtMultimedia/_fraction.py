"""
Fraction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qmultimediautils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Fraction to be private: it declares the class in a header it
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


class Fraction(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Fraction: a plain Python object standing in front of
  one C++ Fraction.

  C++ hands a Fraction around as a copy, so every C++ Fraction behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Fraction yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's Fraction that Python can read are
  attributes, 2 in all: 'numerator', 'denominator'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Fraction::~Fraction()': the destructor: Python removes its C++
    Fraction by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Fraction is created at the first use, not by 'Fraction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Fraction back gives a copy the ritual made for
    Python, in a new cute Fraction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Fraction'

  #  Qt's '~Fraction()'. Naming it makes this a value class: Python owns
  #  every C++ Fraction behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8FractionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Fraction, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  numerator = Field()
  denominator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @numerator.GET
  def _getNumerator(self) -> int:
    """
    Reads Qt's data member 'int Fraction::numerator'.
    """
    #  reads the data member int Fraction::numerator
    return self.uglySide.call('ritual_get_8Fraction9numerator')

  @denominator.GET
  def _getDenominator(self) -> int:
    """
    Reads Qt's data member 'int Fraction::denominator'.
    """
    #  reads the data member int Fraction::denominator
    return self.uglySide.call('ritual_get_8Fraction11denominator')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @numerator.SET
  def _setNumerator(self, value: int) -> None:
    """
    Writes Qt's data member 'int Fraction::numerator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('numerator', value, int)
    #  writes the data member int Fraction::numerator
    self.uglySide.call('ritual_set_8Fraction9numerator', value)

  @denominator.SET
  def _setDenominator(self, value: int) -> None:
    """
    Writes Qt's data member 'int Fraction::denominator'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('denominator', value, int)
    #  writes the data member int Fraction::denominator
    self.uglySide.call('ritual_set_8Fraction11denominator', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Fraction:
    """
    Gives a new Fraction made by Qt's copy constructor: a C++ Fraction of its
    own, which Python owns, holding what this one holds.
    """
    return Fraction(self)

  def __deepcopy__(self, memo: dict) -> Fraction:
    """As '__copy__': C++ copies a Fraction whole."""
    return Fraction(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Fraction::Fraction()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/fraction.html#Fraction
    """
    #  Fraction::Fraction()
    self._noteCreation(Fraction, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN8FractionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Fraction) -> None:
    """
    Notes what was given, for Qt's 'Fraction::Fraction(const Fraction
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/fraction.html#Fraction

    Parameters
    ----------

    other : Fraction
      Passed on as a value: Qt reads the C++ Fraction, which stays Python's
      own.
    """
    #  Fraction::Fraction(const Fraction &other)
    self._noteCreation(Fraction, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN8FractionC1ERKS_', self._valueOf(other),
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
