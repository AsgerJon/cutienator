"""
QtTaskTree::ElseIfItem binding of the Qt C++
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


class ElseIfItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::ElseIfItem: a plain Python object
  standing in front of one C++ QtTaskTree::ElseIfItem.

  What exists
  -----------

  Every function of Qt's QtTaskTree::ElseIfItem that has a ritual and that
  Python can call so far, 1 name in all: 'swap'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ElseIfItem &QtTaskTree::ElseIfItem::operator=(const ElseIfItem
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QtTaskTree::ElseIfItem::ElseIfItem(ElseIfItem &&other)': takes a
    type Python has no way to hand over yet.
  - Qt's 'ThenItem operator>>(const ElseIfItem &elseIfItem, const Then
    &thenItem)': gives a value of 'QtTaskTree::ThenItem', which Python cannot
    own: no ritual removes one.

  What has no ritual
  ------------------

  6 of the 11 functions Qt declares: 2 leans on
  'QExplicitlySharedDataPointer<QtTaskTree; 1 written with the class
  'QtTaskTree; 1 the compiler refuses its ritual as it would be written here;
  1 Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file; 1 leans on 'QtTaskTree.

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
  - Each name of Qt's QtTaskTree::ElseIfItem that has no cute function yet,
    'conditions', 'nextCondition', holds a function that raises
    'NotImplementedError', and its docstring says why.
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
        'ritual_ZN10QtTaskTree10ElseIfItem4swapERS0_',
        self._addressOf(other),
    )

  @staticmethod
  def conditions(*__, **_) -> Never:
    """
    Qt's 'QList<ConditionData> QtTaskTree::ElseIfItem::conditions() const':
    the compiler refuses its ritual as it would be written here: unknown type
    name 'ConditionData'; did you mean 'QtTaskTree::ConditionData'?.
    """
    raise NotImplementedError(
        "'QtTaskTree.ElseIfItem.conditions' has no cute function yet. Qt's "
        "'QList<ConditionData> QtTaskTree::ElseIfItem::conditions() const': "
        "the compiler refuses its ritual as it would be written here: "
        "unknown type name 'ConditionData'; did you mean "
        "'QtTaskTree::ConditionData'?.")

  @staticmethod
  def nextCondition(*__, **_) -> Never:
    """
    Qt's 'ExecutableItem QtTaskTree::ElseIfItem::nextCondition() const': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type 'constT' (aka
    'QtTaskTree::ElseIfItemPrivate').
    """
    raise NotImplementedError(
        "'QtTaskTree.ElseIfItem.nextCondition' has no cute function yet. "
        "Qt's 'ExecutableItem QtTaskTree::ElseIfItem::nextCondition() "
        "const': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'constT' (aka 'QtTaskTree::ElseIfItemPrivate').")
