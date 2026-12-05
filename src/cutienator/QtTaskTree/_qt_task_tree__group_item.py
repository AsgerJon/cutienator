"""
QtTaskTree::GroupItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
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
from . import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class GroupItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::GroupItem: a plain Python object standing
  in front of one C++ QtTaskTree::GroupItem.

  What exists
  -----------

  Every function of Qt's QtTaskTree::GroupItem that has a ritual and that
  Python can call so far, 2 names in all: 'swap', 'taskHandler'. It can be
  made from Python, in 7 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::GroupItem::GroupItem(const GroupItems &children)':
    names a list of 'QtTaskTree::GroupItem', whose class has no rituals of
    that list, so its cute class makes no kind of list of it.
  - Qt's 'QtTaskTree::GroupItem::GroupItem(std::initializer_list<GroupItem>
    children)': takes a type Python has no way to hand over yet.
  - Qt's 'GroupItem &QtTaskTree::GroupItem::operator=(const GroupItem
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QtTaskTree::GroupItem::GroupItem(GroupItem &&other)': takes a type
    Python has no way to hand over yet.
  - Qt's 'void QtTaskTree::GroupItem::addChildren(const GroupItems
    &children)': names a list of 'QtTaskTree::GroupItem', whose class has no
    rituals of that list, so its cute class makes no kind of list of it.
  - Qt's 'GroupItem QtTaskTree::GroupItem::groupHandler(const GroupHandler
    &handler)': gives a value of 'QtTaskTree::GroupItem', which Python cannot
    own: no ritual removes one.

  What has no ritual
  ------------------

  4 of the 19 functions Qt declares: 2 leans on
  'QExplicitlySharedDataPointer<QtTaskTree; 1 a template; 1 written with the
  class 'QtTaskTree.

  What to expect
  --------------

  - The C++ QtTaskTree::GroupItem is created at the first use, not by
    'QtTaskTree::GroupItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::GroupItem.
  - Each name of Qt's QtTaskTree::GroupItem that has no cute function yet,
    'addChildren', 'groupHandler', holds a function that raises
    'NotImplementedError', and its docstring says why.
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
    QtTaskTree::GroupItem::GroupData that Python can read are attributes, 2
    in all: 'm_parallelLimit', 'm_workflowPolicy'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtTaskTree::GroupItem::GroupData::~GroupData()': the destructor:
      Python removes its C++ QtTaskTree::GroupItem::GroupData by it, and has
      no other use for it.
    - Qt's 'reads the data member GroupHandler
      QtTaskTree::GroupItem::GroupData::m_groupHandler': names
      'QtTaskTree::GroupItem::GroupHandler', which stands beside this class
      inside 'QtTaskTree::GroupItem' and cannot be named from here.
    - Qt's 'writes the data member std::optional<int>
      QtTaskTree::GroupItem::GroupData::m_parallelLimit': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member std::optional<WorkflowPolicy>
      QtTaskTree::GroupItem::GroupData::m_workflowPolicy': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'reads the data member std::optional<Iterator>
      QtTaskTree::GroupItem::GroupData::m_iterator': gives a value of
      'QtTaskTree::Iterator', which Python cannot own: no ritual removes one.

    What to expect
    --------------

    - The C++ QtTaskTree::GroupItem::GroupData is created at the first use,
      not by 'QtTaskTree::GroupItem::GroupData(...)'.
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
    m_parallelLimit = Field()
    m_workflowPolicy = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
      Notes what was given, for Qt's
      'QtTaskTree::GroupItem::GroupData::GroupData(const
      QtTaskTree::GroupItem::GroupData &other)', which is called at the first
      use.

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

    - The C++ QtTaskTree::GroupItem::GroupHandler is created at the first
      use, not by 'QtTaskTree::GroupItem::GroupHandler(...)'.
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
      Notes what was given, for Qt's
      'QtTaskTree::GroupItem::GroupHandler::GroupHandler(const
      QtTaskTree::GroupItem::GroupHandler &other)', which is called at the
      first use.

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

    - The C++ QtTaskTree::GroupItem::TaskHandler is created at the first use,
      not by 'QtTaskTree::GroupItem::TaskHandler(...)'.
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
      Notes what was given, for Qt's
      'QtTaskTree::GroupItem::TaskHandler::TaskHandler(const
      QtTaskTree::GroupItem::TaskHandler &other)', which is called at the
      first use.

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

  @overload(WAIT['QtTaskTree.StorageBase'])
  def __init__(self, storage: QtTaskTree.StorageBase) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::GroupItem::GroupItem(const
    StorageBase &storage)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-groupitem.html#GroupItem

    Parameters
    ----------

    storage : QtTaskTree.StorageBase
      Passed on as a value: Qt reads the C++ QtTaskTree::StorageBase, which
      stays Python's own.
    """
    #  QtTaskTree::GroupItem::GroupItem(const StorageBase &storage)
    self._noteCreation(GroupItem, lambda: Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTree9GroupItemC1ERKNS_11StorageBaseE',
        self._valueOf(storage),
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
        'ritual_ZN10QtTaskTree9GroupItem4swapERS0_', self._addressOf(other),
    )

  @staticmethod
  def addChildren(*__, **_) -> Never:
    """
    Qt's 'void QtTaskTree::GroupItem::addChildren(const GroupItems
    &children)': names a list of 'QtTaskTree::GroupItem', whose class has no
    rituals of that list, so its cute class makes no kind of list of it.
    """
    raise NotImplementedError(
        "'QtTaskTree.GroupItem.addChildren' has no cute function yet. Qt's "
        "'void QtTaskTree::GroupItem::addChildren(const GroupItems "
        "&children)': names a list of 'QtTaskTree::GroupItem', whose class "
        "has no rituals of that list, so its cute class makes no kind of "
        "list of it.")

  @staticmethod
  def groupHandler(*__, **_) -> Never:
    """
    Qt's 'GroupItem QtTaskTree::GroupItem::groupHandler(const GroupHandler
    &handler)': gives a value of 'QtTaskTree::GroupItem', which Python cannot
    own: no ritual removes one.
    """
    raise NotImplementedError(
        "'QtTaskTree.GroupItem.groupHandler' has no cute function yet. Qt's "
        "'GroupItem QtTaskTree::GroupItem::groupHandler(const GroupHandler "
        "&handler)': gives a value of 'QtTaskTree::GroupItem', which Python "
        "cannot own: no ritual removes one.")
