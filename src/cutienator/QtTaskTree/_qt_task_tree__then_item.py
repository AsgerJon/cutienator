"""
QtTaskTree::ThenItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qconditional.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class ThenItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::ThenItem: a plain Python object standing
  in front of one C++ QtTaskTree::ThenItem.

  What exists
  -----------

  Every function of Qt's QtTaskTree::ThenItem that has a ritual and that
  Python can call so far, 1 name in all: 'swap'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ExecutableItem QtTaskTree::ThenItem::operator ExecutableItem()
    const': an operator Python has no name for.
  - Qt's 'ThenItem &QtTaskTree::ThenItem::operator=(const ThenItem &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QtTaskTree::ThenItem::ThenItem(ThenItem &&other)': takes a type
    Python has no way to hand over yet.
  - Qt's 'ElseItem operator>>(const ThenItem &thenItem, const Else
    &elseItem)': gives a value of 'QtTaskTree::ElseItem', which Python cannot
    own: no ritual removes one.
  - Qt's 'ElseIfItem operator>>(const ThenItem &thenItem, const ElseIf
    &elseIfItem)': gives a value of 'QtTaskTree::ElseIfItem', which Python
    cannot own: no ritual removes one.

  What has no ritual
  ------------------

  7 of the 14 functions Qt declares: 3 leans on
  'QExplicitlySharedDataPointer<QtTaskTree; 2 written with the class
  'QtTaskTree; 1 the compiler refuses its ritual as it would be written here;
  1 leans on 'QtTaskTree.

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
  - Each name of Qt's QtTaskTree::ThenItem that has no cute function yet,
    'conditions', holds a function that raises 'NotImplementedError', and its
    docstring says why.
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
        'ritual_ZN10QtTaskTree8ThenItem4swapERS0_', self._addressOf(other),
    )

  @staticmethod
  def conditions(*__, **_) -> Never:
    """
    Qt's 'QList<ConditionData> QtTaskTree::ThenItem::conditions() const': the
    compiler refuses its ritual as it would be written here: unknown type
    name 'ConditionData'; did you mean 'QtTaskTree::ConditionData'?.
    """
    raise NotImplementedError(
        "'QtTaskTree.ThenItem.conditions' has no cute function yet. Qt's "
        "'QList<ConditionData> QtTaskTree::ThenItem::conditions() const': "
        "the compiler refuses its ritual as it would be written here: "
        "unknown type name 'ConditionData'; did you mean "
        "'QtTaskTree::ConditionData'?.")
