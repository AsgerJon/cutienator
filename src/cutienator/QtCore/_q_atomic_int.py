"""
QAtomicInt binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qatomic.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAtomicInt(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAtomicInt: a plain Python object standing in front
  of one C++ QAtomicInt.

  C++ hands a QAtomicInt around as a copy, so every C++ QAtomicInt behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QAtomicInt yet. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAtomicInt::~QAtomicInt()': the destructor: Python removes its C++
    QAtomicInt by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QAtomicInt is created by 'QAtomicInt(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAtomicInt back gives a copy the ritual made for
    Python, in a new cute QAtomicInt.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAtomicInt'

  #  What C++ makes a QAtomicInt of, unasked, where a QAtomicInt is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QAtomicInt is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QAtomicInt()'. Naming it makes this a value class: Python owns
  #  every C++ QAtomicInt behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QAtomicIntD1Ev'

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

  def __copy__(self) -> QAtomicInt:
    """
    Gives a new QAtomicInt made by Qt's copy constructor: a C++ QAtomicInt of
    its own, which Python owns, holding what this one holds.
    """
    return QAtomicInt(self)

  def __deepcopy__(self, memo: dict) -> QAtomicInt:
    """As '__copy__': C++ copies a QAtomicInt whole."""
    return QAtomicInt(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  def __init__(self, value: int = 0) -> None:
    """
    Notes what was given, for Qt's 'QAtomicInt::QAtomicInt(int value)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qatomicint.html#QAtomicInt

    Parameters
    ----------

    value : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QAtomicInt::QAtomicInt(int value)
    self._noteCreation(QAtomicInt, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QAtomicIntC1Ei', value,
    ))

  @overload(THIS)
  def __init__(self, other: QAtomicInt) -> None:
    """
    Calls Qt's 'QAtomicInt::QAtomicInt(const QAtomicInt &other)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qatomicint.html#QAtomicInt

    Parameters
    ----------

    other : QAtomicInt
      Passed on as a value: Qt reads the C++ QAtomicInt, which stays Python's
      own.
    """
    #  QAtomicInt::QAtomicInt(const QAtomicInt &other)
    self._noteCreation(QAtomicInt, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QAtomicIntC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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
