"""
QtTaskTree::RepeatIterator binding of the Qt C++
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


class RepeatIterator(QtTaskTree.Iterator):
  """
  The cute side of Qt's QtTaskTree::RepeatIterator: a plain Python object
  standing in front of one C++ QtTaskTree::RepeatIterator.

  It is built on the cute 'QtTaskTree::Iterator', as Qt's
  QtTaskTree::RepeatIterator is built on Qt's QtTaskTree::Iterator, and has
  everything that class has.

  C++ hands a QtTaskTree::RepeatIterator around as a copy, so every C++
  QtTaskTree::RepeatIterator behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtTaskTree::RepeatIterator yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::RepeatIterator::~RepeatIterator()': the destructor:
    Python removes its C++ QtTaskTree::RepeatIterator by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QtTaskTree::RepeatIterator is created by
    'QtTaskTree::RepeatIterator(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTaskTree::RepeatIterator back gives a copy the
    ritual made for Python, in a new cute QtTaskTree::RepeatIterator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::RepeatIterator'

  #  Qt's '~QtTaskTree::RepeatIterator()'. Naming it makes this a value
  #  class: Python owns every C++ QtTaskTree::RepeatIterator behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree14RepeatIteratorD1Ev'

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

  def __copy__(self) -> RepeatIterator:
    """
    Gives a new QtTaskTree::RepeatIterator made by Qt's copy constructor: a
    C++ QtTaskTree::RepeatIterator of its own, which Python owns, holding
    what this one holds.
    """
    return RepeatIterator(self)

  def __deepcopy__(self, memo: dict) -> RepeatIterator:
    """As '__copy__': C++ copies a QtTaskTree::RepeatIterator whole."""
    return RepeatIterator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, count: int) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::RepeatIterator::RepeatIterator(qsizetype count)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-repeatiterator.html#RepeatIterator

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  QtTaskTree::RepeatIterator::RepeatIterator(qsizetype count)
    self._noteCreation(RepeatIterator, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree14RepeatIteratorC1Ex', count,
    ))

  @overload(THIS)
  def __init__(self, other: RepeatIterator) -> None:
    """
    Calls Qt's 'QtTaskTree::RepeatIterator::RepeatIterator(const
    QtTaskTree::RepeatIterator &other)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-repeatiterator.html#RepeatIterator

    Parameters
    ----------

    other : RepeatIterator
      Passed on as a value: Qt reads the C++ QtTaskTree::RepeatIterator,
      which stays Python's own.
    """
    #  QtTaskTree::RepeatIterator::RepeatIterator(const
    #      QtTaskTree::RepeatIterator &other)
    self._noteCreation(RepeatIterator, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree14RepeatIteratorC1ERKS0_',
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
