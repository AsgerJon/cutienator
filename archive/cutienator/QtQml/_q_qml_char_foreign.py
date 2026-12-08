"""
QQmlCharForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlCharForeign to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQmlCharForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlCharForeign: a plain Python object standing in
  front of one C++ QQmlCharForeign.

  C++ hands a QQmlCharForeign around as a copy, so every C++ QQmlCharForeign
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlCharForeign yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlCharForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'QQmlCharForeign::~QQmlCharForeign()': the destructor: Python
    removes its C++ QQmlCharForeign by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlCharForeign is created at the first use, not by
    'QQmlCharForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlCharForeign back gives a copy the ritual made for
    Python, in a new cute QQmlCharForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlCharForeign'

  #  Qt's '~QQmlCharForeign()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlCharForeign behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QQmlCharForeignD1Ev'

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

  def __copy__(self) -> QQmlCharForeign:
    """
    Gives a new QQmlCharForeign made by Qt's copy constructor: a C++
    QQmlCharForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlCharForeign(self)

  def __deepcopy__(self, memo: dict) -> QQmlCharForeign:
    """As '__copy__': C++ copies a QQmlCharForeign whole."""
    return QQmlCharForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlCharForeign::QQmlCharForeign()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcharforeign.html#QQmlCharForeign
    """
    #  QQmlCharForeign::QQmlCharForeign()
    self._noteCreation(QQmlCharForeign, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN15QQmlCharForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlCharForeign) -> None:
    """
    Notes what was given, for Qt's 'QQmlCharForeign::QQmlCharForeign(const
    QQmlCharForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcharforeign.html#QQmlCharForeign

    Parameters
    ----------

    other : QQmlCharForeign
      Passed on as a value: Qt reads the C++ QQmlCharForeign, which stays
      Python's own.
    """
    #  QQmlCharForeign::QQmlCharForeign(const QQmlCharForeign &other)
    self._noteCreation(QQmlCharForeign, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN15QQmlCharForeignC1ERKS_', self._valueOf(other),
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
