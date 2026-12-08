"""
RequiredProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means RequiredProperties to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class RequiredProperties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's RequiredProperties: a plain Python object standing in
  front of one C++ RequiredProperties.

  C++ hands a RequiredProperties around as a copy, so every C++
  RequiredProperties behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's RequiredProperties yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'RequiredProperties::~RequiredProperties()': the destructor: Python
    removes its C++ RequiredProperties by it, and has no other use for it.

  What to expect
  --------------

  - The C++ RequiredProperties is created at the first use, not by
    'RequiredProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a RequiredProperties back gives a copy the ritual made
    for Python, in a new cute RequiredProperties.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'RequiredProperties'

  #  Qt's '~RequiredProperties()'. Naming it makes this a value class: Python
  #  owns every C++ RequiredProperties behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18RequiredPropertiesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RequiredProperties:
    """
    Gives a new RequiredProperties made by Qt's copy constructor: a C++
    RequiredProperties of its own, which Python owns, holding what this one
    holds.
    """
    return RequiredProperties(self)

  def __deepcopy__(self, memo: dict) -> RequiredProperties:
    """As '__copy__': C++ copies a RequiredProperties whole."""
    return RequiredProperties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'RequiredProperties::RequiredProperties()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/requiredproperties.html#RequiredProperties
    """
    #  RequiredProperties::RequiredProperties()
    self._noteCreation(RequiredProperties, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18RequiredPropertiesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RequiredProperties) -> None:
    """
    Notes what was given, for Qt's
    'RequiredProperties::RequiredProperties(const RequiredProperties
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/requiredproperties.html#RequiredProperties

    Parameters
    ----------

    other : RequiredProperties
      Passed on as a value: Qt reads the C++ RequiredProperties, which stays
      Python's own.
    """
    #  RequiredProperties::RequiredProperties(const RequiredProperties
    #      &other)
    self._noteCreation(RequiredProperties, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18RequiredPropertiesC1ERKS_',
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
