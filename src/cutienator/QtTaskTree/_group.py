"""
QtTaskTree::Group binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost, save
#  '_ownGroupItem', 'onGroupDone', 'onGroupSetup', 'wrapGroupDone',
#  'wrapGroupSetup', written by hand on 2026-12-06, and '__init__',
#  written by hand on 2026-12-07 (its form taking a list of items on
#  2026-12-14), and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtCore import QList
from .. import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Union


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

  Every function of Qt's QtTaskTree::Group that has a ritual and that Python
  can call so far, 2 names in all: 'onGroupSetup', 'onGroupDone'. It can be
  made from Python, in 3 ways, of a list of items among them; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::Group::Group(std::initializer_list<GroupItem>
    children)': takes a type Python has no way to hand over yet.
  - Qt's 'QtTaskTree::Group::~Group()': the destructor: Python removes its
    C++ QtTaskTree::Group by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 a template, 'wrapGroupSetup' and
  'wrapGroupDone', which are written by hand in Python and need none. Two
  more templates, 'onGroupSetup' and 'onGroupDone', have a ritual written by
  hand each.

  What to expect
  --------------

  - The C++ QtTaskTree::Group is created by 'QtTaskTree::Group(...)' at once
    where it is handed a list or a QtTaskTree::Forever, which Qt reads as
    it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTaskTree::Group back gives a copy the ritual made
    for Python, in a new cute QtTaskTree::Group.
  - Qt's templates taking a handler, 'onGroupSetup' and 'onGroupDone', are
    written by hand: any callable of Python is taken, as
    'Group.onGroupSetup(function)' and 'Group.onGroupDone(function,
    callDone)'. A setup handler takes nothing and gives a
    'QtTaskTree.SetupResult' or nothing. A done handler takes the
    'QtTaskTree.DoneWith' or nothing and gives a 'QtTaskTree.DoneResult', a
    bool or nothing, or is a 'DoneResult' itself. A function that can be
    called in no such way is refused with 'TypeError' and never reaches
    C++; one giving anything else raises 'TypeError' when Qt calls it.
  - Python holds a handler as long as a copy of the item Qt gives may call
    it, a recipe and a running task tree among them, and lets go of it
    with the last one. What a handler raises is raised where Python next
    comes back from Qt, and Qt is told the group failed.
  - The QtTaskTree::GroupItem the two give is a copy made for Python, which
    Python owns: it is removed when its cute object goes.
  - 'wrapGroupSetup' and 'wrapGroupDone', their inner steps, give the
    function of Python that calls the handler as Qt's own wrapping does.
  - Qt's 'Group QtTaskTree::Forever::operator Group() const' is
    'QtTaskTree.Group(forever)', the group a QtTaskTree::Forever stands
    for, made at once, and every function taking a QtTaskTree::Group takes
    a QtTaskTree::Forever as well, as in C++; see '__init__'. Written by
    hand.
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

  #  What C++ makes a QtTaskTree::Group of, unasked, where one is taken:
  #  written by hand on 2026-12-07, a QtTaskTree::Forever, whose 'operator
  #  Group()' C++ calls unasked. A call given one where a QtTaskTree::Group
  #  is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QtTaskTree::Forever',)

  #  Qt's '~QtTaskTree::Group()'. Naming it makes this a value class: Python
  #  owns every C++ QtTaskTree::Group behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree5GroupD1Ev'

  @staticmethod
  def _ownGroupItem(address: int) -> QtTaskTree.GroupItem:
    """
    Gives a new cute QtTaskTree::GroupItem around the copy a ritual of
    'onGroupSetup' or 'onGroupDone' made with 'new', which Python owns and
    removes by the ritual of QtTaskTree::Group for it. Written by hand,
    when QtTaskTree::GroupItem named no '__delete_ritual__'; since
    2026-12-07 it names this ritual, written by hand there too, so this
    gives what 'GroupItem._cuteOwning' gives.
    """
    item = QtTaskTree.GroupItem._cuteAnew(address)
    item.uglySide.setDeleteRitual('ritual_cute_group_item_drop')
    return item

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
    self._noteCreation(Group, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree5GroupC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(QList[QtTaskTree.GroupItem])
  def __init__(self, children: QList[QtTaskTree.GroupItem]) -> None:
    """
    Calls Qt's 'QtTaskTree::Group::Group(const GroupItems &children)' at
    once, as C++ does: Qt reads what it is handed as it is now: the group
    of a list of items, as C++'s 'Group { first, second }'. Written by
    hand on 2026-12-14, on the ritual RitualGenerator wrote for it.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-group.html#Group

    Parameters
    ----------

    children : QList[QtTaskTree.GroupItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays
      Python's own. A list or tuple of Python is made into one first, and
      refused when an element is no item: a task, a group, what
      'onGroupSetup' and its like give, and 'GroupItem(storage)' for a
      storage.
    """
    #  QtTaskTree::Group::Group(const GroupItems &children)
    self._noteCreation(Group, lambda: Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTree5GroupC1ERK5QListINS_9GroupItemEE',
        self._valueOf(children),
    ))
    self._getUglySide()

  @overload(QtTaskTree.Forever)
  def __init__(self, forever: QtTaskTree.Forever) -> None:
    """
    Makes the group a loop forever stands for, as C++ makes it with Qt's
    'Group QtTaskTree::Forever::operator Group() const':
    'QtTaskTree.Group(forever)', a group holding the loop. Written by hand
    on 2026-12-07, on the ritual of the operator in the ritual file of
    QtTaskTree::Forever.

    The group is made at once, not at the first use, as C++ makes it where
    it is asked for.

    Qt's own words: Qt documents the class, not its operator:
    https://doc.qt.io/qt-6/qttasktree-forever.html

    Parameters
    ----------

    forever : QtTaskTree.Forever
      Qt reads the C++ QtTaskTree::Forever, which stays Python's own.
    """
    #  Group QtTaskTree::Forever::operator Group() const
    self._noteCreation(Group, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZNK10QtTaskTree7ForevercvNS_5GroupEEv',
        self._valueOf(forever),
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

  @staticmethod
  @overload(QtTaskTree.DoneResult)
  @overload(Callable)
  @overload(QtTaskTree.DoneResult, QtTaskTree.CallDone)
  @overload(Callable, QtTaskTree.CallDone)
  def onGroupDone(
      handler: Union[Callable, QtTaskTree.DoneResult],
      callDone: QtTaskTree.CallDone = QtTaskTree.CallDoneFlag.Always,
  ) -> QtTaskTree.GroupItem:
    """
    Gives the item that has a function called as its group is done, as
    Qt's template 'GroupItem QtTaskTree::Group::onGroupDone(Handler
    &&handler, CallDone callDone)' does: 'Group.onGroupDone(function)', or
    with the results it is called at, 'Group.onGroupDone(function,
    QtTaskTree.CallDoneFlag.OnError)'. Written by hand: a ritual written by
    hand runs Qt's template with a functor of C++ that calls what
    'wrapGroupDone' gives for the handler.

    Qt keeps the functor in the item and in every copy of it, a recipe and
    a running task tree among them, and Python holds the handler exactly as
    long: it is let go when the last copy goes. What the handler raises,
    and 'TypeError' where it gives anything but a DoneResult, a bool or
    nothing, is raised where Python was, by 'Rituals.keepException', and
    Qt is told 'DoneResult.Error'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-group.html#onGroupDone

    Parameters
    ----------

    handler : Union[Callable, QtTaskTree.DoneResult]
      A function taking the 'QtTaskTree.DoneWith' the group is done with,
      or nothing, and giving a 'QtTaskTree.DoneResult', a bool or nothing;
      or a 'DoneResult', which the group is then done with. See
      'wrapGroupDone'.

    callDone : QtTaskTree.CallDone
      Passed on as its number. May be left out, as in Qt: it is then
      'CallDoneFlag.Always'.

    Returns
    -------

    QtTaskTree.GroupItem
      A new cute QtTaskTree::GroupItem around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    TypeError
      The handler can be called neither with the DoneWith nor with
      nothing, which the C++ compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    wrapped = Group.wrapGroupDone(handler)
    address = Group._keepForQt(
        'ritual_cute_on_group_done',
        lambda number: wrapped(QtTaskTree.DoneWith(number)).value,
        QtTaskTree.DoneResult.Error.value, (ctypes.c_int, ctypes.c_int),
        callDone.value)
    return Group._ownGroupItem(address)

  @staticmethod
  @overload(Callable)
  def onGroupSetup(handler: Callable) -> QtTaskTree.GroupItem:
    """
    Gives the item that has a function called as its group starts, as Qt's
    template 'GroupItem QtTaskTree::Group::onGroupSetup(Handler &&handler)'
    does: 'Group.onGroupSetup(function)'. Written by hand: a ritual written
    by hand runs Qt's template with a functor of C++ that calls what
    'wrapGroupSetup' gives for the handler.

    Qt keeps the functor in the item and in every copy of it, a recipe and
    a running task tree among them, and Python holds the handler exactly as
    long: it is let go when the last copy goes. What the handler raises,
    and 'TypeError' where it gives anything but a SetupResult or nothing,
    is raised where Python was, by 'Rituals.keepException', and Qt is told
    'SetupResult.StopWithError'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-group.html#onGroupSetup

    Parameters
    ----------

    handler : Callable
      A function taking nothing and giving a 'QtTaskTree.SetupResult' or
      nothing. See 'wrapGroupSetup'.

    Returns
    -------

    QtTaskTree.GroupItem
      A new cute QtTaskTree::GroupItem around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    TypeError
      The handler cannot be called with nothing, which the C++ compiler
      refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    wrapped = Group.wrapGroupSetup(handler)
    address = Group._keepForQt(
        'ritual_cute_on_group_setup', lambda: wrapped().value,
        QtTaskTree.SetupResult.StopWithError.value, (ctypes.c_int,))
    return Group._ownGroupItem(address)

  @staticmethod
  @overload(QtTaskTree.DoneResult)
  def wrapGroupDone(handler: QtTaskTree.DoneResult) -> Callable:
    """
    Gives the group done handler Qt keeps for a 'QtTaskTree.DoneResult',
    as Qt's template 'GroupDoneHandler
    QtTaskTree::Group::wrapGroupDone(Handler &&handler)' does for a handler
    that is one, the inner step of 'onGroupDone': a function taking the
    'QtTaskTree.DoneWith' and giving that DoneResult, whatever the group is
    done with. Written by hand, in Python.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-group.html#wrapGroupDone
    """

    def groupDoneHandler(
        result: QtTaskTree.DoneWith,
    ) -> QtTaskTree.DoneResult:
      """Gives the DoneResult for Qt."""
      return handler

    return groupDoneHandler

  @staticmethod
  @overload(Callable)
  def wrapGroupDone(handler: Callable) -> Callable:
    """
    Gives the group done handler Qt keeps for a function, as Qt's template
    'GroupDoneHandler QtTaskTree::Group::wrapGroupDone(Handler &&handler)'
    does, the inner step of 'onGroupDone': a function taking the
    'QtTaskTree.DoneWith' the group is done with and giving a
    'QtTaskTree.DoneResult'. Written by hand, in Python.

    It calls the handler with the DoneWith, or with nothing where the
    handler takes nothing, and gives, as Qt's does for a handler of C++
    giving each: the DoneResult the handler gave; 'DoneResult.Success' for
    True and 'DoneResult.Error' for False; and where it gave nothing,
    'DoneResult.Success' where the group is done with 'DoneWith.Success'
    and 'DoneResult.Error' else. C++ refuses any other handler as it
    compiles. Python refuses one it can call neither way here, and one
    giving anything else when it is called, with 'TypeError' each.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-group.html#wrapGroupDone

    Raises
    ------

    TypeError
      The handler can be called neither with the DoneWith nor with
      nothing.
    """
    count = Group._countTaken(
        handler, 1, 'a group done handler it can call with the DoneWith '
        'or with nothing')

    def groupDoneHandler(
        result: QtTaskTree.DoneWith,
    ) -> QtTaskTree.DoneResult:
      """Calls the handler and gives the DoneResult for Qt."""
      given = handler(result) if count else handler()
      if isinstance(given, QtTaskTree.DoneResult):
        return given
      if given is None:
        #  As Qt's 'toDoneResult(result == DoneWith::Success)' for a
        #  handler giving nothing.
        given = result is QtTaskTree.DoneWith.Success
      if given is True:
        return QtTaskTree.DoneResult.Success
      if given is False:
        return QtTaskTree.DoneResult.Error
      infoSpec = """A group done handler gives a DoneResult, a bool or
      nothing, and %r gave %r."""
      raise TypeError(' '.join((infoSpec % (handler, given)).split()))

    return groupDoneHandler

  @staticmethod
  @overload(Callable)
  def wrapGroupSetup(handler: Callable) -> Callable:
    """
    Gives the group setup handler Qt keeps for a function, as Qt's template
    'GroupSetupHandler QtTaskTree::Group::wrapGroupSetup(Handler
    &&handler)' does, the inner step of 'onGroupSetup': a function taking
    nothing and giving a 'QtTaskTree.SetupResult'. Written by hand, in
    Python.

    It calls the handler and gives the SetupResult the handler gave, or
    'SetupResult.Continue' where it gave nothing, as Qt's does for a
    handler of C++ giving 'void'. C++ refuses any other handler as it
    compiles. Python refuses one it cannot call with nothing here, and one
    giving anything else when it is called, with 'TypeError' each.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-group.html#wrapGroupSetup

    Raises
    ------

    TypeError
      The handler cannot be called with nothing.
    """
    Group._countTaken(
        handler, 0, 'a group setup handler it can call with nothing')

    def groupSetupHandler() -> QtTaskTree.SetupResult:
      """Calls the handler and gives the SetupResult for Qt."""
      given = handler()
      if given is None:
        return QtTaskTree.SetupResult.Continue
      if isinstance(given, QtTaskTree.SetupResult):
        return given
      infoSpec = """A group setup handler gives a SetupResult or nothing,
      and %r gave %r."""
      raise TypeError(' '.join((infoSpec % (handler, given)).split()))

    return groupSetupHandler
