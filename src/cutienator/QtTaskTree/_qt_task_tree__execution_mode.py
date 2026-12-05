"""
QtTaskTree::ExecutionMode binding of the Qt C++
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
from . import QtTaskTree


class ExecutionMode(QtTaskTree.GroupItem):
  """
  The cute side of Qt's QtTaskTree::ExecutionMode: a plain Python object
  standing in front of one C++ QtTaskTree::ExecutionMode.

  It is built on the cute 'QtTaskTree::GroupItem', as Qt's
  QtTaskTree::ExecutionMode is built on Qt's QtTaskTree::GroupItem, and has
  everything that class has.

  C++ hands a QtTaskTree::ExecutionMode around as a copy, so every C++
  QtTaskTree::ExecutionMode behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtTaskTree::ExecutionMode yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::ExecutionMode::~ExecutionMode()': the destructor:
    Python removes its C++ QtTaskTree::ExecutionMode by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QtTaskTree::ExecutionMode is created at the first use, not by
    'QtTaskTree::ExecutionMode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTaskTree::ExecutionMode back gives a copy the
    ritual made for Python, in a new cute QtTaskTree::ExecutionMode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::ExecutionMode'

  #  Qt's '~QtTaskTree::ExecutionMode()'. Naming it makes this a value class:
  #  Python owns every C++ QtTaskTree::ExecutionMode behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree13ExecutionModeD1Ev'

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

  def __copy__(self) -> ExecutionMode:
    """
    Gives a new QtTaskTree::ExecutionMode made by Qt's copy constructor: a
    C++ QtTaskTree::ExecutionMode of its own, which Python owns, holding what
    this one holds.
    """
    return ExecutionMode(self)

  def __deepcopy__(self, memo: dict) -> ExecutionMode:
    """As '__copy__': C++ copies a QtTaskTree::ExecutionMode whole."""
    return ExecutionMode(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, limit: int) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::ExecutionMode::ExecutionMode(int limit)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executionmode.html#ExecutionMode

    Parameters
    ----------

    limit : int
      Passed on as it is.
    """
    #  QtTaskTree::ExecutionMode::ExecutionMode(int limit)
    self._noteCreation(ExecutionMode, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree13ExecutionModeC1Ei', limit,
    ))

  @overload(THIS)
  def __init__(self, other: ExecutionMode) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::ExecutionMode::ExecutionMode(const QtTaskTree::ExecutionMode
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executionmode.html#ExecutionMode

    Parameters
    ----------

    other : ExecutionMode
      Passed on as a value: Qt reads the C++ QtTaskTree::ExecutionMode, which
      stays Python's own.
    """
    #  QtTaskTree::ExecutionMode::ExecutionMode(const
    #      QtTaskTree::ExecutionMode &other)
    self._noteCreation(ExecutionMode, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree13ExecutionModeC1ERKS0_',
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
