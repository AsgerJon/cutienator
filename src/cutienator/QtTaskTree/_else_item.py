"""
QtTaskTree::ElseItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qconditional.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', the class docstring, brought up to date by hand on 2026-12-07
#  on the conversion operator to an ExecutableItem, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
#  Edited by hand on 2026-12-26 (the ledger's P353): '__delete_ritual__'.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ElseItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::ElseItem: a plain Python object standing
  in front of one C++ QtTaskTree::ElseItem.

  What exists
  -----------

  Every function of Qt's QtTaskTree::ElseItem that has a ritual and that
  Python can call so far, 1 name in all: 'swap'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ElseItem &QtTaskTree::ElseItem::operator=(const ElseItem &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QtTaskTree::ElseItem::ElseItem(ElseItem &&other)': takes a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 10 functions Qt declares: 3 leans on
  'QExplicitlySharedDataPointer<QtTaskTree; 1 written with the class
  'QtTaskTree; 1 not a gap.

  What to expect
  --------------

  - The C++ QtTaskTree::ElseItem is created at the first use, not by
    'QtTaskTree::ElseItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::ElseItem.
  - Qt's 'ExecutableItem QtTaskTree::ElseItem::operator ExecutableItem()
    const' is 'QtTaskTree.ExecutableItem(elseItem)', the item running the
    conditions, made at once, and every function taking a
    QtTaskTree::ExecutableItem takes a QtTaskTree::ElseItem as well, as in
    C++; see 'QtTaskTree.ExecutableItem.__init__'. Written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::ElseItem'

  #  Qt's '~ElseItem()'. Naming it makes this a value class: Python owns
  #  every C++ QtTaskTree::ElseItem behind a cute one, and removes it by this
  #  ritual. By hand on 2026-12-26 (the ledger's P353).
  __delete_ritual__ = 'ritual_ZN10QtTaskTree8ElseItemD1Ev'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: ElseItem) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::ElseItem::ElseItem(const
    ElseItem &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-elseitem.html#ElseItem

    Parameters
    ----------

    other : ElseItem
      Passed on as a value: Qt reads the C++ QtTaskTree::ElseItem, which
      stays Python's own.
    """
    #  QtTaskTree::ElseItem::ElseItem(const ElseItem &other)
    self._noteCreation(ElseItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree8ElseItemC1ERKS0_',
        self._valueOf(other)))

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

  @overload(THIS)
  def swap(self, other: ElseItem) -> None:
    """
    Calls Qt's 'void QtTaskTree::ElseItem::swap(ElseItem &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-elseitem.html#swap

    Parameters
    ----------

    other : ElseItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtTaskTree::ElseItem::swap(ElseItem &other)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree8ElseItem4swapERS0_', self._valueOf(other),
    )
