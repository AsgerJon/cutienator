"""
QQmlLocaleEnums binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlMeta/6.12.0/QtQmlMeta/private/qqmllocaleenums_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlLocaleEnums to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtQml import QQmlLocale


class QQmlLocaleEnums(QQmlLocale):
  """
  The cute side of Qt's QQmlLocaleEnums: a plain Python object standing in
  front of one C++ QQmlLocaleEnums.

  It is built on the cute 'QQmlLocale', as Qt's QQmlLocaleEnums is built on
  Qt's QQmlLocale, and has everything that class has.

  C++ hands a QQmlLocaleEnums around as a copy, so every C++ QQmlLocaleEnums
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlLocaleEnums yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlLocaleEnums::~QQmlLocaleEnums()': the destructor: Python
    removes its C++ QQmlLocaleEnums by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlLocaleEnums is created at the first use, not by
    'QQmlLocaleEnums(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlLocaleEnums back gives a copy the ritual made for
    Python, in a new cute QQmlLocaleEnums.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlLocaleEnums'

  #  Qt's '~QQmlLocaleEnums()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlLocaleEnums behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QQmlLocaleEnumsD1Ev'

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

  def __copy__(self) -> QQmlLocaleEnums:
    """
    Gives a new QQmlLocaleEnums made by Qt's copy constructor: a C++
    QQmlLocaleEnums of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlLocaleEnums(self)

  def __deepcopy__(self, memo: dict) -> QQmlLocaleEnums:
    """As '__copy__': C++ copies a QQmlLocaleEnums whole."""
    return QQmlLocaleEnums(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlLocaleEnums::QQmlLocaleEnums()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmllocaleenums.html#QQmlLocaleEnums
    """
    #  QQmlLocaleEnums::QQmlLocaleEnums()
    self._noteCreation(QQmlLocaleEnums, lambda: Rituals.callFrom(
        'QtQmlMeta', 'ritual_ZN15QQmlLocaleEnumsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlLocaleEnums) -> None:
    """
    Notes what was given, for Qt's 'QQmlLocaleEnums::QQmlLocaleEnums(const
    QQmlLocaleEnums &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmllocaleenums.html#QQmlLocaleEnums

    Parameters
    ----------

    other : QQmlLocaleEnums
      Passed on as a value: Qt reads the C++ QQmlLocaleEnums, which stays
      Python's own.
    """
    #  QQmlLocaleEnums::QQmlLocaleEnums(const QQmlLocaleEnums &other)
    self._noteCreation(QQmlLocaleEnums, lambda: Rituals.callFrom(
        'QtQmlMeta', 'ritual_ZN15QQmlLocaleEnumsC1ERKS_',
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
