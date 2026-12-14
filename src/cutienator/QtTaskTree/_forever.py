"""
QtTaskTree::Forever binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', the class docstring, brought up to date by hand on 2026-12-07
#  on the conversion operator to a Group, and '__init__' (its form taking a
#  list of items), written by hand on 2026-12-14, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtCore import QList
from .. import QtTaskTree


class Forever(QtTaskTree.ExecutableItem):
  """
  The cute side of Qt's QtTaskTree::Forever: a plain Python object standing
  in front of one C++ QtTaskTree::Forever.

  It is built on the cute 'QtTaskTree::ExecutableItem', as Qt's
  QtTaskTree::Forever is built on Qt's QtTaskTree::ExecutableItem, and has
  everything that class has.

  C++ hands a QtTaskTree::Forever around as a copy, so every C++
  QtTaskTree::Forever behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtTaskTree::Forever yet. It can be made from Python, in
  2 ways, of a list of items among them; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::Forever::Forever(std::initializer_list<GroupItem>
    children)': takes a type Python has no way to hand over yet.
  - Qt's 'QtTaskTree::Forever::~Forever()': the destructor: Python removes
    its C++ QtTaskTree::Forever by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtTaskTree::Forever is created by 'QtTaskTree::Forever(...)' at
    once, as C++ does: Qt reads the list or the loop it is handed as it is
    then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTaskTree::Forever back gives a copy the ritual made
    for Python, in a new cute QtTaskTree::Forever.
  - Qt's 'Group QtTaskTree::Forever::operator Group() const' is
    'QtTaskTree.Group(forever)', made at once, and every function taking a
    QtTaskTree::Group takes a QtTaskTree::Forever as well, as in C++; see
    'QtTaskTree.Group.__init__'. Written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::Forever'

  #  Qt's '~QtTaskTree::Forever()'. Naming it makes this a value class:
  #  Python owns every C++ QtTaskTree::Forever behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree7ForeverD1Ev'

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

  def __copy__(self) -> Forever:
    """
    Gives a new QtTaskTree::Forever made by Qt's copy constructor: a C++
    QtTaskTree::Forever of its own, which Python owns, holding what this one
    holds.
    """
    return Forever(self)

  def __deepcopy__(self, memo: dict) -> Forever:
    """As '__copy__': C++ copies a QtTaskTree::Forever whole."""
    return Forever(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: Forever) -> None:
    """
    Calls Qt's 'QtTaskTree::Forever::Forever(const QtTaskTree::Forever
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-forever.html#Forever

    Parameters
    ----------

    other : Forever
      Passed on as a value: Qt reads the C++ QtTaskTree::Forever, which stays
      Python's own.
    """
    #  QtTaskTree::Forever::Forever(const QtTaskTree::Forever &other)
    self._noteCreation(Forever, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree7ForeverC1ERKS0_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QList[QtTaskTree.GroupItem])
  def __init__(self, children: QList[QtTaskTree.GroupItem]) -> None:
    """
    Calls Qt's 'QtTaskTree::Forever::Forever(const GroupItems &children)' at
    once, as C++ does: Qt reads what it is handed as it is now: the loop of a
    list of items, run again and again, as C++'s 'Forever { first, second }'.
    Written by hand on 2026-12-14, on the ritual RitualGenerator wrote for
    it.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-forever.html#Forever

    Parameters
    ----------

    children : QList[QtTaskTree.GroupItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays
      Python's own. A list or tuple of Python is made into one first, and
      refused when an element is no item: a task, a group, what
      'onGroupSetup' and its like give, and 'GroupItem(storage)' for a
      storage.
    """
    #  QtTaskTree::Forever::Forever(const GroupItems &children)
    self._noteCreation(Forever, lambda: Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTree7ForeverC1ERK5QListINS_9GroupItemEE',
        self._valueOf(children),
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
