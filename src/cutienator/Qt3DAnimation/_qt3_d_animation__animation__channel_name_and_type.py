"""
Qt3DAnimation::Animation::ChannelNameAndType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::ChannelNameAndType to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DAnimation


class ChannelNameAndType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::ChannelNameAndType: a plain
  Python object standing in front of one C++
  Qt3DAnimation::Animation::ChannelNameAndType.

  C++ hands a Qt3DAnimation::Animation::ChannelNameAndType around as a copy,
  so every C++ Qt3DAnimation::Animation::ChannelNameAndType behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::ChannelNameAndType that
  has a ritual and that Python can call so far, 1 name in all: '__eq__'. It
  can be made from Python, in 4 ways; see '__init__'. The data members of
  Qt's Qt3DAnimation::Animation::ChannelNameAndType that Python can read are
  attributes, 7 in all: 'jointName', 'name', 'type', 'jointIndex',
  'mappingId', 'jointTransformComponent', 'componentCount'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DAnimation::Animation::ChannelNameAndType::~ChannelNameAndType()':
    the destructor: Python removes its C++
    Qt3DAnimation::Animation::ChannelNameAndType by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::ChannelNameAndType is created at the
    first use, not by 'Qt3DAnimation::Animation::ChannelNameAndType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::ChannelNameAndType back
    gives a copy the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::ChannelNameAndType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::ChannelNameAndType'

  #  Qt's '~Qt3DAnimation::Animation::ChannelNameAndType()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DAnimation::Animation::ChannelNameAndType behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation9Animation18ChannelNameAndTypeD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::ChannelNameAndType,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  jointName = Field()
  name = Field()
  type = Field()
  jointIndex = Field()
  mappingId = Field()
  jointTransformComponent = Field()
  componentCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @jointName.GET
  def _getJointName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::Animation::ChannelNameAndType::jointName'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::Animation::ChannelNameAndType::jointName
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType9jointName',
    )

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::Animation::ChannelNameAndType::name'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::Animation::ChannelNameAndType::name
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType4name',
    )

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::Animation::ChannelNameAndType::type'.
    """
    #  reads the data member int
    #      Qt3DAnimation::Animation::ChannelNameAndType::type
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType4type',
    )

  @jointIndex.GET
  def _getJointIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    Qt3DAnimation::Animation::ChannelNameAndType::jointIndex'.
    """
    #  reads the data member qsizetype
    #      Qt3DAnimation::Animation::ChannelNameAndType::jointIndex
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType10jointInd'
        'ex',
    )

  @mappingId.GET
  def _getMappingId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::ChannelNameAndType::mappingId' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::Animation::ChannelNameAndType. It keeps this
    object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::ChannelNameAndType::mappingId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType9mappingId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @jointTransformComponent.GET
  def _getJointTransformComponent(
      self,
  ) -> Qt3DAnimation.Animation.JointTransformComponent:
    """
    Reads Qt's data member 'Qt3DAnimation::Animation::JointTransformComponent
    Qt3DAnimation::Animation::ChannelNameAndType::jointTransformComponent'.
    """
    #  reads the data member JointTransformComponent
    #      Qt3DAnimation::Animation::ChannelNameAndType::
    #      jointTransformComponent
    return Qt3DAnimation.Animation.JointTransformComponent(
        self.uglySide.call(
            'ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType23join'
            'tTransformComponent',
        ))

  @componentCount.GET
  def _getComponentCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    Qt3DAnimation::Animation::ChannelNameAndType::componentCount'.
    """
    #  reads the data member qsizetype
    #      Qt3DAnimation::Animation::ChannelNameAndType::componentCount
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType14componen'
        'tCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @jointName.SET
  def _setJointName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::Animation::ChannelNameAndType::jointName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('jointName', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::Animation::ChannelNameAndType::jointName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType9jointName',
        value,
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::Animation::ChannelNameAndType::name'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::Animation::ChannelNameAndType::name
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType4name',
        value,
    )

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::ChannelNameAndType::type'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member int
    #      Qt3DAnimation::Animation::ChannelNameAndType::type
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType4type',
        value,
    )

  @jointIndex.SET
  def _setJointIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    Qt3DAnimation::Animation::ChannelNameAndType::jointIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('jointIndex', value, int)
    #  writes the data member qsizetype
    #      Qt3DAnimation::Animation::ChannelNameAndType::jointIndex
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType10jointInd'
        'ex',
        value,
    )

  @mappingId.SET
  def _setMappingId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::ChannelNameAndType::mappingId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('mappingId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::ChannelNameAndType::mappingId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType9mappingId',
        self._valueOf(value),
    )

  @jointTransformComponent.SET
  def _setJointTransformComponent(
      self,
      value: Qt3DAnimation.Animation.JointTransformComponent,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DAnimation::Animation::JointTransformComponent
    Qt3DAnimation::Animation::ChannelNameAndType::jointTransformComponent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.Animation.JointTransformComponent):
      raise TypeException(
          'jointTransformComponent', value, Qt3DAnimation.Animation.JointTransformComponent)
    #  writes the data member JointTransformComponent
    #      Qt3DAnimation::Animation::ChannelNameAndType::
    #      jointTransformComponent
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType23jointTra'
        'nsformComponent',
        value.value,
    )

  @componentCount.SET
  def _setComponentCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    Qt3DAnimation::Animation::ChannelNameAndType::componentCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('componentCount', value, int)
    #  writes the data member qsizetype
    #      Qt3DAnimation::Animation::ChannelNameAndType::componentCount
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType14componen'
        'tCount',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ChannelNameAndType:
    """
    Gives a new Qt3DAnimation::Animation::ChannelNameAndType made by Qt's
    copy constructor: a C++ Qt3DAnimation::Animation::ChannelNameAndType of
    its own, which Python owns, holding what this one holds.
    """
    return ChannelNameAndType(self)

  def __deepcopy__(self, memo: dict) -> ChannelNameAndType:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::ChannelNameAndType whole."""
    return ChannelNameAndType(self)

  @overload(THIS)
  def __eq__(self, rhs: ChannelNameAndType) -> bool:
    """
    Calls Qt's 'bool
    Qt3DAnimation::Animation::ChannelNameAndType::operator==(const
    ChannelNameAndType &rhs) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelnameandtype.html

    Parameters
    ----------

    rhs : ChannelNameAndType
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::ChannelNameAndType, which stays Python's own.
    """
    #  bool Qt3DAnimation::Animation::ChannelNameAndType::operator==(const
    #      ChannelNameAndType &rhs) const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation18ChannelNameAndTypeeqERKS1_',
        self._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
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
    'Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelnameandtype.html
    """
    #  Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType()
    self._noteCreation(ChannelNameAndType, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation18ChannelNameAndTypeC1Ev',
    ))

  @overload(str, int, int, WAIT['Qt3DCore.QNodeId'], int)
  def __init__(
      self,
      _name: str,
      _type: int,
      componentCount: int,
      _mappingId: Qt3DCore.QNodeId,
      _jointIndex: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType(const
    QString &_name, int _type, int componentCount, Qt3DCore::QNodeId
    _mappingId, int _jointIndex)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelnameandtype.html

    Parameters
    ----------

    _name : str
      Passed on as it is: a QString is made of it for the call.

    _type : int
      Passed on as it is.

    componentCount : int
      Passed on as it is.

    _mappingId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    _jointIndex : int
      Passed on as it is.
    """
    #  Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType(const
    #      QString &_name, int _type, int componentCount, Qt3DCore::QNodeId
    #      _mappingId, int _jointIndex)
    self._noteCreation(ChannelNameAndType, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation18ChannelNameAndTypeC1ERK7QStrin'
        'giiN8Qt3DCore7QNodeIdEi',
        _name, _type, componentCount, self._valueOf(_mappingId), _jointIndex,
    ))

  @overload(str, int, Qt3DAnimation.Animation.JointTransformComponent)
  def __init__(
      self,
      _name: str,
      _type: int,
      _jointTransformComponent: Qt3DAnimation.Animation.JointTransformComponent,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType(const
    QString &_name, int _type, JointTransformComponent
    _jointTransformComponent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelnameandtype.html

    Parameters
    ----------

    _name : str
      Passed on as it is: a QString is made of it for the call.

    _type : int
      Passed on as it is.

    _jointTransformComponent : Qt3DAnimation.Animation.JointTransformComponent
      Passed on as its number.
    """
    #  Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType(const
    #      QString &_name, int _type, JointTransformComponent
    #      _jointTransformComponent)
    self._noteCreation(ChannelNameAndType, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation18ChannelNameAndTypeC1ERK7QStrin'
        'giNS0_23JointTransformComponentE',
        _name, _type, _jointTransformComponent.value,
    ))

  @overload(THIS)
  def __init__(self, other: ChannelNameAndType) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType(const
    Qt3DAnimation::Animation::ChannelNameAndType &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelnameandtype.html

    Parameters
    ----------

    other : ChannelNameAndType
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::ChannelNameAndType, which stays Python's own.
    """
    #  Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType(const
    #      Qt3DAnimation::Animation::ChannelNameAndType &other)
    self._noteCreation(ChannelNameAndType, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation18ChannelNameAndTypeC1ERKS1_',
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


#  Qt's 'QList<Qt3DAnimation::Animation::ChannelNameAndType>': the list of
#  Qt3DAnimation::Animation::ChannelNameAndType, which
#  'QList[ChannelNameAndType]' gives. It is made here, so that there is one
#  as soon as there can be a Qt3DAnimation::Animation::ChannelNameAndType.
QList.createSpecialization(
    ChannelNameAndType, 'value',
    make='ritual_list_make_Qt3DAnimation__Animation__ChannelNameAndType',
    add='ritual_list_add_Qt3DAnimation__Animation__ChannelNameAndType',
    size='ritual_list_size_Qt3DAnimation__Animation__ChannelNameAndType',
    at='ritual_list_at_Qt3DAnimation__Animation__ChannelNameAndType',
    drop='ritual_list_drop_Qt3DAnimation__Animation__ChannelNameAndType',
)
