"""
Qt::partial_ordering binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcompare.h, Qt 6.12.0. Changes made here are lost, save '__init__',
#  written by hand on 2026-12-07, and '_isAgainstZero', '__lt__', '__le__',
#  '__gt__', '__ge__', '__eq__', '__ne__', written by hand on 2026-12-23, and
#  '__doc__', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. The public constants below the class, with
#  _createConstant, are written by hand on 2026-12-08.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ...cute import CuteMixin, MetaCute, WAIT
from ...occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class partial_ordering(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt::partial_ordering: a plain Python object standing
  in front of one C++ Qt::partial_ordering.

  C++ hands a Qt::partial_ordering around as a copy, so every C++
  Qt::partial_ordering behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt::partial_ordering that has a ritual and that
  Python can call so far, 2 names in all: '__eq__', '__ne__'; and '__lt__',
  '__le__', '__gt__', '__ge__', by hand, which compare with the number 0
  alone, as 'ordering < 0' in C++. It can be made from Python, in 6 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool operator==(QtPrivate::CompareAgainstLiteralZero a0,
    partial_ordering rhs)': takes in Python what 'bool
    operator==(partial_ordering lhs, QtPrivate::CompareAgainstLiteralZero
    a1)' takes.
  - Qt's 'bool operator!=(QtPrivate::CompareAgainstLiteralZero a0,
    partial_ordering rhs)': takes in Python what 'bool
    operator!=(partial_ordering lhs, QtPrivate::CompareAgainstLiteralZero
    a1)' takes.
  - Qt's 'bool operator<(QtPrivate::CompareAgainstLiteralZero a0,
    partial_ordering rhs)': takes in Python what 'bool
    operator>(partial_ordering lhs, QtPrivate::CompareAgainstLiteralZero a1)'
    takes.
  - Qt's 'bool operator<=(QtPrivate::CompareAgainstLiteralZero a0,
    partial_ordering rhs)': takes in Python what 'bool
    operator>=(partial_ordering lhs, QtPrivate::CompareAgainstLiteralZero
    a1)' takes.
  - Qt's 'bool operator>(QtPrivate::CompareAgainstLiteralZero a0,
    partial_ordering rhs)': takes in Python what 'bool
    operator<(partial_ordering lhs, QtPrivate::CompareAgainstLiteralZero a1)'
    takes.
  - Qt's 'bool operator>=(QtPrivate::CompareAgainstLiteralZero a0,
    partial_ordering rhs)': takes in Python what 'bool
    operator<=(partial_ordering lhs, QtPrivate::CompareAgainstLiteralZero
    a1)' takes.
  - Qt's 'Qt::partial_ordering::~partial_ordering()': the destructor: Python
    removes its C++ Qt::partial_ordering by it, and has no other use for it.

  What to expect
  --------------

  - Qt's public constants of Qt::partial_ordering, 'less', 'equivalent',
    'greater', 'unordered', are class values, as C++ names them:
    'partial_ordering.less'. Each is made in C++ at its first use, as a copy
    of Qt's constant that Python owns.
  - The C++ Qt::partial_ordering is created at the first use, not by
    'Qt::partial_ordering(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt::partial_ordering back gives a copy the ritual
    made for Python, in a new cute Qt::partial_ordering.
  - The conversion operators of Qt::strong_ordering, Qt::weak_ordering and
    QPartialOrdering giving a Qt::partial_ordering, which C++ calls by
    itself, are written by hand: 'Qt.partial_ordering(ordering)' makes one
    of any of the three, by the operator of its class, and a call taking a
    Qt.partial_ordering takes any of the three in its place.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt::partial_ordering'

  #  What C++ makes a Qt::partial_ordering of, unasked, where a
  #  Qt::partial_ordering is taken: the classes of Qt whose conversion
  #  operator gives one. A call given one of these where a
  #  Qt::partial_ordering is taken makes one of it; see 'CuteSpace'.
  #  Written by hand on 2026-12-07, with the '__init__' taking each.
  __implicit_from__ = (
      'Qt::strong_ordering', 'Qt::weak_ordering', 'QPartialOrdering',
  )

  #  Qt's '~Qt::partial_ordering()'. Naming it makes this a value class:
  #  Python owns every C++ Qt::partial_ordering behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN2Qt16partial_orderingD1Ev'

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

  def __copy__(self) -> partial_ordering:
    """
    Gives a new Qt::partial_ordering made by Qt's copy constructor: a C++
    Qt::partial_ordering of its own, which Python owns, holding what this one
    holds.
    """
    return partial_ordering(self)

  def __deepcopy__(self, memo: dict) -> partial_ordering:
    """As '__copy__': C++ copies a Qt::partial_ordering whole."""
    return partial_ordering(self)

  @overload(THIS)
  def __eq__(self, rhs: partial_ordering) -> bool:
    """
    Calls Qt's 'bool operator==(partial_ordering lhs, partial_ordering rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt-partial_ordering.html#operator==

    Parameters
    ----------

    rhs : partial_ordering
      Passed on as a value: Qt reads the C++ Qt::partial_ordering, which
      stays Python's own.
    """
    #  bool operator==(partial_ordering lhs, partial_ordering rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN2QteqENS_16partial_orderingES0_',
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
  def __ne__(self, rhs: partial_ordering) -> bool:
    """
    Calls Qt's 'bool operator!=(partial_ordering lhs, partial_ordering rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt-partial_ordering.html#operator!=

    Parameters
    ----------

    rhs : partial_ordering
      Passed on as a value: Qt reads the C++ Qt::partial_ordering, which
      stays Python's own.
    """
    #  bool operator!=(partial_ordering lhs, partial_ordering rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN2QtneENS_16partial_orderingES0_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Qt's 'ordering != 0', by hand: the two compared are not equal, or not
    ordered; else as the last '__eq__'.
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
    return any(self == getattr(partial_ordering, name) for name in constants)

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
  def __init__(self, other: partial_ordering) -> None:
    """
    Notes what was given, for Qt's
    'Qt::partial_ordering::partial_ordering(const Qt::partial_ordering
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt-partial_ordering.html#partial_ordering

    Parameters
    ----------

    other : partial_ordering
      Passed on as a value: Qt reads the C++ Qt::partial_ordering, which
      stays Python's own.
    """
    #  Qt::partial_ordering::partial_ordering(const Qt::partial_ordering
    #      &other)
    self._noteCreation(partial_ordering, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN2Qt16partial_orderingC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(WAIT['Qt.strong_ordering'])
  def __init__(self, other: Qt.strong_ordering) -> None:
    """
    Notes what was given, for Qt's 'partial_ordering
    Qt::strong_ordering::operator partial_ordering() const', which is called
    at the first use. Written by hand: C++ calls the operator by itself
    wherever a Qt::partial_ordering is taken, and so a Qt.strong_ordering is
    taken wherever a Qt.partial_ordering is; see '__implicit_from__'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt-strong_ordering.html#operator partial_ordering

    Parameters
    ----------

    other : Qt.strong_ordering
      Passed on as a value: Qt reads the C++ Qt::strong_ordering, which
      stays Python's own.
    """
    #  partial_ordering Qt::strong_ordering::operator partial_ordering()
    #      const
    self._noteCreation(partial_ordering, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZNK2Qt15strong_orderingcvNS_16partial_orderingEEv',
        self._valueOf(other),
    ))

  @overload(WAIT['Qt.weak_ordering'])
  def __init__(self, other: Qt.weak_ordering) -> None:
    """
    Notes what was given, for Qt's 'partial_ordering
    Qt::weak_ordering::operator partial_ordering() const', which is called
    at the first use. Written by hand: C++ calls the operator by itself
    wherever a Qt::partial_ordering is taken, and so a Qt.weak_ordering is
    taken wherever a Qt.partial_ordering is; see '__implicit_from__'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt-weak_ordering.html#operator partial_ordering

    Parameters
    ----------

    other : Qt.weak_ordering
      Passed on as a value: Qt reads the C++ Qt::weak_ordering, which stays
      Python's own.
    """
    #  partial_ordering Qt::weak_ordering::operator partial_ordering() const
    self._noteCreation(partial_ordering, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZNK2Qt13weak_orderingcvNS_16partial_orderingEEv',
        self._valueOf(other),
    ))

  @overload(WAIT['QPartialOrdering'])
  def __init__(self, other: QPartialOrdering) -> None:
    """
    Notes what was given, for Qt's 'Qt::partial_ordering
    QPartialOrdering::operator partial_ordering() const', which is called at
    the first use. Written by hand: C++ calls the operator by itself
    wherever a Qt::partial_ordering is taken, and so a QPartialOrdering is
    taken wherever a Qt.partial_ordering is; see '__implicit_from__'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpartialordering.html#operator partial_ordering

    Parameters
    ----------

    other : QPartialOrdering
      Passed on as a value: Qt reads the C++ QPartialOrdering, which stays
      Python's own.
    """
    #  Qt::partial_ordering QPartialOrdering::operator partial_ordering()
    #      const
    self._noteCreation(partial_ordering, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZNK16QPartialOrderingcvN2Qt16partial_orderingEEv',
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


#  Qt's public constants of Qt::partial_ordering, 'less', 'equivalent',
#  'greater', 'unordered', as C++ names them, written by hand on 2026-12-08
#  (his decision of the day: Qt's public API alone; the constructor Qt makes
#  them with is its private one). Each is a partial_ordering whose C++
#  object, a copy of Qt's constant made by the ritual
#  'ritual_cute_partial_ordering_<name>' written by hand, is made at the
#  first use and is Python's own; nothing reaches C++ before.
def _createConstant(constant: str) -> partial_ordering:
  """Gives the cute object of one public constant of Qt, as
  'partial_ordering.less'; see the comment above."""
  ritual = 'ritual_cute_partial_ordering_%s' % constant
  value = partial_ordering.__new__(partial_ordering)
  value._noteCreation(
      partial_ordering, lambda: Rituals.callFrom('QtCore', ritual))
  return value


#  The constants, set by hand on 2026-12-08; see '_createConstant'.
for _constant in ('less', 'equivalent', 'greater', 'unordered'):
  setattr(partial_ordering, _constant, _createConstant(_constant))
del _constant
