"""
QtTaskTree::ElseIf binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qconditional.h, Qt 6.12.0. Changes made here are lost, save
#  'condition', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
#  Edited by hand on 2026-12-26 (the ledger's P353): '__delete_ritual__'.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from .. import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class ElseIf(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::ElseIf: a plain Python object standing in
  front of one C++ QtTaskTree::ElseIf.

  What exists
  -----------

  Every function of Qt's QtTaskTree::ElseIf that has a ritual and that Python
  can call so far, 2 names in all: 'swap', 'condition'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ElseIf &QtTaskTree::ElseIf::operator=(const ElseIf &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QtTaskTree::ElseIf::ElseIf(ElseIf &&other)': takes a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 2 leans on
  'QExplicitlySharedDataPointer<QtTaskTree; 1 a template. 'condition', which
  Qt's library has no name for, has a ritual written by hand.

  What to expect
  --------------

  - The C++ QtTaskTree::ElseIf is created at the first use, not by
    'QtTaskTree::ElseIf(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::ElseIf.
  - Qt's private 'condition', which its library carries under no name, is
    written by hand: a ritual written by hand calls a copy of Qt's code,
    and 'item.condition()' gives a copy of the item, which Python owns.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::ElseIf'

  #  Qt's '~ElseIf()'. Naming it makes this a value class: Python owns every
  #  C++ QtTaskTree::ElseIf behind a cute one, and removes it by this ritual.
  #  By hand on 2026-12-26 (the ledger's P353).
  __delete_ritual__ = 'ritual_ZN10QtTaskTree6ElseIfD1Ev'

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

  @overload(WAIT['QtTaskTree.ExecutableItem'])
  def __init__(self, condition: QtTaskTree.ExecutableItem) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::ElseIf::ElseIf(const
    ExecutableItem &condition)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-elseif.html#ElseIf

    Parameters
    ----------

    condition : QtTaskTree.ExecutableItem
      Passed on as a value: Qt reads the C++ QtTaskTree::ExecutableItem,
      which stays Python's own.
    """
    #  QtTaskTree::ElseIf::ElseIf(const ExecutableItem &condition)
    self._noteCreation(ElseIf, lambda: Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTree6ElseIfC1ERKNS_14ExecutableItemE',
        self._valueOf(condition),
    ))

  @overload(THIS)
  def __init__(self, other: ElseIf) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::ElseIf::ElseIf(const ElseIf
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-elseif.html#ElseIf

    Parameters
    ----------

    other : ElseIf
      Passed on as a value: Qt reads the C++ QtTaskTree::ElseIf, which stays
      Python's own.
    """
    #  QtTaskTree::ElseIf::ElseIf(const ElseIf &other)
    self._noteCreation(ElseIf, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree6ElseIfC1ERKS0_',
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

  @overload(THIS)
  def swap(self, other: ElseIf) -> None:
    """
    Calls Qt's 'void QtTaskTree::ElseIf::swap(ElseIf &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-elseif.html#swap

    Parameters
    ----------

    other : ElseIf
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtTaskTree::ElseIf::swap(ElseIf &other)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree6ElseIf4swapERS0_', self._valueOf(other),
    )

  def condition(self) -> QtTaskTree.ExecutableItem:
    """
    Calls Qt's 'ExecutableItem QtTaskTree::ElseIf::condition() const', which
    gives the item the 'ElseIf' was made of, whose result picks the branch.
    Written by hand: the function is private, and Qt's library has no name
    for it, so the ritual 'ritual_cute_else_if_condition', written by hand,
    calls a copy of Qt's code, which stands after the copy of Qt's private
    class 'ElseIfPrivate' in the ritual file, as it holds what it reads.

    Qt's own words: Qt documents no private function.

    Returns
    -------

    QtTaskTree.ExecutableItem
      A new cute QtTaskTree::ExecutableItem around the copy the ritual made.
      Python owns it.
    """
    #  ExecutableItem QtTaskTree::ElseIf::condition() const
    address = self.uglySide.call('ritual_cute_else_if_condition')
    return QtTaskTree.ExecutableItem._cuteOwning(address)
