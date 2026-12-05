"""
QEventPointDerived binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QEventPointDerived to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtGui import QEventPoint


class QEventPointDerived(QEventPoint):
  """
  The cute side of Qt's QEventPointDerived: a plain Python object standing in
  front of one C++ QEventPointDerived.

  It is built on the cute 'QEventPoint', as Qt's QEventPointDerived is built
  on Qt's QEventPoint, and has everything that class has.

  C++ hands a QEventPointDerived around as a copy, so every C++
  QEventPointDerived behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QEventPointDerived yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QEventPointDerived::~QEventPointDerived()': the destructor: Python
    removes its C++ QEventPointDerived by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QEventPointDerived is created at the first use, not by
    'QEventPointDerived(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QEventPointDerived back gives a copy the ritual made
    for Python, in a new cute QEventPointDerived.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEventPointDerived'

  #  Qt's '~QEventPointDerived()'. Naming it makes this a value class: Python
  #  owns every C++ QEventPointDerived behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QEventPointDerivedD1Ev'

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

  def __copy__(self) -> QEventPointDerived:
    """
    Gives a new QEventPointDerived made by Qt's copy constructor: a C++
    QEventPointDerived of its own, which Python owns, holding what this one
    holds.
    """
    return QEventPointDerived(self)

  def __deepcopy__(self, memo: dict) -> QEventPointDerived:
    """As '__copy__': C++ copies a QEventPointDerived whole."""
    return QEventPointDerived(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QEventPointDerived::QEventPointDerived()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventpointderived.html#QEventPointDerived
    """
    #  QEventPointDerived::QEventPointDerived()
    self._noteCreation(QEventPointDerived, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QEventPointDerivedC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QEventPointDerived) -> None:
    """
    Notes what was given, for Qt's
    'QEventPointDerived::QEventPointDerived(const QEventPointDerived
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventpointderived.html#QEventPointDerived

    Parameters
    ----------

    other : QEventPointDerived
      Passed on as a value: Qt reads the C++ QEventPointDerived, which stays
      Python's own.
    """
    #  QEventPointDerived::QEventPointDerived(const QEventPointDerived
    #      &other)
    self._noteCreation(QEventPointDerived, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QEventPointDerivedC1ERKS_',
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
