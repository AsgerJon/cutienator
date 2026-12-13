"""
QtTaskTree::Else binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qconditional.h, Qt 6.12.0. Changes made here are lost, save
#  'body', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class Else(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::Else: a plain Python object standing in
  front of one C++ QtTaskTree::Else.

  What exists
  -----------

  Every function of Qt's QtTaskTree::Else that has a ritual and that Python
  can call so far, 2 names in all: 'swap', 'body'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::Else::Else(const GroupItems &children)': names a list
    of 'QtTaskTree::GroupItem', whose class has no rituals of that list, so
    its cute class makes no kind of list of it.
  - Qt's 'QtTaskTree::Else::Else(std::initializer_list<GroupItem> children)':
    takes a type Python has no way to hand over yet.
  - Qt's 'Else &QtTaskTree::Else::operator=(const Else &other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QtTaskTree::Else::Else(Else &&other)': takes a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 leans on
  'QExplicitlySharedDataPointer<QtTaskTree. 'body', which Qt's library has
  no name for, has a ritual written by hand.

  What to expect
  --------------

  - The C++ QtTaskTree::Else is created at the first use, not by
    'QtTaskTree::Else(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::Else.
  - Qt's private 'body', which its library carries under no name, is
    written by hand: a ritual written by hand calls a copy of Qt's code,
    and 'item.body()' gives a copy of the group, which Python owns.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::Else'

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
  def __init__(self, other: Else) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::Else::Else(const Else
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-else.html#Else

    Parameters
    ----------

    other : Else
      Passed on as a value: Qt reads the C++ QtTaskTree::Else, which stays
      Python's own.
    """
    #  QtTaskTree::Else::Else(const Else &other)
    self._noteCreation(Else, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree4ElseC1ERKS0_',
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
  def swap(self, other: Else) -> None:
    """
    Calls Qt's 'void QtTaskTree::Else::swap(Else &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-else.html#swap

    Parameters
    ----------

    other : Else
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtTaskTree::Else::swap(Else &other)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree4Else4swapERS0_', self._addressOf(other),
    )

  def body(self) -> QtTaskTree.Group:
    """
    Calls Qt's 'Group QtTaskTree::Else::body() const', which gives the items
    the 'Else' was made of, as one group. Written by hand: the function is
    private, and Qt's library has no name for it, so the ritual
    'ritual_cute_else_body', written by hand, calls a copy of Qt's code,
    which stands after the copy of Qt's private class 'ElsePrivate' in the
    ritual file, as it holds what it reads.

    Qt's own words: Qt documents no private function.

    Returns
    -------

    QtTaskTree.Group
      A new cute QtTaskTree::Group around the copy the ritual made.
      Python owns it.
    """
    #  Group QtTaskTree::Else::body() const
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from .. import QtTaskTree
    address = self.uglySide.call('ritual_cute_else_body')
    return QtTaskTree.Group._cuteOwning(address)
