"""
QtTaskTree::Do binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost, save
#  'children', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class Do(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::Do: a plain Python object standing in
  front of one C++ QtTaskTree::Do.

  What exists
  -----------

  Every function of Qt's QtTaskTree::Do that has a ritual and that Python can
  call so far, 2 names in all: 'swap', 'children'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::Do::Do(const GroupItems &children)': names a list of
    'QtTaskTree::GroupItem', whose class has no rituals of that list, so its
    cute class makes no kind of list of it.
  - Qt's 'QtTaskTree::Do::Do(std::initializer_list<GroupItem> children)':
    takes a type Python has no way to hand over yet.
  - Qt's 'Do &QtTaskTree::Do::operator=(const Do &other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QtTaskTree::Do::Do(Do &&other)': takes a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 2 written with the class 'QtTaskTree; 2
  leans on 'QExplicitlySharedDataPointer<QtTaskTree. 'children', which Qt's
  library has no name for, has a ritual written by hand.

  What to expect
  --------------

  - The C++ QtTaskTree::Do is created at the first use, not by
    'QtTaskTree::Do(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::Do.
  - Qt's private 'children', which its library carries under no name, is
    written by hand: a ritual written by hand calls a copy of Qt's code,
    and 'item.children()' gives a copy of the item, which Python owns.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::Do'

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
  def __init__(self, other: Do) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::Do::Do(const Do &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-do.html#Do

    Parameters
    ----------

    other : Do
      Passed on as a value: Qt reads the C++ QtTaskTree::Do, which stays
      Python's own.
    """
    #  QtTaskTree::Do::Do(const Do &other)
    self._noteCreation(Do, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree2DoC1ERKS0_',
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
  def swap(self, other: Do) -> None:
    """
    Calls Qt's 'void QtTaskTree::Do::swap(Do &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-do.html#swap

    Parameters
    ----------

    other : Do
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtTaskTree::Do::swap(Do &other)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree2Do4swapERS0_', self._addressOf(other),
    )

  def children(self) -> QtTaskTree.GroupItem:
    """
    Calls Qt's 'GroupItem QtTaskTree::Do::children() const', which gives the
    items the 'Do' was made of, as one item. Written by hand: the function is
    private, and Qt's library has no name for it, so the ritual
    'ritual_cute_do_children', written by hand, calls a copy of Qt's code,
    which stands after the copy of Qt's private class 'DoPrivate' in the
    ritual file, as it holds what it reads.

    Qt's own words: Qt documents no private function.

    Returns
    -------

    QtTaskTree.GroupItem
      A new cute QtTaskTree::GroupItem around the copy the ritual made.
      Python owns it, and removes it by 'ritual_cute_group_item_drop', the
      ritual of QtTaskTree::Group for a QtTaskTree::GroupItem Python
      owns.
    """
    #  GroupItem QtTaskTree::Do::children() const
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from .. import QtTaskTree
    address = self.uglySide.call('ritual_cute_do_children')
    return QtTaskTree.Group._ownGroupItem(address)
