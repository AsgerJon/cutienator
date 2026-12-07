"""
Qt::strong_ordering binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcompare.h, Qt 6.12.0. Changes made here are lost, save '__doc__',
#  the class docstring, written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QtPrivate, Qt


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
  Python can call so far, 6 names in all: '__eq__', '__ne__', '__lt__',
  '__le__', '__gt__', '__ge__'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's Qt::strong_ordering that Python can
  read are attributes, 1 in all: 'm_order'; see the section 'NAMESPACE'.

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
  #  The data members of Qt's Qt::strong_ordering, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_order = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_order.GET
  def _getM_order(self) -> int:
    """
    Reads Qt's data member 'QtPrivate::CompareUnderlyingType
    Qt::strong_ordering::m_order'.
    """
    #  reads the data member QtPrivate::CompareUnderlyingType
    #      Qt::strong_ordering::m_order
    return self.uglySide.call('ritual_get_2Qt15strong_ordering7m_order')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_order.SET
  def _setM_order(self, value: int) -> None:
    """
    Writes Qt's data member 'QtPrivate::CompareUnderlyingType
    Qt::strong_ordering::m_order'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_order', value, int)
    #  writes the data member QtPrivate::CompareUnderlyingType
    #      Qt::strong_ordering::m_order
    self.uglySide.call('ritual_set_2Qt15strong_ordering7m_order', value)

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

  @overload(WAIT['QtPrivate.CompareAgainstLiteralZero'])
  def __eq__(self, a1: QtPrivate.CompareAgainstLiteralZero) -> bool:
    """
    Calls Qt's 'bool operator==(strong_ordering lhs,
    QtPrivate::CompareAgainstLiteralZero a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator==

    Parameters
    ----------

    a1 : QtPrivate.CompareAgainstLiteralZero
      Passed on as a value: Qt reads the C++
      QtPrivate::CompareAgainstLiteralZero, which stays Python's own.
    """
    #  bool operator==(strong_ordering lhs,
    #      QtPrivate::CompareAgainstLiteralZero a1)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN2QteqENS_15strong_orderingEN9QtPrivate25CompareAgainstLit'
        'eralZeroE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
    )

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
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(WAIT['QtPrivate.CompareAgainstLiteralZero'])
  def __ne__(self, a1: QtPrivate.CompareAgainstLiteralZero) -> bool:
    """
    Calls Qt's 'bool operator!=(strong_ordering lhs,
    QtPrivate::CompareAgainstLiteralZero a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator!=

    Parameters
    ----------

    a1 : QtPrivate.CompareAgainstLiteralZero
      Passed on as a value: Qt reads the C++
      QtPrivate::CompareAgainstLiteralZero, which stays Python's own.
    """
    #  bool operator!=(strong_ordering lhs,
    #      QtPrivate::CompareAgainstLiteralZero a1)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN2QtneENS_15strong_orderingEN9QtPrivate25CompareAgainstLit'
        'eralZeroE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
    )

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
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(WAIT['QtPrivate.CompareAgainstLiteralZero'])
  def __lt__(self, a1: QtPrivate.CompareAgainstLiteralZero) -> bool:
    """
    Calls Qt's 'bool operator<(strong_ordering lhs,
    QtPrivate::CompareAgainstLiteralZero a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator<

    Parameters
    ----------

    a1 : QtPrivate.CompareAgainstLiteralZero
      Passed on as a value: Qt reads the C++
      QtPrivate::CompareAgainstLiteralZero, which stays Python's own.
    """
    #  bool operator<(strong_ordering lhs,
    #      QtPrivate::CompareAgainstLiteralZero a1)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN2QtltENS_15strong_orderingEN9QtPrivate25CompareAgainstLit'
        'eralZeroE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(WAIT['QtPrivate.CompareAgainstLiteralZero'])
  def __le__(self, a1: QtPrivate.CompareAgainstLiteralZero) -> bool:
    """
    Calls Qt's 'bool operator<=(strong_ordering lhs,
    QtPrivate::CompareAgainstLiteralZero a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator<=

    Parameters
    ----------

    a1 : QtPrivate.CompareAgainstLiteralZero
      Passed on as a value: Qt reads the C++
      QtPrivate::CompareAgainstLiteralZero, which stays Python's own.
    """
    #  bool operator<=(strong_ordering lhs,
    #      QtPrivate::CompareAgainstLiteralZero a1)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN2QtleENS_15strong_orderingEN9QtPrivate25CompareAgainstLit'
        'eralZeroE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(WAIT['QtPrivate.CompareAgainstLiteralZero'])
  def __gt__(self, a1: QtPrivate.CompareAgainstLiteralZero) -> bool:
    """
    Calls Qt's 'bool operator>(strong_ordering lhs,
    QtPrivate::CompareAgainstLiteralZero a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator>

    Parameters
    ----------

    a1 : QtPrivate.CompareAgainstLiteralZero
      Passed on as a value: Qt reads the C++
      QtPrivate::CompareAgainstLiteralZero, which stays Python's own.
    """
    #  bool operator>(strong_ordering lhs,
    #      QtPrivate::CompareAgainstLiteralZero a1)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN2QtgtENS_15strong_orderingEN9QtPrivate25CompareAgainstLit'
        'eralZeroE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(WAIT['QtPrivate.CompareAgainstLiteralZero'])
  def __ge__(self, a1: QtPrivate.CompareAgainstLiteralZero) -> bool:
    """
    Calls Qt's 'bool operator>=(strong_ordering lhs,
    QtPrivate::CompareAgainstLiteralZero a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qt-strong_ordering.html#operator>=

    Parameters
    ----------

    a1 : QtPrivate.CompareAgainstLiteralZero
      Passed on as a value: Qt reads the C++
      QtPrivate::CompareAgainstLiteralZero, which stays Python's own.
    """
    #  bool operator>=(strong_ordering lhs,
    #      QtPrivate::CompareAgainstLiteralZero a1)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN2QtgeENS_15strong_orderingEN9QtPrivate25CompareAgainstLit'
        'eralZeroE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QtPrivate.Ordering)
  def __init__(self, order: QtPrivate.Ordering) -> None:
    """
    Notes what was given, for Qt's
    'Qt::strong_ordering::strong_ordering(QtPrivate::Ordering order)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt-strong_ordering.html#strong_ordering

    Parameters
    ----------

    order : QtPrivate.Ordering
      Passed on as its number.
    """
    #  Qt::strong_ordering::strong_ordering(QtPrivate::Ordering order)
    self._noteCreation(strong_ordering, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN2Qt15strong_orderingC1EN9QtPrivate8OrderingE',
        order.value,
    ))

  @overload(THIS)
  def __init__(self, other: strong_ordering) -> None:
    """
    Notes what was given, for Qt's
    'Qt::strong_ordering::strong_ordering(const Qt::strong_ordering &other)',
    which is called at the first use.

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
