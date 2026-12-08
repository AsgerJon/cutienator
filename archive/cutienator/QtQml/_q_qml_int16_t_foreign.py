"""
QQmlInt16TForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlInt16TForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQmlInt16TForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlInt16TForeign: a plain Python object standing in
  front of one C++ QQmlInt16TForeign.

  C++ hands a QQmlInt16TForeign around as a copy, so every C++
  QQmlInt16TForeign behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlInt16TForeign yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlInt16TForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'QQmlInt16TForeign::~QQmlInt16TForeign()': the destructor: Python
    removes its C++ QQmlInt16TForeign by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlInt16TForeign is created at the first use, not by
    'QQmlInt16TForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlInt16TForeign back gives a copy the ritual made
    for Python, in a new cute QQmlInt16TForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlInt16TForeign'

  #  Qt's '~QQmlInt16TForeign()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlInt16TForeign behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QQmlInt16TForeignD1Ev'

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

  def __copy__(self) -> QQmlInt16TForeign:
    """
    Gives a new QQmlInt16TForeign made by Qt's copy constructor: a C++
    QQmlInt16TForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlInt16TForeign(self)

  def __deepcopy__(self, memo: dict) -> QQmlInt16TForeign:
    """As '__copy__': C++ copies a QQmlInt16TForeign whole."""
    return QQmlInt16TForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlInt16TForeign::QQmlInt16TForeign()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlint16tforeign.html#QQmlInt16TForeign
    """
    #  QQmlInt16TForeign::QQmlInt16TForeign()
    self._noteCreation(QQmlInt16TForeign, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlInt16TForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlInt16TForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlInt16TForeign::QQmlInt16TForeign(const QQmlInt16TForeign &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlint16tforeign.html#QQmlInt16TForeign

    Parameters
    ----------

    other : QQmlInt16TForeign
      Passed on as a value: Qt reads the C++ QQmlInt16TForeign, which stays
      Python's own.
    """
    #  QQmlInt16TForeign::QQmlInt16TForeign(const QQmlInt16TForeign &other)
    self._noteCreation(QQmlInt16TForeign, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlInt16TForeignC1ERKS_', self._valueOf(other),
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
