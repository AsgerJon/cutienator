"""
QtTaskTree::ThenItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qconditional.h, Qt 6.12.0. Changes made here are lost, save
#  'conditions', written by hand on 2026-12-06, and '__doc__', the class
#  docstring, brought up to date by hand on 2026-12-07 on the conversion
#  operator to an ExecutableItem, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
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


class ThenItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::ThenItem: a plain Python object standing
  in front of one C++ QtTaskTree::ThenItem.

  What exists
  -----------

  Every function of Qt's QtTaskTree::ThenItem that has a ritual and that
  Python can call so far, 2 names in all: 'swap', 'conditions'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ThenItem &QtTaskTree::ThenItem::operator=(const ThenItem &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QtTaskTree::ThenItem::ThenItem(ThenItem &&other)': takes a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  6 of the 14 functions Qt declares: 3 leans on
  'QExplicitlySharedDataPointer<QtTaskTree; 2 written with the class
  'QtTaskTree; 1 leans on 'QtTaskTree.

  What to expect
  --------------

  - The C++ QtTaskTree::ThenItem is created at the first use, not by
    'QtTaskTree::ThenItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::ThenItem.
  - Qt's private 'conditions', whose ritual the compiler refused, is written
    by hand, on three rituals written by hand that read the list where Qt's
    function reads it: 'conditions()' gives a list of tuples
    '(m_condition, m_body)', one for each of Qt's ConditionData, a cute
    QtTaskTree::ExecutableItem (None where Qt holds no condition) and a cute
    QtTaskTree::Group, copies Python owns.
  - Qt's 'ExecutableItem QtTaskTree::ThenItem::operator ExecutableItem()
    const' is 'QtTaskTree.ExecutableItem(thenItem)', the item running the
    conditions, made at once, and every function taking a
    QtTaskTree::ExecutableItem takes a QtTaskTree::ThenItem as well, as in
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
  __qt_class__ = 'QtTaskTree::ThenItem'

  #  Qt's '~ThenItem()'. Naming it makes this a value class: Python owns
  #  every C++ QtTaskTree::ThenItem behind a cute one, and removes it by this
  #  ritual. By hand on 2026-12-26 (the ledger's P353).
  __delete_ritual__ = 'ritual_ZN10QtTaskTree8ThenItemD1Ev'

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

  @overload(WAIT['QtTaskTree.Else'])
  def __rshift__(self, elseItem: QtTaskTree.Else) -> QtTaskTree.ElseItem:
    """
    Calls Qt's 'ElseItem operator>>(const ThenItem &thenItem, const Else
    &elseItem)'. Written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-thenitem.html#operator-gt-gt

    Parameters
    ----------

    elseItem : QtTaskTree.Else
      Passed on as a value: Qt reads the C++ QtTaskTree::Else, which stays
      Python's own.

    Returns
    -------

    QtTaskTree.ElseItem
      A new cute QtTaskTree::ElseItem around the copy Qt gave back. Python
      owns it.
    """
    #  ElseItem operator>>(const ThenItem &thenItem, const Else &elseItem)
    address = Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTreersERKNS_8ThenItemERKNS_4ElseE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(elseItem),
    )
    return QtTaskTree.ElseItem._cuteOwning(address)

  @overload(WAIT['QtTaskTree.ElseIf'])
  def __rshift__(
      self, elseIfItem: QtTaskTree.ElseIf,
  ) -> QtTaskTree.ElseIfItem:
    """
    Calls Qt's 'ElseIfItem operator>>(const ThenItem &thenItem, const ElseIf
    &elseIfItem)'. Written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-thenitem.html#operator-gt-gt

    Parameters
    ----------

    elseIfItem : QtTaskTree.ElseIf
      Passed on as a value: Qt reads the C++ QtTaskTree::ElseIf, which stays
      Python's own.

    Returns
    -------

    QtTaskTree.ElseIfItem
      A new cute QtTaskTree::ElseIfItem around the copy Qt gave back. Python
      owns it.
    """
    #  ElseIfItem operator>>(const ThenItem &thenItem, const ElseIf
    #      &elseIfItem)
    address = Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTreersERKNS_8ThenItemERKNS_6ElseIfE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(elseIfItem),
    )
    return QtTaskTree.ElseIfItem._cuteOwning(address)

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
  def __init__(self, other: ThenItem) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::ThenItem::ThenItem(const
    ThenItem &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-thenitem.html#ThenItem

    Parameters
    ----------

    other : ThenItem
      Passed on as a value: Qt reads the C++ QtTaskTree::ThenItem, which
      stays Python's own.
    """
    #  QtTaskTree::ThenItem::ThenItem(const ThenItem &other)
    self._noteCreation(ThenItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree8ThenItemC1ERKS0_',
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
  def swap(self, other: ThenItem) -> None:
    """
    Calls Qt's 'void QtTaskTree::ThenItem::swap(ThenItem &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-thenitem.html#swap

    Parameters
    ----------

    other : ThenItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtTaskTree::ThenItem::swap(ThenItem &other)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree8ThenItem4swapERS0_', self._valueOf(other),
    )

  def conditions(self) -> list:
    """
    Gives what Qt's 'QList<ConditionData>
    QtTaskTree::ThenItem::conditions() const' gives: the branches of the
    conditional, in their order, each its condition and its body. Written
    by hand on 2026-12-06: Qt's function is private, Qt's library has no
    name for it, and ConditionData is a class of Qt's .cpp file with no
    cute class. So the list is read where Qt's function reads it, by three
    rituals written by hand, and each ConditionData is a tuple of its two
    members.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-thenitem.html

    Returns
    -------

    list
      A Python list of tuples '(m_condition, m_body)', one for each
      ConditionData: 'm_condition' a new cute QtTaskTree::ExecutableItem
      around a copy of the condition, or None where Qt's std::optional
      holds none (Qt makes such a branch only for 'Else', which a ThenItem
      does not hold yet), and 'm_body' a new cute QtTaskTree::Group around
      a copy of the body. Python owns both copies.
    """
    #  QList<ConditionData> QtTaskTree::ThenItem::conditions() const
    from .. import QtTaskTree
    count = self.uglySide.call('ritual_cute_then_item_condition_count')
    found = []
    for index in range(count):
      address = self.uglySide.call(
          'ritual_cute_then_item_condition_at', index,
      )
      if address is None:
        condition = None
      else:
        condition = QtTaskTree.ExecutableItem._cuteOwning(address)
      address = self.uglySide.call('ritual_cute_then_item_body_at', index)
      found.append((condition, QtTaskTree.Group._cuteOwning(address)))
    return found
