"""
Qt::strong_ordering binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcompare.h, Qt 6.12.0. Changes made here are lost, save '__doc__',
#  the class docstring, written by hand on 2026-12-07, and '_isAgainstZero',
#  '__lt__', '__le__', '__gt__', '__ge__', '__eq__', '__ne__', written by
#  hand on 2026-12-23, and '__doc__', written by hand on 2026-12-23, and kept
#  by hand; see bin/dev_tooling/by_hand.txt. The public constants below the
#  class, with _createConstant, are written by hand on 2026-12-08.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ...cute import CuteMixin, MetaCute, WAIT
from ...occult import Rituals
from .. import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class strong_ordering(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt::strong_ordering: a plain Python object standing
  in front of one C++ Qt::strong_ordering.

  C++ hands a Qt::strong_ordering around as a copy, so every C++
  Qt::strong_ordering behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt::strong_ordering that has a ritual and that
  Python can call so far, 2 names in all: '__eq__', '__ne__'; and '__lt__',
  '__le__', '__gt__', '__ge__', by hand, which compare with the number 0
  alone, as 'ordering < 0' in C++. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool operator==(QtPrivate::CompareAgainstLiteralZero a0,
    strong_ordering rhs)': takes in Python what 'bool
    operator==(strong_ordering lhs, QtPrivate::CompareAgainstLiteralZero a1)'
    takes.
  - Qt's 'bool operator!=(QtPrivate::CompareAgainstLiteralZero a0,
    strong_ordering rhs)': takes in Python what 'bool
    operator!=(strong_ordering lhs, QtPrivate::CompareAgainstLiteralZero a1)'
    takes.
  - Qt's 'bool operator<(QtPrivate::CompareAgainstLiteralZero a0,
    strong_ordering rhs)': takes in Python what 'bool
    operator>(strong_ordering lhs, QtPrivate::CompareAgainstLiteralZero a1)'
    takes.
  - Qt's 'bool operator<=(QtPrivate::CompareAgainstLiteralZero a0,
    strong_ordering rhs)': takes in Python what 'bool
    operator>=(strong_ordering lhs, QtPrivate::CompareAgainstLiteralZero a1)'
    takes.
  - Qt's 'bool operator>(QtPrivate::CompareAgainstLiteralZero a0,
    strong_ordering rhs)': takes in Python what 'bool
    operator<(strong_ordering lhs, QtPrivate::CompareAgainstLiteralZero a1)'
    takes.
  - Qt's 'bool operator>=(QtPrivate::CompareAgainstLiteralZero a0,
    strong_ordering rhs)': takes in Python what 'bool
    operator<=(strong_ordering lhs, QtPrivate::CompareAgainstLiteralZero a1)'
    takes.
  - Qt's 'bool operator==(partial_ordering lhs, strong_ordering rhs)': takes
    in Python what 'bool operator==(strong_ordering lhs, partial_ordering
    rhs)' takes.
  - Qt's 'bool operator!=(partial_ordering lhs, strong_ordering rhs)': takes
    in Python what 'bool operator!=(strong_ordering lhs, partial_ordering
    rhs)' takes.
  - Qt's 'bool operator==(weak_ordering lhs, strong_ordering rhs)': takes in
    Python what 'bool operator==(strong_ordering lhs, weak_ordering rhs)'
    takes.
  - Qt's 'bool operator!=(weak_ordering lhs, strong_ordering rhs)': takes in
    Python what 'bool operator!=(strong_ordering lhs, weak_ordering rhs)'
    takes.
  - Qt's 'Qt::strong_ordering::~strong_ordering()': the destructor: Python
    removes its C++ Qt::strong_ordering by it, and has no other use for it.

  What to expect
  --------------

  - Qt's public constants of Qt::strong_ordering, 'less', 'equivalent',
    'equal', 'greater', are class values, as C++ names them:
    'strong_ordering.less'. Each is made in C++ at its first use, as a copy
    of Qt's constant that Python owns.
  - The C++ Qt::strong_ordering is created at the first use, not by
    'Qt::strong_ordering(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt::strong_ordering back gives a copy the ritual made
    for Python, in a new cute Qt::strong_ordering.
  - Qt's 'operator partial_ordering()' and 'operator weak_ordering()', which
    C++ calls by itself wherever a Qt::partial_ordering or a
    Qt::weak_ordering is taken, are written by hand, each in the class it
    makes: 'Qt.partial_ordering(ordering)' and 'Qt.weak_ordering(ordering)',
    and a call taking either takes a Qt.strong_ordering in its place.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt::strong_ordering'

  #  Qt's '~Qt::strong_ordering()'. Naming it makes this a value class:
  #  Python owns every C++ Qt::strong_ordering behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN2Qt15strong_orderingD1Ev'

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

  def __copy__(self) -> strong_ordering:
    """
    Gives a new Qt::strong_ordering made by Qt's copy constructor: a C++
    Qt::strong_ordering of its own, which Python owns, holding what this one
    holds.
    """
    return strong_ordering(self)

  def __deepcopy__(self, memo: dict) -> strong_ordering:
    """As '__copy__': C++ copies a Qt::strong_ordering whole."""
    return strong_ordering(self)

  @overload(THIS)
  def __eq__(self, rhs: strong_ordering) -> bool:
    """
    Calls Qt's 'bool operator==(strong_ordering lhs, strong_ordering rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator==

    Parameters
    ----------

    rhs : strong_ordering
      Passed on as a value: Qt reads the C++ Qt::strong_ordering, which stays
      Python's own.
    """
    #  bool operator==(strong_ordering lhs, strong_ordering rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN2QteqENS_15strong_orderingES0_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(WAIT['Qt.partial_ordering'])
  def __eq__(self, rhs: Qt.partial_ordering) -> bool:
    """
    Calls Qt's 'bool operator==(strong_ordering lhs, partial_ordering rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator==

    Parameters
    ----------

    rhs : Qt.partial_ordering
      Passed on as a value: Qt reads the C++ Qt::partial_ordering, which
      stays Python's own.
    """
    #  bool operator==(strong_ordering lhs, partial_ordering rhs)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN2QteqENS_15strong_orderingENS_16partial_orderingE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(WAIT['Qt.weak_ordering'])
  def __eq__(self, rhs: Qt.weak_ordering) -> bool:
    """
    Calls Qt's 'bool operator==(strong_ordering lhs, weak_ordering rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator==

    Parameters
    ----------

    rhs : Qt.weak_ordering
      Passed on as a value: Qt reads the C++ Qt::weak_ordering, which stays
      Python's own.
    """
    #  bool operator==(strong_ordering lhs, weak_ordering rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN2QteqENS_15strong_orderingENS_13weak_orderingE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Qt's 'ordering == 0', by hand: the two compared are equal; see
    '_isAgainstZero'. For anything else Python is told that no function of
    this name takes it, with Python's own word for it, and asks the other
    side of the operator.
    """
    return self._isAgainstZero(args[0], 'equivalent')

  @overload(THIS)
  def __ne__(self, rhs: strong_ordering) -> bool:
    """
    Calls Qt's 'bool operator!=(strong_ordering lhs, strong_ordering rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator!=

    Parameters
    ----------

    rhs : strong_ordering
      Passed on as a value: Qt reads the C++ Qt::strong_ordering, which stays
      Python's own.
    """
    #  bool operator!=(strong_ordering lhs, strong_ordering rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN2QtneENS_15strong_orderingES0_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(WAIT['Qt.partial_ordering'])
  def __ne__(self, rhs: Qt.partial_ordering) -> bool:
    """
    Calls Qt's 'bool operator!=(strong_ordering lhs, partial_ordering rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator!=

    Parameters
    ----------

    rhs : Qt.partial_ordering
      Passed on as a value: Qt reads the C++ Qt::partial_ordering, which
      stays Python's own.
    """
    #  bool operator!=(strong_ordering lhs, partial_ordering rhs)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN2QtneENS_15strong_orderingENS_16partial_orderingE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(WAIT['Qt.weak_ordering'])
  def __ne__(self, rhs: Qt.weak_ordering) -> bool:
    """
    Calls Qt's 'bool operator!=(strong_ordering lhs, weak_ordering rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator!=

    Parameters
    ----------

    rhs : Qt.weak_ordering
      Passed on as a value: Qt reads the C++ Qt::weak_ordering, which stays
      Python's own.
    """
    #  bool operator!=(strong_ordering lhs, weak_ordering rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN2QtneENS_15strong_orderingENS_13weak_orderingE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Qt's 'ordering != 0', by hand: the two compared are not equal; else as
    the last '__eq__'.
    """
    equal = self._isAgainstZero(args[0], 'equivalent')
    return equal if equal is NotImplemented else not equal

  def _isAgainstZero(self, other: Any, *constants: str) -> Any:
    """
    Compares with 0, as C++ has 'ordering < 0': Qt's operators take the
    number 0 alone, by a class Qt keeps to itself. Written by hand on
    2026-12-23 (the ledger's P233), with '__lt__', '__le__', '__gt__',
    '__ge__' and the last '__eq__' and '__ne__'.

    Parameters
    ----------

    other : Any
      What this is compared with. Python is told that nothing but the number
      0 is known here.

    *constants : str
      The names of Qt's constants the answer is True for.
    """
    if type(other) is not int or other:
      return NotImplemented
    return any(self == getattr(strong_ordering, name) for name in constants)

  def __lt__(self, other: int) -> Any:
    """Qt's 'ordering < 0': the first of the two compared is the lesser."""
    return self._isAgainstZero(other, 'less')

  def __le__(self, other: int) -> Any:
    """Qt's 'ordering <= 0': the first is the lesser, or they are equal."""
    return self._isAgainstZero(other, 'less', 'equivalent')

  def __gt__(self, other: int) -> Any:
    """Qt's 'ordering > 0': the first of the two compared is the greater."""
    return self._isAgainstZero(other, 'greater')

  def __ge__(self, other: int) -> Any:
    """Qt's 'ordering >= 0': the first is the greater, or they are equal."""
    return self._isAgainstZero(other, 'greater', 'equivalent')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: strong_ordering) -> None:
    """
    Calls Qt's 'Qt::strong_ordering::strong_ordering(const
    Qt::strong_ordering &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qt-strong_ordering.html#strong_ordering

    Parameters
    ----------

    other : strong_ordering
      Passed on as a value: Qt reads the C++ Qt::strong_ordering, which stays
      Python's own.
    """
    #  Qt::strong_ordering::strong_ordering(const Qt::strong_ordering &other)
    self._noteCreation(strong_ordering, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN2Qt15strong_orderingC1ERKS0_',
        self._valueOf(other),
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


#  Qt's public constants of Qt::strong_ordering, 'less', 'equivalent',
#  'equal', 'greater', as C++ names them, written by hand on 2026-12-08 (his
#  decision of the day: Qt's public API alone; the constructor Qt makes them
#  with is its private one). Each is a strong_ordering whose C++ object, a
#  copy of Qt's constant made by the ritual
#  'ritual_cute_strong_ordering_<name>' written by hand, is made at the first
#  use and is Python's own; nothing reaches C++ before.
def _createConstant(constant: str) -> strong_ordering:
  """Gives the cute object of one public constant of Qt, as
  'strong_ordering.less'; see the comment above."""
  ritual = 'ritual_cute_strong_ordering_%s' % constant
  value = strong_ordering.__new__(strong_ordering)
  value._noteCreation(
      strong_ordering, lambda: Rituals.callFrom('QtCore', ritual))
  return value


#  The constants, set by hand on 2026-12-08; see '_createConstant'.
for _constant in ('less', 'equivalent', 'equal', 'greater'):
  setattr(strong_ordering, _constant, _createConstant(_constant))
del _constant
