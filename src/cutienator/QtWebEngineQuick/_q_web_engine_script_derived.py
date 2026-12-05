"""
QWebEngineScriptDerived binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineScriptDerived to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtWebEngineCore import QWebEngineScript


class QWebEngineScriptDerived(QWebEngineScript):
  """
  The cute side of Qt's QWebEngineScriptDerived: a plain Python object
  standing in front of one C++ QWebEngineScriptDerived.

  It is built on the cute 'QWebEngineScript', as Qt's QWebEngineScriptDerived
  is built on Qt's QWebEngineScript, and has everything that class has.

  C++ hands a QWebEngineScriptDerived around as a copy, so every C++
  QWebEngineScriptDerived behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QWebEngineScriptDerived yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineScriptDerived::~QWebEngineScriptDerived()': the
    destructor: Python removes its C++ QWebEngineScriptDerived by it, and has
    no other use for it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QWebEngineScriptDerived is created at the first use, not by
    'QWebEngineScriptDerived(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineScriptDerived back gives a copy the ritual
    made for Python, in a new cute QWebEngineScriptDerived.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineScriptDerived'

  #  Qt's '~QWebEngineScriptDerived()'. Naming it makes this a value class:
  #  Python owns every C++ QWebEngineScriptDerived behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QWebEngineScriptDerivedD1Ev'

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

  def __copy__(self) -> QWebEngineScriptDerived:
    """
    Gives a new QWebEngineScriptDerived made by Qt's copy constructor: a C++
    QWebEngineScriptDerived of its own, which Python owns, holding what this
    one holds.
    """
    return QWebEngineScriptDerived(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineScriptDerived:
    """As '__copy__': C++ copies a QWebEngineScriptDerived whole."""
    return QWebEngineScriptDerived(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineScriptDerived::QWebEngineScriptDerived()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginescriptderived.html
    """
    #  QWebEngineScriptDerived::QWebEngineScriptDerived()
    self._noteCreation(QWebEngineScriptDerived, lambda: Rituals.callFrom(
        'QtWebEngineQuick', 'ritual_ZN23QWebEngineScriptDerivedC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QWebEngineScriptDerived) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineScriptDerived::QWebEngineScriptDerived(const
    QWebEngineScriptDerived &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginescriptderived.html

    Parameters
    ----------

    other : QWebEngineScriptDerived
      Passed on as a value: Qt reads the C++ QWebEngineScriptDerived, which
      stays Python's own.
    """
    #  QWebEngineScriptDerived::QWebEngineScriptDerived(const
    #      QWebEngineScriptDerived &other)
    self._noteCreation(QWebEngineScriptDerived, lambda: Rituals.callFrom(
        'QtWebEngineQuick', 'ritual_ZN23QWebEngineScriptDerivedC1ERKS_',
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
