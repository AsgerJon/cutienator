"""
QtTaskTree::ParallelLimit binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from .. import QtTaskTree


class ParallelLimit(QtTaskTree.ExecutionMode):
  """
  The cute side of Qt's QtTaskTree::ParallelLimit: a plain Python object
  standing in front of one C++ QtTaskTree::ParallelLimit.

  It is built on the cute 'QtTaskTree::ExecutionMode', as Qt's
  QtTaskTree::ParallelLimit is built on Qt's QtTaskTree::ExecutionMode, and
  has everything that class has.

  C++ hands a QtTaskTree::ParallelLimit around as a copy, so every C++
  QtTaskTree::ParallelLimit behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtTaskTree::ParallelLimit yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::ParallelLimit::~ParallelLimit()': the destructor:
    Python removes its C++ QtTaskTree::ParallelLimit by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QtTaskTree::ParallelLimit is created by
    'QtTaskTree::ParallelLimit(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTaskTree::ParallelLimit back gives a copy the
    ritual made for Python, in a new cute QtTaskTree::ParallelLimit.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::ParallelLimit'

  #  Qt's '~QtTaskTree::ParallelLimit()'. Naming it makes this a value class:
  #  Python owns every C++ QtTaskTree::ParallelLimit behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree13ParallelLimitD1Ev'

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

  def __copy__(self) -> ParallelLimit:
    """
    Gives a new QtTaskTree::ParallelLimit made by Qt's copy constructor: a
    C++ QtTaskTree::ParallelLimit of its own, which Python owns, holding what
    this one holds.
    """
    return ParallelLimit(self)

  def __deepcopy__(self, memo: dict) -> ParallelLimit:
    """As '__copy__': C++ copies a QtTaskTree::ParallelLimit whole."""
    return ParallelLimit(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, limit: int) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::ParallelLimit::ParallelLimit(int limit)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-parallellimit.html#ParallelLimit

    Parameters
    ----------

    limit : int
      Passed on as it is.
    """
    #  QtTaskTree::ParallelLimit::ParallelLimit(int limit)
    self._noteCreation(ParallelLimit, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree13ParallelLimitC1Ei', limit,
    ))

  @overload(THIS)
  def __init__(self, other: ParallelLimit) -> None:
    """
    Calls Qt's 'QtTaskTree::ParallelLimit::ParallelLimit(const
    QtTaskTree::ParallelLimit &other)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-parallellimit.html#ParallelLimit

    Parameters
    ----------

    other : ParallelLimit
      Passed on as a value: Qt reads the C++ QtTaskTree::ParallelLimit, which
      stays Python's own.
    """
    #  QtTaskTree::ParallelLimit::ParallelLimit(const
    #      QtTaskTree::ParallelLimit &other)
    self._noteCreation(ParallelLimit, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree13ParallelLimitC1ERKS0_',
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
