"""
QtTaskTree::ForeverIterator binding of the Qt C++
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


class ForeverIterator(QtTaskTree.Iterator):
  """
  The cute side of Qt's QtTaskTree::ForeverIterator: a plain Python object
  standing in front of one C++ QtTaskTree::ForeverIterator.

  It is built on the cute 'QtTaskTree::Iterator', as Qt's
  QtTaskTree::ForeverIterator is built on Qt's QtTaskTree::Iterator, and has
  everything that class has.

  C++ hands a QtTaskTree::ForeverIterator around as a copy, so every C++
  QtTaskTree::ForeverIterator behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtTaskTree::ForeverIterator yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::ForeverIterator::~ForeverIterator()': the destructor:
    Python removes its C++ QtTaskTree::ForeverIterator by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QtTaskTree::ForeverIterator is created by
    'QtTaskTree::ForeverIterator(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTaskTree::ForeverIterator back gives a copy the
    ritual made for Python, in a new cute QtTaskTree::ForeverIterator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::ForeverIterator'

  #  Qt's '~QtTaskTree::ForeverIterator()'. Naming it makes this a value
  #  class: Python owns every C++ QtTaskTree::ForeverIterator behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree15ForeverIteratorD1Ev'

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

  def __copy__(self) -> ForeverIterator:
    """
    Gives a new QtTaskTree::ForeverIterator made by Qt's copy constructor: a
    C++ QtTaskTree::ForeverIterator of its own, which Python owns, holding
    what this one holds.
    """
    return ForeverIterator(self)

  def __deepcopy__(self, memo: dict) -> ForeverIterator:
    """As '__copy__': C++ copies a QtTaskTree::ForeverIterator whole."""
    return ForeverIterator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::ForeverIterator::ForeverIterator()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-foreveriterator.html#ForeverIterator
    """
    #  QtTaskTree::ForeverIterator::ForeverIterator()
    self._noteCreation(ForeverIterator, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree15ForeverIteratorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ForeverIterator) -> None:
    """
    Calls Qt's 'QtTaskTree::ForeverIterator::ForeverIterator(const
    QtTaskTree::ForeverIterator &other)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-foreveriterator.html#ForeverIterator

    Parameters
    ----------

    other : ForeverIterator
      Passed on as a value: Qt reads the C++ QtTaskTree::ForeverIterator,
      which stays Python's own.
    """
    #  QtTaskTree::ForeverIterator::ForeverIterator(const
    #      QtTaskTree::ForeverIterator &other)
    self._noteCreation(ForeverIterator, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree15ForeverIteratorC1ERKS0_',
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
