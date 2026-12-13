"""
QtTaskTree::UntilIterator binding of the Qt C++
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


class UntilIterator(QtTaskTree.Iterator):
  """
  The cute side of Qt's QtTaskTree::UntilIterator: a plain Python object
  standing in front of one C++ QtTaskTree::UntilIterator.

  It is built on the cute 'QtTaskTree::Iterator', as Qt's
  QtTaskTree::UntilIterator is built on Qt's QtTaskTree::Iterator, and has
  everything that class has.

  C++ hands a QtTaskTree::UntilIterator around as a copy, so every C++
  QtTaskTree::UntilIterator behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtTaskTree::UntilIterator yet. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::UntilIterator::UntilIterator(const Condition
    &condition)': names 'QtTaskTree::Iterator::Condition', which has no cute
    class yet.
  - Qt's 'QtTaskTree::UntilIterator::~UntilIterator()': the destructor:
    Python removes its C++ QtTaskTree::UntilIterator by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QtTaskTree::UntilIterator is created by
    'QtTaskTree::UntilIterator(...)' at once, as C++ creates it: Qt reads
    what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTaskTree::UntilIterator back gives a copy the
    ritual made for Python, in a new cute QtTaskTree::UntilIterator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::UntilIterator'

  #  Qt's '~QtTaskTree::UntilIterator()'. Naming it makes this a value class:
  #  Python owns every C++ QtTaskTree::UntilIterator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree13UntilIteratorD1Ev'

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

  def __copy__(self) -> UntilIterator:
    """
    Gives a new QtTaskTree::UntilIterator made by Qt's copy constructor: a
    C++ QtTaskTree::UntilIterator of its own, which Python owns, holding what
    this one holds.
    """
    return UntilIterator(self)

  def __deepcopy__(self, memo: dict) -> UntilIterator:
    """As '__copy__': C++ copies a QtTaskTree::UntilIterator whole."""
    return UntilIterator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: UntilIterator) -> None:
    """
    Calls Qt's 'QtTaskTree::UntilIterator::UntilIterator(const
    QtTaskTree::UntilIterator &other)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-untiliterator.html#UntilIterator

    Parameters
    ----------

    other : UntilIterator
      Passed on as a value: Qt reads the C++ QtTaskTree::UntilIterator, which
      stays Python's own.
    """
    #  QtTaskTree::UntilIterator::UntilIterator(const
    #      QtTaskTree::UntilIterator &other)
    self._noteCreation(UntilIterator, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree13UntilIteratorC1ERKS0_',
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
