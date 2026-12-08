"""
QConcreteSimplexVariable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qsimplex_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QConcreteSimplexVariable to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QSimplexVariable


class QConcreteSimplexVariable(QSimplexVariable):
  """
  The cute side of Qt's QConcreteSimplexVariable: a plain Python object
  standing in front of one C++ QConcreteSimplexVariable.

  It is built on the cute 'QSimplexVariable', as Qt's
  QConcreteSimplexVariable is built on Qt's QSimplexVariable, and has
  everything that class has.

  C++ hands a QConcreteSimplexVariable around as a copy, so every C++
  QConcreteSimplexVariable behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QConcreteSimplexVariable yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QConcreteSimplexVariable::~QConcreteSimplexVariable()': the
    destructor: Python removes its C++ QConcreteSimplexVariable by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QConcreteSimplexVariable is created at the first use, not by
    'QConcreteSimplexVariable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QConcreteSimplexVariable back gives a copy the ritual
    made for Python, in a new cute QConcreteSimplexVariable.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QConcreteSimplexVariable'

  #  Qt's '~QConcreteSimplexVariable()'. Naming it makes this a value class:
  #  Python owns every C++ QConcreteSimplexVariable behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QConcreteSimplexVariableD1Ev'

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

  def __copy__(self) -> QConcreteSimplexVariable:
    """
    Gives a new QConcreteSimplexVariable made by Qt's copy constructor: a C++
    QConcreteSimplexVariable of its own, which Python owns, holding what this
    one holds.
    """
    return QConcreteSimplexVariable(self)

  def __deepcopy__(self, memo: dict) -> QConcreteSimplexVariable:
    """As '__copy__': C++ copies a QConcreteSimplexVariable whole."""
    return QConcreteSimplexVariable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QConcreteSimplexVariable::QConcreteSimplexVariable()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qconcretesimplexvariable.html
    """
    #  QConcreteSimplexVariable::QConcreteSimplexVariable()
    self._noteCreation(QConcreteSimplexVariable, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN24QConcreteSimplexVariableC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QConcreteSimplexVariable) -> None:
    """
    Notes what was given, for Qt's
    'QConcreteSimplexVariable::QConcreteSimplexVariable(const
    QConcreteSimplexVariable &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qconcretesimplexvariable.html

    Parameters
    ----------

    other : QConcreteSimplexVariable
      Passed on as a value: Qt reads the C++ QConcreteSimplexVariable, which
      stays Python's own.
    """
    #  QConcreteSimplexVariable::QConcreteSimplexVariable(const
    #      QConcreteSimplexVariable &other)
    self._noteCreation(QConcreteSimplexVariable, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN24QConcreteSimplexVariableC1ERKS_',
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
