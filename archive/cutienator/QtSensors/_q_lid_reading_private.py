"""
QLidReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qlidsensor_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QLidReadingPrivate to be private: it declares the class in a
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


class QLidReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLidReadingPrivate: a plain Python object standing in
  front of one C++ QLidReadingPrivate.

  C++ hands a QLidReadingPrivate around as a copy, so every C++
  QLidReadingPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QLidReadingPrivate yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QLidReadingPrivate that
  Python can read are attributes, 2 in all: 'backLidClosed',
  'frontLidClosed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLidReadingPrivate::~QLidReadingPrivate()': the destructor: Python
    removes its C++ QLidReadingPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QLidReadingPrivate is created at the first use, not by
    'QLidReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLidReadingPrivate back gives a copy the ritual made
    for Python, in a new cute QLidReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLidReadingPrivate'

  #  Qt's '~QLidReadingPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QLidReadingPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QLidReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLidReadingPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  backLidClosed = Field()
  frontLidClosed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @backLidClosed.GET
  def _getBackLidClosed(self) -> bool:
    """
    Reads Qt's data member 'bool QLidReadingPrivate::backLidClosed'.
    """
    #  reads the data member bool QLidReadingPrivate::backLidClosed
    return self.uglySide.call(
        'ritual_get_18QLidReadingPrivate13backLidClosed',
    )

  @frontLidClosed.GET
  def _getFrontLidClosed(self) -> bool:
    """
    Reads Qt's data member 'bool QLidReadingPrivate::frontLidClosed'.
    """
    #  reads the data member bool QLidReadingPrivate::frontLidClosed
    return self.uglySide.call(
        'ritual_get_18QLidReadingPrivate14frontLidClosed',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @backLidClosed.SET
  def _setBackLidClosed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLidReadingPrivate::backLidClosed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('backLidClosed', value, bool)
    #  writes the data member bool QLidReadingPrivate::backLidClosed
    self.uglySide.call(
        'ritual_set_18QLidReadingPrivate13backLidClosed', value,
    )

  @frontLidClosed.SET
  def _setFrontLidClosed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLidReadingPrivate::frontLidClosed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('frontLidClosed', value, bool)
    #  writes the data member bool QLidReadingPrivate::frontLidClosed
    self.uglySide.call(
        'ritual_set_18QLidReadingPrivate14frontLidClosed', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLidReadingPrivate:
    """
    Gives a new QLidReadingPrivate made by Qt's copy constructor: a C++
    QLidReadingPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QLidReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QLidReadingPrivate:
    """As '__copy__': C++ copies a QLidReadingPrivate whole."""
    return QLidReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QLidReadingPrivate::QLidReadingPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlidreadingprivate.html#QLidReadingPrivate
    """
    #  QLidReadingPrivate::QLidReadingPrivate()
    self._noteCreation(QLidReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN18QLidReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLidReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QLidReadingPrivate::QLidReadingPrivate(const QLidReadingPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlidreadingprivate.html#QLidReadingPrivate

    Parameters
    ----------

    other : QLidReadingPrivate
      Passed on as a value: Qt reads the C++ QLidReadingPrivate, which stays
      Python's own.
    """
    #  QLidReadingPrivate::QLidReadingPrivate(const QLidReadingPrivate
    #      &other)
    self._noteCreation(QLidReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN18QLidReadingPrivateC1ERKS_',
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
