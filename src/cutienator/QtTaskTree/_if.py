"""
QtTaskTree::If binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qconditional.h, Qt 6.12.0. Changes made here are lost, save
#  'condition', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from .. import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class If(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::If: a plain Python object standing in
  front of one C++ QtTaskTree::If.

  What exists
  -----------

  Every function of Qt's QtTaskTree::If that has a ritual and that Python can
  call so far, 2 names in all: 'swap', 'condition'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'If &QtTaskTree::If::operator=(const If &other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QtTaskTree::If::If(If &&other)': takes a type Python has no way to
    hand over yet.
  - Qt's 'ThenItem operator>>(const If &ifItem, const Then &thenItem)': gives
    a value of 'QtTaskTree::ThenItem', which Python cannot own: no ritual
    removes one.

  What has no ritual
  ------------------

  3 of the 10 functions Qt declares: 2 leans on
  'QExplicitlySharedDataPointer<QtTaskTree; 1 a template. 'condition', which
  Qt's library has no name for, has a ritual written by hand.

  What to expect
  --------------

  - The C++ QtTaskTree::If is created at the first use, not by
    'QtTaskTree::If(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::If.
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
  __qt_class__ = 'QtTaskTree::If'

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
    Notes what was given, for Qt's 'QtTaskTree::If::If(const ExecutableItem
    &condition)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-if.html#If

    Parameters
    ----------

    condition : QtTaskTree.ExecutableItem
      Passed on as a value: Qt reads the C++ QtTaskTree::ExecutableItem,
      which stays Python's own.
    """
    #  QtTaskTree::If::If(const ExecutableItem &condition)
    self._noteCreation(If, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree2IfC1ERKNS_14ExecutableItemE',
        self._valueOf(condition)))

  @overload(THIS)
  def __init__(self, other: If) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::If::If(const If &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-if.html#If

    Parameters
    ----------

    other : If
      Passed on as a value: Qt reads the C++ QtTaskTree::If, which stays
      Python's own.
    """
    #  QtTaskTree::If::If(const If &other)
    self._noteCreation(If, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree2IfC1ERKS0_',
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
  def swap(self, other: If) -> None:
    """
    Calls Qt's 'void QtTaskTree::If::swap(If &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-if.html#swap

    Parameters
    ----------

    other : If
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtTaskTree::If::swap(If &other)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree2If4swapERS0_', self._addressOf(other),
    )

  def condition(self) -> QtTaskTree.ExecutableItem:
    """
    Calls Qt's 'ExecutableItem QtTaskTree::If::condition() const', which
    gives the item the 'If' was made of, whose result picks the branch.
    Written by hand: the function is private, and Qt's library has no name
    for it, so the ritual 'ritual_cute_if_condition', written by hand, calls
    a copy of Qt's code, which stands after the copy of Qt's private class
    'IfPrivate' in the ritual file, as it holds what it reads.

    Qt's own words: Qt documents no private function.

    Returns
    -------

    QtTaskTree.ExecutableItem
      A new cute QtTaskTree::ExecutableItem around the copy the ritual made.
      Python owns it.
    """
    #  ExecutableItem QtTaskTree::If::condition() const
    address = self.uglySide.call('ritual_cute_if_condition')
    return QtTaskTree.ExecutableItem._cuteOwning(address)
