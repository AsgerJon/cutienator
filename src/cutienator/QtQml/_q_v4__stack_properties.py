"""
QV4::StackProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4stacklimits_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::StackProperties to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class StackProperties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::StackProperties: a plain Python object standing
  in front of one C++ QV4::StackProperties.

  C++ hands a QV4::StackProperties around as a copy, so every C++
  QV4::StackProperties behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::StackProperties yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::StackProperties::~StackProperties()': the destructor: Python
    removes its C++ QV4::StackProperties by it, and has no other use for it.
  - Qt's 'reads the data member const void * QV4::StackProperties::base':
    gives 'void', which has no cute class yet.
  - Qt's 'reads the data member const void *
    QV4::StackProperties::softLimit': gives 'void', which has no cute class
    yet.
  - Qt's 'reads the data member const void *
    QV4::StackProperties::hardLimit': gives 'void', which has no cute class
    yet.

  What to expect
  --------------

  - The C++ QV4::StackProperties is created at the first use, not by
    'QV4::StackProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::StackProperties back gives a copy the ritual
    made for Python, in a new cute QV4::StackProperties.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::StackProperties'

  #  Qt's '~QV4::StackProperties()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::StackProperties behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV415StackPropertiesD1Ev'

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

  def __copy__(self) -> StackProperties:
    """
    Gives a new QV4::StackProperties made by Qt's copy constructor: a C++
    QV4::StackProperties of its own, which Python owns, holding what this one
    holds.
    """
    return StackProperties(self)

  def __deepcopy__(self, memo: dict) -> StackProperties:
    """As '__copy__': C++ copies a QV4::StackProperties whole."""
    return StackProperties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::StackProperties::StackProperties()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-stackproperties.html#StackProperties
    """
    #  QV4::StackProperties::StackProperties()
    self._noteCreation(StackProperties, lambda: Rituals.call(
        'ritual_ZN3QV415StackPropertiesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: StackProperties) -> None:
    """
    Notes what was given, for Qt's
    'QV4::StackProperties::StackProperties(const QV4::StackProperties
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-stackproperties.html#StackProperties

    Parameters
    ----------

    other : StackProperties
      Passed on as a value: Qt reads the C++ QV4::StackProperties, which
      stays Python's own.
    """
    #  QV4::StackProperties::StackProperties(const QV4::StackProperties
    #      &other)
    self._noteCreation(StackProperties, lambda: Rituals.call(
        'ritual_ZN3QV415StackPropertiesC1ERKS0_', self._valueOf(other),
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
