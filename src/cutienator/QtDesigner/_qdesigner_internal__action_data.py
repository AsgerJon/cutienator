"""
qdesigner_internal::ActionData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/newactiondialog_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::ActionData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals


class ActionData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qdesigner_internal::ActionData: a plain Python object
  standing in front of one C++ qdesigner_internal::ActionData.

  C++ hands a qdesigner_internal::ActionData around as a copy, so every C++
  qdesigner_internal::ActionData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::ActionData that has a ritual and
  that Python can call so far, 3 names in all: 'compare', '__eq__', '__ne__'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's qdesigner_internal::ActionData that Python can read are attributes, 7
  in all: 'text', 'name', 'toolTip', 'icon', 'checkable', 'keysequence',
  'menuRole'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::ActionData::~ActionData()': the destructor:
    Python removes its C++ qdesigner_internal::ActionData by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ qdesigner_internal::ActionData is created at the first use, not
    by 'qdesigner_internal::ActionData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::ActionData back gives a copy the
    ritual made for Python, in a new cute qdesigner_internal::ActionData.
  """

  #  The enums Qt writes inside qdesigner_internal::ActionData, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class ChangeMask(CuteNum):
    """
    The enum 'qdesigner_internal::ActionData::ChangeMask' of Qt, with the 7
    names Qt gives in it.
    """

    TextChanged = Kee[int](1)
    NameChanged = Kee[int](2)
    ToolTipChanged = Kee[int](4)
    IconChanged = Kee[int](8)
    CheckableChanged = Kee[int](16)
    KeysequenceChanged = Kee[int](32)
    MenuRoleChanged = Kee[int](64)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::ActionData'

  #  Qt's '~qdesigner_internal::ActionData()'. Naming it makes this a value
  #  class: Python owns every C++ qdesigner_internal::ActionData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN18qdesigner_internal10ActionDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::ActionData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  text = Field()
  name = Field()
  toolTip = Field()
  icon = Field()
  checkable = Field()
  keysequence = Field()
  menuRole = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString qdesigner_internal::ActionData::text'.
    """
    #  reads the data member QString qdesigner_internal::ActionData::text
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal10ActionData4text',
    )

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString qdesigner_internal::ActionData::name'.
    """
    #  reads the data member QString qdesigner_internal::ActionData::name
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal10ActionData4name',
    )

  @toolTip.GET
  def _getToolTip(self) -> str:
    """
    Reads Qt's data member 'QString qdesigner_internal::ActionData::toolTip'.
    """
    #  reads the data member QString qdesigner_internal::ActionData::toolTip
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal10ActionData7toolTip',
    )

  @icon.GET
  def _getIcon(self) -> qdesigner_internal.PropertySheetIconValue:
    """
    Reads Qt's data member 'qdesigner_internal::PropertySheetIconValue
    qdesigner_internal::ActionData::icon' in place: what it gives stands for
    the member itself, and a change made through it changes this
    qdesigner_internal::ActionData. It keeps this object alive while it is
    held.
    """
    #  reads the data member PropertySheetIconValue
    #      qdesigner_internal::ActionData::icon
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10ActionData4icon',
    )
    return qdesigner_internal.PropertySheetIconValue._cuteInside(address, self)

  @checkable.GET
  def _getCheckable(self) -> bool:
    """
    Reads Qt's data member 'bool qdesigner_internal::ActionData::checkable'.
    """
    #  reads the data member bool qdesigner_internal::ActionData::checkable
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal10ActionData9checkable',
    )

  @keysequence.GET
  def _getKeysequence(
      self,
  ) -> qdesigner_internal.PropertySheetKeySequenceValue:
    """
    Reads Qt's data member 'qdesigner_internal::PropertySheetKeySequenceValue
    qdesigner_internal::ActionData::keysequence' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::ActionData. It keeps this object alive while it is
    held.
    """
    #  reads the data member PropertySheetKeySequenceValue
    #      qdesigner_internal::ActionData::keysequence
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10ActionData11keysequence',
    )
    return qdesigner_internal.PropertySheetKeySequenceValue._cuteInside(address, self)

  @menuRole.GET
  def _getMenuRole(self) -> qdesigner_internal.PropertySheetFlagValue:
    """
    Reads Qt's data member 'qdesigner_internal::PropertySheetFlagValue
    qdesigner_internal::ActionData::menuRole' in place: what it gives stands
    for the member itself, and a change made through it changes this
    qdesigner_internal::ActionData. It keeps this object alive while it is
    held.
    """
    #  reads the data member PropertySheetFlagValue
    #      qdesigner_internal::ActionData::menuRole
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10ActionData8menuRole',
    )
    return qdesigner_internal.PropertySheetFlagValue._cuteInside(address, self)

  @overload(THIS)
  def compare(self, rhs: ActionData) -> int:
    """
    Calls Qt's 'unsigned int qdesigner_internal::ActionData::compare(const
    ActionData &rhs) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actiondata.html#compare

    Parameters
    ----------

    rhs : ActionData
      Passed on as a value: Qt reads the C++ qdesigner_internal::ActionData,
      which stays Python's own.
    """
    #  unsigned int qdesigner_internal::ActionData::compare(const ActionData
    #      &rhs) const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10ActionData7compareERKS0_',
        self._valueOf(rhs),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString qdesigner_internal::ActionData::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString qdesigner_internal::ActionData::text
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10ActionData4text', value,
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString qdesigner_internal::ActionData::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString qdesigner_internal::ActionData::name
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10ActionData4name', value,
    )

  @toolTip.SET
  def _setToolTip(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    qdesigner_internal::ActionData::toolTip'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('toolTip', value, str)
    #  writes the data member QString qdesigner_internal::ActionData::toolTip
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10ActionData7toolTip', value,
    )

  @icon.SET
  def _setIcon(
      self,
      value: qdesigner_internal.PropertySheetIconValue,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::PropertySheetIconValue
    qdesigner_internal::ActionData::icon'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, qdesigner_internal.PropertySheetIconValue):
      raise TypeException(
          'icon', value, qdesigner_internal.PropertySheetIconValue)
    #  writes the data member PropertySheetIconValue
    #      qdesigner_internal::ActionData::icon
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10ActionData4icon',
        self._valueOf(value),
    )

  @checkable.SET
  def _setCheckable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool qdesigner_internal::ActionData::checkable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('checkable', value, bool)
    #  writes the data member bool qdesigner_internal::ActionData::checkable
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10ActionData9checkable', value,
    )

  @keysequence.SET
  def _setKeysequence(
      self,
      value: qdesigner_internal.PropertySheetKeySequenceValue,
  ) -> None:
    """
    Writes Qt's data member
    'qdesigner_internal::PropertySheetKeySequenceValue
    qdesigner_internal::ActionData::keysequence'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, qdesigner_internal.PropertySheetKeySequenceValue):
      raise TypeException(
          'keysequence', value, qdesigner_internal.PropertySheetKeySequenceValue)
    #  writes the data member PropertySheetKeySequenceValue
    #      qdesigner_internal::ActionData::keysequence
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10ActionData11keysequence',
        self._valueOf(value),
    )

  @menuRole.SET
  def _setMenuRole(
      self,
      value: qdesigner_internal.PropertySheetFlagValue,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::PropertySheetFlagValue
    qdesigner_internal::ActionData::menuRole'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, qdesigner_internal.PropertySheetFlagValue):
      raise TypeException(
          'menuRole', value, qdesigner_internal.PropertySheetFlagValue)
    #  writes the data member PropertySheetFlagValue
    #      qdesigner_internal::ActionData::menuRole
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10ActionData8menuRole',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ActionData:
    """
    Gives a new qdesigner_internal::ActionData made by Qt's copy constructor:
    a C++ qdesigner_internal::ActionData of its own, which Python owns,
    holding what this one holds.
    """
    return ActionData(self)

  def __deepcopy__(self, memo: dict) -> ActionData:
    """As '__copy__': C++ copies a qdesigner_internal::ActionData whole."""
    return ActionData(self)

  @overload(THIS)
  def __eq__(self, rhs: ActionData) -> bool:
    """
    Calls Qt's 'bool operator==(const ActionData &lhs, const ActionData
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actiondata.html#operator==

    Parameters
    ----------

    rhs : ActionData
      Passed on as a value: Qt reads the C++ qdesigner_internal::ActionData,
      which stays Python's own.
    """
    #  bool operator==(const ActionData &lhs, const ActionData &rhs)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internaleqERKNS_10ActionDataES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: ActionData) -> bool:
    """
    Calls Qt's 'bool operator!=(const ActionData &lhs, const ActionData
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actiondata.html#operator!=

    Parameters
    ----------

    rhs : ActionData
      Passed on as a value: Qt reads the C++ qdesigner_internal::ActionData,
      which stays Python's own.
    """
    #  bool operator!=(const ActionData &lhs, const ActionData &rhs)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internalneERKNS_10ActionDataES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::ActionData::ActionData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actiondata.html#ActionData
    """
    #  qdesigner_internal::ActionData::ActionData()
    self._noteCreation(ActionData, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18qdesigner_internal10ActionDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ActionData) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::ActionData::ActionData(const
    qdesigner_internal::ActionData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actiondata.html#ActionData

    Parameters
    ----------

    other : ActionData
      Passed on as a value: Qt reads the C++ qdesigner_internal::ActionData,
      which stays Python's own.
    """
    #  qdesigner_internal::ActionData::ActionData(const
    #      qdesigner_internal::ActionData &other)
    self._noteCreation(ActionData, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18qdesigner_internal10ActionDataC1ERKS0_',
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
