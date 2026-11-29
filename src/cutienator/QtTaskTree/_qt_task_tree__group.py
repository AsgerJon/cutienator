"""
QtTaskTree::Group binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtCore import QList
from . import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class Group(QtTaskTree.ExecutableItem):
  """
  The cute side of Qt's QtTaskTree::Group: a plain Python object standing in
  front of one C++ QtTaskTree::Group.

  It is built on the cute 'QtTaskTree::ExecutableItem', as Qt's
  QtTaskTree::Group is built on Qt's QtTaskTree::ExecutableItem, and has
  everything that class has.

  C++ hands a QtTaskTree::Group around as a copy, so every C++
  QtTaskTree::Group behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtTaskTree::Group yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::Group::Group(std::initializer_list<GroupItem>
    children)': takes a type Python has no way to hand over yet.
  - Qt's 'QtTaskTree::Group::~Group()': the destructor: Python removes its
    C++ QtTaskTree::Group by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 4 a template.

  What to expect
  --------------

  - The C++ QtTaskTree::Group is created at the first use, not by
    'QtTaskTree::Group(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTaskTree::Group back gives a copy the ritual made
    for Python, in a new cute QtTaskTree::Group.
  - Each name of Qt's QtTaskTree::Group that has no cute function yet,
    'onGroupDone', 'onGroupSetup', 'wrapGroupDone', 'wrapGroupSetup', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::Group'

  #  Qt's '~QtTaskTree::Group()'. Naming it makes this a value class: Python
  #  owns every C++ QtTaskTree::Group behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree5GroupD1Ev'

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

  def __copy__(self) -> Group:
    """
    Gives a new QtTaskTree::Group made by Qt's copy constructor: a C++
    QtTaskTree::Group of its own, which Python owns, holding what this one
    holds.
    """
    return Group(self)

  def __deepcopy__(self, memo: dict) -> Group:
    """As '__copy__': C++ copies a QtTaskTree::Group whole."""
    return Group(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[QtTaskTree.GroupItem])
  def __init__(self, children: QList[QtTaskTree.GroupItem]) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::Group::Group(const GroupItems
    &children)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-group.html#Group

    Parameters
    ----------

    children : QList[QtTaskTree.GroupItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QtTaskTree::Group::Group(const GroupItems &children)
    self._noteCreation(Group, lambda: Rituals.call(
        'ritual_ZN10QtTaskTree5GroupC1ERK5QListINS_9GroupItemEE',
        self._valueOf(children),
    ))

  @overload(THIS)
  def __init__(self, other: Group) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::Group::Group(const
    QtTaskTree::Group &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-group.html#Group

    Parameters
    ----------

    other : Group
      Passed on as a value: Qt reads the C++ QtTaskTree::Group, which stays
      Python's own.
    """
    #  QtTaskTree::Group::Group(const QtTaskTree::Group &other)
    self._noteCreation(Group, lambda: Rituals.call(
        'ritual_ZN10QtTaskTree5GroupC1ERKS0_', self._valueOf(other),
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

  @staticmethod
  def onGroupDone(*__, **_) -> Never:
    """
    Qt's 'QtTaskTree::Group::onGroupDone': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QtTaskTree.Group.onGroupDone' has no cute function yet. Qt's "
        "'QtTaskTree::Group::onGroupDone': a template: a pattern and no "
        "single function.")

  @staticmethod
  def onGroupSetup(*__, **_) -> Never:
    """
    Qt's 'QtTaskTree::Group::onGroupSetup': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QtTaskTree.Group.onGroupSetup' has no cute function yet. Qt's "
        "'QtTaskTree::Group::onGroupSetup': a template: a pattern and no "
        "single function.")

  @staticmethod
  def wrapGroupDone(*__, **_) -> Never:
    """
    Qt's 'QtTaskTree::Group::wrapGroupDone': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QtTaskTree.Group.wrapGroupDone' has no cute function yet. Qt's "
        "'QtTaskTree::Group::wrapGroupDone': a template: a pattern and no "
        "single function.")

  @staticmethod
  def wrapGroupSetup(*__, **_) -> Never:
    """
    Qt's 'QtTaskTree::Group::wrapGroupSetup': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QtTaskTree.Group.wrapGroupSetup' has no cute function yet. Qt's "
        "'QtTaskTree::Group::wrapGroupSetup': a template: a pattern and no "
        "single function.")
