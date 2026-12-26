"""
QtTaskTree::GroupItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost, save
#  'groupHandler', written by hand on 2026-12-06, and 'addChildren', written
#  by hand on 2026-12-07, and '__init__' (its forms taking a storage and a
#  list of items) and '__implicit_from__', written by hand on 2026-12-14, and
#  'GroupData.m_groupHandler', written by hand on 2026-12-22, and
#  'GroupData.m_parallelLimit', 'GroupData.m_workflowPolicy', written by hand
#  on 2026-12-22, and '__init__' (its form taking a choice) and
#  '__implicit_from__' on 2026-12-26 (the ledger's P353), and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from .. import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional


class GroupItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::GroupItem: a plain Python object standing
  in front of one C++ QtTaskTree::GroupItem.

  What exists
  -----------

  Every function of Qt's QtTaskTree::GroupItem that has a ritual and that
  Python can call so far, 4 names in all: 'swap', 'taskHandler',
  'groupHandler', 'addChildren'. It can be made from Python, in 8 ways, of
  a list of items among them; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::GroupItem::GroupItem(std::initializer_list<GroupItem>
    children)': takes a type Python has no way to hand over yet.
  - Qt's 'GroupItem &QtTaskTree::GroupItem::operator=(const GroupItem
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QtTaskTree::GroupItem::GroupItem(GroupItem &&other)': takes a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 19 functions Qt declares: 2 leans on
  'QExplicitlySharedDataPointer<QtTaskTree; 1 a template; 1 written with the
  class 'QtTaskTree.

  What to expect
  --------------

  - The C++ QtTaskTree::GroupItem is created by 'QtTaskTree::GroupItem(...)'
    at once where it is handed a list, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Every C++ QtTaskTree::GroupItem behind a cute one that Python made, or
    that a ritual made as a copy for Python, is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', written by hand on
    2026-12-07, when the cute object goes.
  - Qt's protected 'addChildren' is written by hand, as
    'item.addChildren([first, second])': the list is
    'QList[QtTaskTree.GroupItem]', Qt's 'GroupItems', or a list or tuple
    of Python made into one, whose rituals are written by hand in the
    ritual file of QtTaskTree::GroupItem.
  - Qt's static 'groupHandler' is written by hand, as
    'GroupItem.groupHandler(handler)': the QtTaskTree::GroupItem it gives
    is Python's own, removed by the ritual QtTaskTree::Group has for the
    items of 'Group.onGroupSetup' and 'Group.onGroupDone'.
  """

  #  The enums Qt writes inside QtTaskTree::GroupItem, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QtTaskTree::GroupItem::Type' of Qt, with the 5 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    List = Kee[int](0)
    Group = Kee[int](1)
    GroupData = Kee[int](2)
    Storage = Kee[int](3)
    TaskHandler = Kee[int](4)

  #  The classes Qt writes inside QtTaskTree::GroupItem, each a class in here
  #  as in C++.

  class GroupData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QtTaskTree::GroupItem::GroupData: a plain Python
    object standing in front of one C++ QtTaskTree::GroupItem::GroupData.

    C++ hands a QtTaskTree::GroupItem::GroupData around as a copy, so every
    C++ QtTaskTree::GroupItem::GroupData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QtTaskTree::GroupItem::GroupData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QtTaskTree::GroupItem::GroupData that Python can read are attributes, 3
    in all: 'm_groupHandler', 'm_parallelLimit', 'm_workflowPolicy'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtTaskTree::GroupItem::GroupData::~GroupData()': the destructor:
      Python removes its C++ QtTaskTree::GroupItem::GroupData by it, and has
      no other use for it.
    - Qt's 'reads the data member std::optional<Iterator>
      QtTaskTree::GroupItem::GroupData::m_iterator': gives a value of
      'QtTaskTree::Iterator', which Python cannot own: no ritual removes one.

    What to expect
    --------------

    - The C++ QtTaskTree::GroupItem::GroupData is created by
      'QtTaskTree::GroupItem::GroupData(...)' at once where it is handed a
      cute object, a list, a map or memory, which Qt reads as it is then, as
      C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QtTaskTree::GroupItem::GroupData back gives a copy
      the ritual made for Python, in a new cute
      QtTaskTree::GroupItem::GroupData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtTaskTree::GroupItem::GroupData'

    #  Qt's '~QtTaskTree::GroupItem::GroupData()'. Naming it makes this a
    #  value class: Python owns every C++ QtTaskTree::GroupItem::GroupData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QtTaskTree9GroupItem9GroupDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QtTaskTree::GroupItem::GroupData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_groupHandler = Field()
    m_parallelLimit = Field()
    m_workflowPolicy = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_groupHandler.GET
    def _getM_groupHandler(self) -> GroupItem.GroupHandler:
      """
      Reads Qt's data member 'GroupHandler
      QtTaskTree::GroupItem::GroupData::m_groupHandler' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QtTaskTree::GroupItem::GroupData. It keeps this object
      alive while it is held.
      """
      #  reads the data member GroupHandler
      #      QtTaskTree::GroupItem::GroupData::m_groupHandler
      address = self.uglySide.call(
          'ritual_get_10QtTaskTree9GroupItem9GroupData14m_groupHandler',
      )
      return GroupItem.GroupHandler._cuteInside(address, self)

    @m_parallelLimit.GET
    def _getM_parallelLimit(self) -> Optional[int]:
      """
      Reads Qt's data member 'std::optional<int>
      QtTaskTree::GroupItem::GroupData::m_parallelLimit'.
      """
      #  reads the data member std::optional<int>
      #      QtTaskTree::GroupItem::GroupData::m_parallelLimit
      address = self.uglySide.call(
          'ritual_get_10QtTaskTree9GroupItem9GroupData15m_parallelLimit',
      )
      if address is None:
        return None
      found = ctypes.c_longlong.from_address(address).value
      return found

    @m_workflowPolicy.GET
    def _getM_workflowPolicy(self) -> Optional[QtTaskTree.WorkflowPolicy]:
      """
      Reads Qt's data member 'std::optional<QtTaskTree::WorkflowPolicy>
      QtTaskTree::GroupItem::GroupData::m_workflowPolicy'.
      """
      #  reads the data member std::optional<WorkflowPolicy>
      #      QtTaskTree::GroupItem::GroupData::m_workflowPolicy
      address = self.uglySide.call(
          'ritual_get_10QtTaskTree9GroupItem9GroupData16m_workflowPolicy',
      )
      if address is None:
        return None
      found = ctypes.c_longlong.from_address(address).value
      return QtTaskTree.WorkflowPolicy(found)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_groupHandler.SET
    def _setM_groupHandler(self, value: GroupItem.GroupHandler) -> None:
      """
      Writes Qt's data member 'GroupHandler
      QtTaskTree::GroupItem::GroupData::m_groupHandler'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, GroupItem.GroupHandler):
        raise TypeException('m_groupHandler', value, GroupItem.GroupHandler)
      #  writes the data member GroupHandler
      #      QtTaskTree::GroupItem::GroupData::m_groupHandler
      self.uglySide.call(
          'ritual_set_10QtTaskTree9GroupItem9GroupData14m_groupHandler',
          self._valueOf(value),
      )

    @m_parallelLimit.SET
    def _setM_parallelLimit(self, value: Optional[int]) -> None:
      """
      Writes Qt's data member 'std::optional<int>
      QtTaskTree::GroupItem::GroupData::m_parallelLimit': a whole number, 0
      for no limit, or None for none said. Written by hand on 2026-12-22.
      Anything else is refused with 'TypeException', a number below 0 with
      'ValueError', as Qt would start no task of such a group and wait for
      them for ever, and one an int of C++ cannot hold with 'OverflowError'.
      """
      if value is None:
        held = address = None
      else:
        if isinstance(value, bool) or not isinstance(value, int):
          raise TypeException('m_parallelLimit', value, int, type(None))
        if value < 0:
          infoSpec = """'m_parallelLimit' is how many tasks run at once, or 0
          for no limit, not %d."""
          raise ValueError(' '.join((infoSpec % value).split()))
        self._checkWhole(
            ctypes.c_int, value, "'m_parallelLimit' is", 'int')
        held = ctypes.c_longlong(value)
        address = ctypes.addressof(held)
      #  writes the data member std::optional<int>
      #      QtTaskTree::GroupItem::GroupData::m_parallelLimit
      self.uglySide.call(
          'ritual_set_10QtTaskTree9GroupItem9GroupData15m_parallelLimit',
          address,
      )

    @m_workflowPolicy.SET
    def _setM_workflowPolicy(
        self, value: Optional[QtTaskTree.WorkflowPolicy]) -> None:
      """
      Writes Qt's data member 'std::optional<QtTaskTree::WorkflowPolicy>
      QtTaskTree::GroupItem::GroupData::m_workflowPolicy': a member of
      'QtTaskTree.WorkflowPolicy', or None for none said. Written by hand on
      2026-12-22. Anything else is refused with 'TypeException'.
      """
      if value is None:
        held = address = None
      else:
        if not isinstance(value, QtTaskTree.WorkflowPolicy):
          raise TypeException(
              'm_workflowPolicy', value, QtTaskTree.WorkflowPolicy,
              type(None))
        held = ctypes.c_longlong(value.value)
        address = ctypes.addressof(held)
      #  writes the data member std::optional<WorkflowPolicy>
      #      QtTaskTree::GroupItem::GroupData::m_workflowPolicy
      self.uglySide.call(
          'ritual_set_10QtTaskTree9GroupItem9GroupData16m_workflowPolicy',
          address,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GroupData:
      """
      Gives a new QtTaskTree::GroupItem::GroupData made by Qt's copy
      constructor: a C++ QtTaskTree::GroupItem::GroupData of its own, which
      Python owns, holding what this one holds.
      """
      return GroupItem.GroupData(self)

    def __deepcopy__(self, memo: dict) -> GroupData:
      """As '__copy__': C++ copies a QtTaskTree::GroupItem::GroupData whole."""
      return GroupItem.GroupData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QtTaskTree::GroupItem::GroupData::GroupData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qttasktree-groupitem-groupdata.html#GroupData
      """
      #  QtTaskTree::GroupItem::GroupData::GroupData()
      self._noteCreation(GroupItem.GroupData, lambda: Rituals.callFrom(
          'QtTaskTree', 'ritual_ZN10QtTaskTree9GroupItem9GroupDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: GroupItem.GroupData) -> None:
      """
      Calls Qt's 'QtTaskTree::GroupItem::GroupData::GroupData(const
      QtTaskTree::GroupItem::GroupData &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qttasktree-groupitem-groupdata.html#GroupData

      Parameters
      ----------

      other : GroupItem.GroupData
        Passed on as a value: Qt reads the C++
        QtTaskTree::GroupItem::GroupData, which stays Python's own.
      """
      #  QtTaskTree::GroupItem::GroupData::GroupData(const
      #      QtTaskTree::GroupItem::GroupData &other)
      self._noteCreation(GroupItem.GroupData, lambda: Rituals.callFrom(
          'QtTaskTree', 'ritual_ZN10QtTaskTree9GroupItem9GroupDataC1ERKS1_',
          self._valueOf(other),
      ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class GroupHandler(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QtTaskTree::GroupItem::GroupHandler: a plain Python
    object standing in front of one C++ QtTaskTree::GroupItem::GroupHandler.

    C++ hands a QtTaskTree::GroupItem::GroupHandler around as a copy, so
    every C++ QtTaskTree::GroupItem::GroupHandler behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QtTaskTree::GroupItem::GroupHandler yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QtTaskTree::GroupItem::GroupHandler that Python can read are attributes,
    1 in all: 'm_callDoneFlags'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtTaskTree::GroupItem::GroupHandler::~GroupHandler()': the
      destructor: Python removes its C++ QtTaskTree::GroupItem::GroupHandler
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QtTaskTree::GroupItem::GroupHandler is created by
      'QtTaskTree::GroupItem::GroupHandler(...)' at once where it is handed a
      cute object, a list, a map or memory, which Qt reads as it is then, as
      C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QtTaskTree::GroupItem::GroupHandler back gives a
      copy the ritual made for Python, in a new cute
      QtTaskTree::GroupItem::GroupHandler.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtTaskTree::GroupItem::GroupHandler'

    #  Qt's '~QtTaskTree::GroupItem::GroupHandler()'. Naming it makes this a
    #  value class: Python owns every C++ QtTaskTree::GroupItem::GroupHandler
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QtTaskTree9GroupItem12GroupHandlerD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QtTaskTree::GroupItem::GroupHandler, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    m_callDoneFlags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_callDoneFlags.GET
    def _getM_callDoneFlags(self) -> QtTaskTree.CallDone:
      """
      Reads Qt's data member 'QtTaskTree::CallDone
      QtTaskTree::GroupItem::GroupHandler::m_callDoneFlags'.
      """
      #  reads the data member CallDone
      #      QtTaskTree::GroupItem::GroupHandler::m_callDoneFlags
      return QtTaskTree.CallDone(self.uglySide.call(
          'ritual_get_10QtTaskTree9GroupItem12GroupHandler15m_callDoneFlags',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_callDoneFlags.SET
    def _setM_callDoneFlags(self, value: QtTaskTree.CallDone) -> None:
      """
      Writes Qt's data member 'QtTaskTree::CallDone
      QtTaskTree::GroupItem::GroupHandler::m_callDoneFlags'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtTaskTree.CallDone):
        raise TypeException('m_callDoneFlags', value, QtTaskTree.CallDone)
      #  writes the data member CallDone
      #      QtTaskTree::GroupItem::GroupHandler::m_callDoneFlags
      self.uglySide.call(
          'ritual_set_10QtTaskTree9GroupItem12GroupHandler15m_callDoneFlags',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GroupHandler:
      """
      Gives a new QtTaskTree::GroupItem::GroupHandler made by Qt's copy
      constructor: a C++ QtTaskTree::GroupItem::GroupHandler of its own,
      which Python owns, holding what this one holds.
      """
      return GroupItem.GroupHandler(self)

    def __deepcopy__(self, memo: dict) -> GroupHandler:
      """As '__copy__': C++ copies a QtTaskTree::GroupItem::GroupHandler whole."""
      return GroupItem.GroupHandler(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QtTaskTree::GroupItem::GroupHandler::GroupHandler()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qttasktree-groupitem-grouphandler.html
      """
      #  QtTaskTree::GroupItem::GroupHandler::GroupHandler()
      self._noteCreation(GroupItem.GroupHandler, lambda: Rituals.callFrom(
          'QtTaskTree', 'ritual_ZN10QtTaskTree9GroupItem12GroupHandlerC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: GroupItem.GroupHandler) -> None:
      """
      Calls Qt's 'QtTaskTree::GroupItem::GroupHandler::GroupHandler(const
      QtTaskTree::GroupItem::GroupHandler &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qttasktree-groupitem-grouphandler.html

      Parameters
      ----------

      other : GroupItem.GroupHandler
        Passed on as a value: Qt reads the C++
        QtTaskTree::GroupItem::GroupHandler, which stays Python's own.
      """
      #  QtTaskTree::GroupItem::GroupHandler::GroupHandler(const
      #      QtTaskTree::GroupItem::GroupHandler &other)
      self._noteCreation(GroupItem.GroupHandler, lambda: Rituals.callFrom(
          'QtTaskTree',
          'ritual_ZN10QtTaskTree9GroupItem12GroupHandlerC1ERKS1_',
          self._valueOf(other),
      ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class TaskHandler(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QtTaskTree::GroupItem::TaskHandler: a plain Python
    object standing in front of one C++ QtTaskTree::GroupItem::TaskHandler.

    C++ hands a QtTaskTree::GroupItem::TaskHandler around as a copy, so every
    C++ QtTaskTree::GroupItem::TaskHandler behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QtTaskTree::GroupItem::TaskHandler yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QtTaskTree::GroupItem::TaskHandler that Python can read are attributes, 1
    in all: 'm_callDoneFlags'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtTaskTree::GroupItem::TaskHandler::~TaskHandler()': the
      destructor: Python removes its C++ QtTaskTree::GroupItem::TaskHandler
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QtTaskTree::GroupItem::TaskHandler is created by
      'QtTaskTree::GroupItem::TaskHandler(...)' at once where it is handed a
      cute object, a list, a map or memory, which Qt reads as it is then, as
      C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QtTaskTree::GroupItem::TaskHandler back gives a
      copy the ritual made for Python, in a new cute
      QtTaskTree::GroupItem::TaskHandler.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtTaskTree::GroupItem::TaskHandler'

    #  Qt's '~QtTaskTree::GroupItem::TaskHandler()'. Naming it makes this a
    #  value class: Python owns every C++ QtTaskTree::GroupItem::TaskHandler
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QtTaskTree9GroupItem11TaskHandlerD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QtTaskTree::GroupItem::TaskHandler, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_callDoneFlags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_callDoneFlags.GET
    def _getM_callDoneFlags(self) -> QtTaskTree.CallDone:
      """
      Reads Qt's data member 'QtTaskTree::CallDone
      QtTaskTree::GroupItem::TaskHandler::m_callDoneFlags'.
      """
      #  reads the data member CallDone
      #      QtTaskTree::GroupItem::TaskHandler::m_callDoneFlags
      return QtTaskTree.CallDone(self.uglySide.call(
          'ritual_get_10QtTaskTree9GroupItem11TaskHandler15m_callDoneFlags',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_callDoneFlags.SET
    def _setM_callDoneFlags(self, value: QtTaskTree.CallDone) -> None:
      """
      Writes Qt's data member 'QtTaskTree::CallDone
      QtTaskTree::GroupItem::TaskHandler::m_callDoneFlags'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtTaskTree.CallDone):
        raise TypeException('m_callDoneFlags', value, QtTaskTree.CallDone)
      #  writes the data member CallDone
      #      QtTaskTree::GroupItem::TaskHandler::m_callDoneFlags
      self.uglySide.call(
          'ritual_set_10QtTaskTree9GroupItem11TaskHandler15m_callDoneFlags',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TaskHandler:
      """
      Gives a new QtTaskTree::GroupItem::TaskHandler made by Qt's copy
      constructor: a C++ QtTaskTree::GroupItem::TaskHandler of its own, which
      Python owns, holding what this one holds.
      """
      return GroupItem.TaskHandler(self)

    def __deepcopy__(self, memo: dict) -> TaskHandler:
      """As '__copy__': C++ copies a QtTaskTree::GroupItem::TaskHandler whole."""
      return GroupItem.TaskHandler(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QtTaskTree::GroupItem::TaskHandler::TaskHandler()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qttasktree-groupitem-taskhandler.html
      """
      #  QtTaskTree::GroupItem::TaskHandler::TaskHandler()
      self._noteCreation(GroupItem.TaskHandler, lambda: Rituals.callFrom(
          'QtTaskTree', 'ritual_ZN10QtTaskTree9GroupItem11TaskHandlerC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: GroupItem.TaskHandler) -> None:
      """
      Calls Qt's 'QtTaskTree::GroupItem::TaskHandler::TaskHandler(const
      QtTaskTree::GroupItem::TaskHandler &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qttasktree-groupitem-taskhandler.html

      Parameters
      ----------

      other : GroupItem.TaskHandler
        Passed on as a value: Qt reads the C++
        QtTaskTree::GroupItem::TaskHandler, which stays Python's own.
      """
      #  QtTaskTree::GroupItem::TaskHandler::TaskHandler(const
      #      QtTaskTree::GroupItem::TaskHandler &other)
      self._noteCreation(GroupItem.TaskHandler, lambda: Rituals.callFrom(
          'QtTaskTree',
          'ritual_ZN10QtTaskTree9GroupItem11TaskHandlerC1ERKS1_',
          self._valueOf(other),
      ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::GroupItem'

  #  What C++ makes a QtTaskTree::GroupItem of, unasked, where one is
  #  taken: written by hand on 2026-12-14, a QtTaskTree::Storage, by Qt's
  #  constructor template 'GroupItem(const Storage<StorageStruct>
  #  &storage)'. A call given one where a QtTaskTree::GroupItem is taken
  #  makes one of it; see 'CuteSpace'. Since 2026-12-26 (the ledger's P353)
  #  an iterator as well, and a choice, 'If(one) >> Then([two]) >>
  #  Else([three])'.
  __implicit_from__ = (
      'QtTaskTree::Storage', 'QtTaskTree::Iterator', 'QtTaskTree::ThenItem',
      'QtTaskTree::ElseItem',
  )

  #  Written by hand on 2026-12-07: Qt's '~QtTaskTree::GroupItem()', which
  #  RitualGenerator wrote no ritual of, by the ritual written by hand for
  #  it in the ritual file of QtTaskTree::Group. Naming it makes this a
  #  value class: Python owns every C++ QtTaskTree::GroupItem behind a cute
  #  one it made, or a ritual made for it, as the elements of
  #  'QList[GroupItem]', and removes it by this ritual. Each class built on
  #  this one names its own.
  __delete_ritual__ = 'ritual_cute_group_item_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def taskHandler(self) -> TaskHandler:
    """
    Calls Qt's 'TaskHandler QtTaskTree::GroupItem::taskHandler() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-groupitem.html#taskHandler

    Returns
    -------

    TaskHandler
      A new cute QtTaskTree::GroupItem::TaskHandler around the copy Qt gave
      back. Python owns it.
    """
    #  TaskHandler QtTaskTree::GroupItem::taskHandler() const
    address = self.uglySide.call(
        'ritual_ZNK10QtTaskTree9GroupItem11taskHandlerEv',
    )
    return QtTaskTree.GroupItem.TaskHandler._cuteOwning(address)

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
  def __init__(self, other: GroupItem) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::GroupItem::GroupItem(const
    GroupItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-groupitem.html#GroupItem

    Parameters
    ----------

    other : GroupItem
      Passed on as a value: Qt reads the C++ QtTaskTree::GroupItem, which
      stays Python's own.
    """
    #  QtTaskTree::GroupItem::GroupItem(const GroupItem &other)
    self._noteCreation(GroupItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree9GroupItemC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(QList[WAIT['QtTaskTree.GroupItem']])
  def __init__(self, children: QList[GroupItem]) -> None:
    """
    Calls Qt's 'QtTaskTree::GroupItem::GroupItem(const GroupItems &children)'
    at once, as C++ does: Qt reads what it is handed as it is now: the item
    standing for a list of items, which a group takes one by one, as C++'s
    'GroupItem { first, second }'. Written by hand on 2026-12-14, on the
    ritual RitualGenerator wrote for it.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-groupitem.html#GroupItem

    Parameters
    ----------

    children : QList[GroupItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays
      Python's own. A list or tuple of Python is made into one first, and
      refused when an element is no item: a task, a group, what
      'onGroupSetup' and its like give, and 'GroupItem(storage)' for a
      storage.
    """
    #  QtTaskTree::GroupItem::GroupItem(const GroupItems &children)
    self._noteCreation(GroupItem, lambda: Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTree9GroupItemC1ERK5QListIS0_E',
        self._valueOf(children),
    ))
    self._getUglySide()

  @overload(WAIT['QtTaskTree.Storage'])
  def __init__(self, storage: QtTaskTree.Storage) -> None:
    """
    Notes what was given, for Qt's 'template <typename StorageStruct>
    QtTaskTree::GroupItem::GroupItem(const Storage<StorageStruct>
    &storage)', which is called at the first use: the item that puts a
    storage into a group, as 'Group([GroupItem(storage), task])'. Written
    by hand on 2026-12-14, with 'QtTaskTree.Storage', on a ritual written
    by hand in 'qt_task_tree__storage.cpp'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-groupitem.html#GroupItem

    Parameters
    ----------

    storage : QtTaskTree.Storage
      Passed on as a value: Qt reads the C++ storage, which stays Python's
      own. The item stands for the same storage.
    """
    #  QtTaskTree::GroupItem::GroupItem<StorageStruct>(const
    #      Storage<StorageStruct> &storage)
    self._noteCreation(GroupItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_cute_storage_item', self._valueOf(storage),
    ))

  @overload(WAIT['QtTaskTree.Iterator'])
  def __init__(self, loop: QtTaskTree.Iterator) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::GroupItem::GroupItem(const
    Iterator &loop)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-groupitem.html#GroupItem

    Parameters
    ----------

    loop : QtTaskTree.Iterator
      Passed on as a value: Qt reads the C++ QtTaskTree::Iterator, which
      stays Python's own.
    """
    #  QtTaskTree::GroupItem::GroupItem(const Iterator &loop)
    self._noteCreation(GroupItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree9GroupItemC1ERKNS_8IteratorE',
        self._valueOf(loop),
    ))

  @overload(WAIT['QtTaskTree.ThenItem'])
  @overload(WAIT['QtTaskTree.ElseItem'])
  def __init__(self, item: object) -> None:
    """
    Makes the item of a choice, 'If(first) >> Then([second])' with or without
    an 'Else', as C++ makes it with the 'operator ExecutableItem() const' of
    either class: a group takes a choice as it takes a task. Written by hand
    on 2026-12-26 (the ledger's P353).

    Parameters
    ----------

    item : object
      A QtTaskTree.ThenItem or a QtTaskTree.ElseItem, which stays Python's
      own.
    """
    whole = QtTaskTree.ExecutableItem(item)
    #  QtTaskTree::GroupItem::GroupItem(const GroupItem &other)
    self._noteCreation(GroupItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree9GroupItemC1ERKS0_',
        self._valueOf(whole),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::GroupItem::GroupItem()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-groupitem.html#GroupItem
    """
    #  QtTaskTree::GroupItem::GroupItem()
    self._noteCreation(GroupItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree9GroupItemC1Ev',
    ))

  @overload(Type)
  def __init__(self, type: Type) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::GroupItem::GroupItem(Type
    type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-groupitem.html#GroupItem

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  QtTaskTree::GroupItem::GroupItem(Type type)
    self._noteCreation(GroupItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree9GroupItemC1ENS0_4TypeE',
        type.value,
    ))

  @overload(GroupData)
  def __init__(self, data: GroupData) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::GroupItem::GroupItem(const
    GroupData &data)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-groupitem.html#GroupItem

    Parameters
    ----------

    data : GroupData
      Passed on as a value: Qt reads the C++
      QtTaskTree::GroupItem::GroupData, which stays Python's own.
    """
    #  QtTaskTree::GroupItem::GroupItem(const GroupData &data)
    self._noteCreation(GroupItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree9GroupItemC1ERKNS0_9GroupDataE',
        self._valueOf(data),
    ))

  @overload(TaskHandler)
  def __init__(self, handler: TaskHandler) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::GroupItem::GroupItem(const
    TaskHandler &handler)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-groupitem.html#GroupItem

    Parameters
    ----------

    handler : TaskHandler
      Passed on as a value: Qt reads the C++
      QtTaskTree::GroupItem::TaskHandler, which stays Python's own.
    """
    #  QtTaskTree::GroupItem::GroupItem(const TaskHandler &handler)
    self._noteCreation(GroupItem, lambda: Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTree9GroupItemC1ERKNS0_11TaskHandlerE',
        self._valueOf(handler),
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
  def swap(self, other: GroupItem) -> None:
    """
    Calls Qt's 'void QtTaskTree::GroupItem::swap(GroupItem &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-groupitem.html#swap

    Parameters
    ----------

    other : GroupItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtTaskTree::GroupItem::swap(GroupItem &other)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree9GroupItem4swapERS0_', self._valueOf(other),
    )

  def addChildren(self, children: Any) -> None:
    """
    Adds items to this one, as Qt's protected 'void
    QtTaskTree::GroupItem::addChildren(const GroupItems &children)' does:
    'group.addChildren([first, second])'. Written by hand on 2026-12-07,
    on the generated ritual of the function and on 'QList[GroupItem]',
    Qt's 'GroupItems', whose rituals are written by hand in the ritual
    file of QtTaskTree::GroupItem.

    Qt's own function says what becomes of each child: a group or a task
    is added, the items of a list are added one by one, and what a group
    item holds of the group, its handlers, its execution mode or its
    policy, is taken by this one. Only a group or a list takes children:
    any other item Qt warns of and leaves as it is.

    Qt's own words: Qt documents no protected function.

    Parameters
    ----------

    children : QList[GroupItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays
      Python's own. A list or tuple of Python is made into one first, and
      refused when an element is no QtTaskTree::GroupItem.

    Raises
    ------

    TypeException
      'children' is neither a 'QList[GroupItem]' nor a list or tuple.
      Nothing reaches C++ then.

    TypeError
      An element of the list or tuple is no QtTaskTree::GroupItem.
      Nothing reaches C++ then.
    """
    #  void QtTaskTree::GroupItem::addChildren(const GroupItems &children)
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from ..QtCore import QList
    #  The list is completed here as well as at the end of this file: a
    #  class run drops the line at the end, which ClassGenerator does not
    #  write for a list whose rituals are written by hand, and keeps this
    #  function. Completing it again changes nothing.
    specialization = QList.createSpecialization(
        GroupItem, 'value',
        make='ritual_list_make_QtTaskTree__GroupItem',
        add='ritual_list_add_QtTaskTree__GroupItem',
        size='ritual_list_size_QtTaskTree__GroupItem',
        at='ritual_list_at_QtTaskTree__GroupItem',
        drop='ritual_list_drop_QtTaskTree__GroupItem',
    )
    if isinstance(children, (list, tuple)):
      children = specialization(children)
    elif not isinstance(children, specialization):
      raise TypeException(
          'children', children, specialization, list, tuple)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree9GroupItem11addChildrenERK5QListIS0_E',
        self._valueOf(children),
    )

  @staticmethod
  @overload(GroupHandler)
  def groupHandler(handler: GroupHandler) -> GroupItem:
    """
    Calls Qt's static 'GroupItem QtTaskTree::GroupItem::groupHandler(const
    GroupHandler &handler)': gives the item that holds the handlers of its
    group, as Qt's templates 'Group::onGroupSetup' and
    'Group::onGroupDone' make it. Written by hand: the generated function
    was left out because QtTaskTree::GroupItem names no ritual removing
    one, so Python could not own what Qt gives; it is owned here as the
    items of 'Group.onGroupSetup' and 'Group.onGroupDone' are, see
    'QtTaskTree.Group._ownGroupItem'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-groupitem.html#groupHandler

    Parameters
    ----------

    handler : GroupHandler
      Passed on as a value: Qt reads the C++
      QtTaskTree::GroupItem::GroupHandler, which stays Python's own.

    Returns
    -------

    GroupItem
      A new cute QtTaskTree::GroupItem around the copy Qt gave back. Python
      owns it.
    """
    #  GroupItem QtTaskTree::GroupItem::groupHandler(const GroupHandler
    #      &handler)
    address = Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTree9GroupItem12groupHandlerERKNS0_12Group'
        'HandlerE',
        CuteMixin._valueOf(handler),
    )
    return QtTaskTree.Group._ownGroupItem(address)


#  Qt's 'QList<QtTaskTree::GroupItem>', which QtTaskTree names
#  'GroupItems': the list of GroupItem, which 'QList[GroupItem]' gives.
#  Written by hand on 2026-12-07, with its import, on the rituals written
#  by hand in the ritual file of QtTaskTree::GroupItem: RitualGenerator's
#  ListExpert wrote none for this list, so ClassGenerator writes no such
#  line here, and a class run drops this one ('addChildren' completes the
#  list as well). It is made here, so that there is one as soon as there
#  can be a GroupItem.
from ..QtCore import QList  # noqa: E402

QList.createSpecialization(
    GroupItem, 'value',
    make='ritual_list_make_QtTaskTree__GroupItem',
    add='ritual_list_add_QtTaskTree__GroupItem',
    size='ritual_list_size_QtTaskTree__GroupItem',
    at='ritual_list_at_QtTaskTree__GroupItem',
    drop='ritual_list_drop_QtTaskTree__GroupItem',
)
