"""
QtTaskTree::ElseIfItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qconditional.h, Qt 6.12.0. Changes made here are lost, save
#  'conditions', 'nextCondition', written by hand on 2026-12-06 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
#  Edited by hand on 2026-12-26 (the ledger's P353): '__delete_ritual__' and
#  '__rshift__'.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from .. import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class ElseIfItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::ElseIfItem: a plain Python object
  standing in front of one C++ QtTaskTree::ElseIfItem.

  What exists
  -----------

  Every function of Qt's QtTaskTree::ElseIfItem that has a ritual and that
  Python can call so far, 3 names in all: 'swap', 'conditions',
  'nextCondition'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ElseIfItem &QtTaskTree::ElseIfItem::operator=(const ElseIfItem
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QtTaskTree::ElseIfItem::ElseIfItem(ElseIfItem &&other)': takes a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 2 leans on
  'QExplicitlySharedDataPointer<QtTaskTree; 1 written with the class
  'QtTaskTree; 1 leans on 'QtTaskTree. 'conditions' and 'nextCondition' are
  written by hand, on rituals written by hand and on Qt's code of them,
  copied from Qt's source into the ritual file.

  What to expect
  --------------

  - The C++ QtTaskTree::ElseIfItem is created at the first use, not by
    'QtTaskTree::ElseIfItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::ElseIfItem.
  - Qt's private 'conditions' and 'nextCondition' are written by hand:
    'item.conditions()' gives a list with a tuple (condition, body) for
    each branch before the 'ElseIf', the condition a
    QtTaskTree::ExecutableItem, or None where Qt's std::optional holds
    none (only an 'Else' leaves it so, and no 'Else' stands before an
    'ElseIf'), and the body a QtTaskTree::Group; 'item.nextCondition()'
    gives the condition of the 'ElseIf'. Each is a copy Python owns.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::ElseIfItem'

  #  Qt's '~ElseIfItem()'. Naming it makes this a value class: Python owns
  #  every C++ QtTaskTree::ElseIfItem behind a cute one, and removes it by
  #  this ritual. By hand on 2026-12-26 (the ledger's P353).
  __delete_ritual__ = 'ritual_ZN10QtTaskTree10ElseIfItemD1Ev'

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

  @overload(WAIT['QtTaskTree.Then'])
  def __rshift__(self, thenItem: QtTaskTree.Then) -> QtTaskTree.ThenItem:
    """
    Calls Qt's 'ThenItem operator>>(const ElseIfItem &elseIfItem, const Then
    &thenItem)'. Written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-elseifitem.html#operator-gt-gt

    Parameters
    ----------

    thenItem : QtTaskTree.Then
      Passed on as a value: Qt reads the C++ QtTaskTree::Then, which stays
      Python's own.

    Returns
    -------

    QtTaskTree.ThenItem
      A new cute QtTaskTree::ThenItem around the copy Qt gave back. Python
      owns it.
    """
    #  ThenItem operator>>(const ElseIfItem &elseIfItem, const Then
    #      &thenItem)
    address = Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTreersERKNS_10ElseIfItemERKNS_4ThenE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(thenItem),
    )
    return QtTaskTree.ThenItem._cuteOwning(address)

  @overload.fallback
  def __rshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: ElseIfItem) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::ElseIfItem::ElseIfItem(const
    ElseIfItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-elseifitem.html#ElseIfItem

    Parameters
    ----------

    other : ElseIfItem
      Passed on as a value: Qt reads the C++ QtTaskTree::ElseIfItem, which
      stays Python's own.
    """
    #  QtTaskTree::ElseIfItem::ElseIfItem(const ElseIfItem &other)
    self._noteCreation(ElseIfItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree10ElseIfItemC1ERKS0_',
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
  def swap(self, other: ElseIfItem) -> None:
    """
    Calls Qt's 'void QtTaskTree::ElseIfItem::swap(ElseIfItem &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-elseifitem.html#swap

    Parameters
    ----------

    other : ElseIfItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtTaskTree::ElseIfItem::swap(ElseIfItem &other)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree10ElseIfItem4swapERS0_', self._valueOf(other),
    )

  def conditions(self) -> list:
    """
    Gives the branches the conditional expression holds before the
    'ElseIf' of this item, as Qt's private 'QList<ConditionData>
    QtTaskTree::ElseIfItem::conditions() const' does: one for the 'If' and
    one for each 'ElseIf' after it, in their order, each with its 'Then'.
    Written by hand: the compiler refused the generated ritual, which named
    Qt's class 'QtTaskTree::ConditionData', declared in Qt's header and
    written in Qt's .cpp file alone, and Qt's library carries the function
    under no name. The ritual file holds a copy of Qt's code of both, and
    rituals written by hand give the list and read it.

    Python has no class for a ConditionData, a condition Qt may leave
    empty and a body: each is a tuple of the two, as in C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-elseifitem.html

    Returns
    -------

    list
      A 'List[Tuple[Optional[QtTaskTree.ExecutableItem],
      QtTaskTree.Group]]': for each ConditionData, its condition, None
      where it holds none (std::nullopt: only an 'Else' leaves it so, and
      no 'Else' stands before an 'ElseIf'), and its body. Each is a new
      cute object around a copy Qt gave, which Python owns.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from .. import QtTaskTree
    #  QList<ConditionData> QtTaskTree::ElseIfItem::conditions() const
    found = self.uglySide.call('ritual_cute_else_if_item_conditions')
    try:
      size = Rituals.callFrom(
          'QtTaskTree', 'ritual_cute_else_if_item_conditions_size', found)
      branches = []
      for i in range(size):
        condition = Rituals.callFrom(
            'QtTaskTree', 'ritual_cute_else_if_item_condition_at', found, i)
        body = Rituals.callFrom(
            'QtTaskTree', 'ritual_cute_else_if_item_body_at', found, i)
        branches.append((
            None if condition is None else
            QtTaskTree.ExecutableItem._cuteOwning(condition),
            QtTaskTree.Group._cuteOwning(body),
        ))
    finally:
      Rituals.callFrom(
          'QtTaskTree', 'ritual_cute_else_if_item_conditions_drop', found)
    return branches

  def nextCondition(self) -> QtTaskTree.ExecutableItem:
    """
    Gives the condition of the 'ElseIf' of this item, as Qt's private
    'ExecutableItem QtTaskTree::ElseIfItem::nextCondition() const' does:
    the one a 'Then' after it joins to its body. Written by hand: Qt's
    library carries the function under no name, and Qt's code of it reads
    'QtTaskTree::ElseIfItemPrivate', which stands in Qt's .cpp file alone.
    The ritual file holds a copy of both, and a ritual written by hand
    calls it.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-elseifitem.html

    Returns
    -------

    QtTaskTree.ExecutableItem
      A new cute QtTaskTree::ExecutableItem around the copy Qt gave back.
      Python owns it.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from .. import QtTaskTree
    #  ExecutableItem QtTaskTree::ElseIfItem::nextCondition() const
    address = self.uglySide.call('ritual_cute_else_if_item_next_condition')
    return QtTaskTree.ExecutableItem._cuteOwning(address)
