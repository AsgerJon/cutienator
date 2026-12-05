"""
DecodedArchRequirements binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qplugin_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means DecodedArchRequirements to be private: it declares the class in a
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


class DecodedArchRequirements(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DecodedArchRequirements: a plain Python object
  standing in front of one C++ DecodedArchRequirements.

  C++ hands a DecodedArchRequirements around as a copy, so every C++
  DecodedArchRequirements behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's DecodedArchRequirements that has a ritual and that
  Python can call so far, 1 name in all: '__eq__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  DecodedArchRequirements that Python can read are attributes, 2 in all:
  'level', 'isDebug'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DecodedArchRequirements::~DecodedArchRequirements()': the
    destructor: Python removes its C++ DecodedArchRequirements by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ DecodedArchRequirements is created at the first use, not by
    'DecodedArchRequirements(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a DecodedArchRequirements back gives a copy the ritual
    made for Python, in a new cute DecodedArchRequirements.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DecodedArchRequirements'

  #  Qt's '~DecodedArchRequirements()'. Naming it makes this a value class:
  #  Python owns every C++ DecodedArchRequirements behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12_GLOBAL__N_123DecodedArchRequirementsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DecodedArchRequirements, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  level = Field()
  isDebug = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @level.GET
  def _getLevel(self) -> int:
    """
    Reads Qt's data member 'quint8 DecodedArchRequirements::level'.
    """
    #  reads the data member quint8 DecodedArchRequirements::level
    return self.uglySide.call(
        'ritual_get_12_GLOBAL__N_123DecodedArchRequirements5level',
    )

  @isDebug.GET
  def _getIsDebug(self) -> bool:
    """
    Reads Qt's data member 'bool DecodedArchRequirements::isDebug'.
    """
    #  reads the data member bool DecodedArchRequirements::isDebug
    return self.uglySide.call(
        'ritual_get_12_GLOBAL__N_123DecodedArchRequirements7isDebug',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @level.SET
  def _setLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 DecodedArchRequirements::level'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('level', value, int)
    #  writes the data member quint8 DecodedArchRequirements::level
    self.uglySide.call(
        'ritual_set_12_GLOBAL__N_123DecodedArchRequirements5level', value,
    )

  @isDebug.SET
  def _setIsDebug(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DecodedArchRequirements::isDebug'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isDebug', value, bool)
    #  writes the data member bool DecodedArchRequirements::isDebug
    self.uglySide.call(
        'ritual_set_12_GLOBAL__N_123DecodedArchRequirements7isDebug', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DecodedArchRequirements:
    """
    Gives a new DecodedArchRequirements made by Qt's copy constructor: a C++
    DecodedArchRequirements of its own, which Python owns, holding what this
    one holds.
    """
    return DecodedArchRequirements(self)

  def __deepcopy__(self, memo: dict) -> DecodedArchRequirements:
    """As '__copy__': C++ copies a DecodedArchRequirements whole."""
    return DecodedArchRequirements(self)

  @overload(THIS)
  def __eq__(self, r2: DecodedArchRequirements) -> bool:
    """
    Calls Qt's 'bool operator==(DecodedArchRequirements r1,
    DecodedArchRequirements r2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/decodedarchrequirements.html#operator==

    Parameters
    ----------

    r2 : DecodedArchRequirements
      Passed on as a value: Qt reads the C++ DecodedArchRequirements, which
      stays Python's own.
    """
    #  bool operator==(DecodedArchRequirements r1, DecodedArchRequirements
    #      r2)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN12_GLOBAL__N_1eqENS_23DecodedArchRequirementsES0_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(r2),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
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
    Notes what was given, for Qt's
    'DecodedArchRequirements::DecodedArchRequirements()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/decodedarchrequirements.html
    """
    #  DecodedArchRequirements::DecodedArchRequirements()
    self._noteCreation(DecodedArchRequirements, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12_GLOBAL__N_123DecodedArchRequirementsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DecodedArchRequirements) -> None:
    """
    Notes what was given, for Qt's
    'DecodedArchRequirements::DecodedArchRequirements(const
    DecodedArchRequirements &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/decodedarchrequirements.html

    Parameters
    ----------

    other : DecodedArchRequirements
      Passed on as a value: Qt reads the C++ DecodedArchRequirements, which
      stays Python's own.
    """
    #  DecodedArchRequirements::DecodedArchRequirements(const
    #      DecodedArchRequirements &other)
    self._noteCreation(DecodedArchRequirements, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12_GLOBAL__N_123DecodedArchRequirementsC1ERKS0_',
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
