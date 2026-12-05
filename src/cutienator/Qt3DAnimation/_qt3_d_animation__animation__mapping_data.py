"""
Qt3DAnimation::Animation::MappingData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::MappingData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MappingData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::MappingData: a plain Python
  object standing in front of one C++ Qt3DAnimation::Animation::MappingData.

  C++ hands a Qt3DAnimation::Animation::MappingData around as a copy, so
  every C++ Qt3DAnimation::Animation::MappingData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::Animation::MappingData yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::MappingData that Python can read are attributes,
  9 in all: 'targetId', 'skeleton', 'jointIndex', 'jointTransformComponent',
  'propertyName', 'callback', 'callbackFlags', 'type', 'channelIndices'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::Animation::MappingData::~MappingData()': the
    destructor: Python removes its C++ Qt3DAnimation::Animation::MappingData
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::MappingData is created at the first
    use, not by 'Qt3DAnimation::Animation::MappingData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::MappingData back gives a
    copy the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::MappingData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::MappingData'

  #  Qt's '~Qt3DAnimation::Animation::MappingData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DAnimation::Animation::MappingData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation9Animation11MappingDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::MappingData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  targetId = Field()
  skeleton = Field()
  jointIndex = Field()
  jointTransformComponent = Field()
  propertyName = Field()
  callback = Field()
  callbackFlags = Field()
  type = Field()
  channelIndices = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @targetId.GET
  def _getTargetId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::MappingData::targetId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::Animation::MappingData. It keeps this object alive while
    it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::MappingData::targetId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation11MappingData8targetId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @skeleton.GET
  def _getSkeleton(self) -> Optional[Qt3DAnimation.Animation.Skeleton]:
    """
    Reads Qt's data member 'Qt3DAnimation::Animation::Skeleton *
    Qt3DAnimation::Animation::MappingData::skeleton'.
    """
    #  reads the data member Skeleton *
    #      Qt3DAnimation::Animation::MappingData::skeleton
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation11MappingData8skeleton',
    )
    return Qt3DAnimation.Animation.Skeleton._cuteAt(address)

  @jointIndex.GET
  def _getJointIndex(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::Animation::MappingData::jointIndex'.
    """
    #  reads the data member int
    #      Qt3DAnimation::Animation::MappingData::jointIndex
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation11MappingData10jointIndex',
    )

  @jointTransformComponent.GET
  def _getJointTransformComponent(
      self,
  ) -> Qt3DAnimation.Animation.JointTransformComponent:
    """
    Reads Qt's data member 'Qt3DAnimation::Animation::JointTransformComponent
    Qt3DAnimation::Animation::MappingData::jointTransformComponent'.
    """
    #  reads the data member JointTransformComponent
    #      Qt3DAnimation::Animation::MappingData::jointTransformComponent
    return Qt3DAnimation.Animation.JointTransformComponent(
        self.uglySide.call(
            'ritual_get_13Qt3DAnimation9Animation11MappingData23jointTransf'
            'ormComponent',
        ))

  @propertyName.GET
  def _getPropertyName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    Qt3DAnimation::Animation::MappingData::propertyName'.
    """
    #  reads the data member const char *
    #      Qt3DAnimation::Animation::MappingData::propertyName
    chars = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation11MappingData12propertyName',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @callback.GET
  def _getCallback(self) -> Optional[Qt3DAnimation.QAnimationCallback]:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationCallback *
    Qt3DAnimation::Animation::MappingData::callback'.
    """
    #  reads the data member QAnimationCallback *
    #      Qt3DAnimation::Animation::MappingData::callback
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation11MappingData8callback',
    )
    return Qt3DAnimation.QAnimationCallback._cuteAt(address)

  @callbackFlags.GET
  def _getCallbackFlags(self) -> Qt3DAnimation.QAnimationCallback.Flags:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationCallback::Flags
    Qt3DAnimation::Animation::MappingData::callbackFlags'.
    """
    #  reads the data member QAnimationCallback::Flags
    #      Qt3DAnimation::Animation::MappingData::callbackFlags
    return Qt3DAnimation.QAnimationCallback.Flags(self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation11MappingData13callbackFlags',
    ))

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'int Qt3DAnimation::Animation::MappingData::type'.
    """
    #  reads the data member int Qt3DAnimation::Animation::MappingData::type
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation11MappingData4type',
    )

  @channelIndices.GET
  def _getChannelIndices(self) -> QList['qint64']:
    """
    Reads Qt's data member 'Qt3DAnimation::Animation::ComponentIndices
    Qt3DAnimation::Animation::MappingData::channelIndices' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::MappingData. It keeps this object alive
    while it is held.
    """
    #  reads the data member ComponentIndices
    #      Qt3DAnimation::Animation::MappingData::channelIndices
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation11MappingData14channelIndices',
    )
    return QList['qint64']._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @targetId.SET
  def _setTargetId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::MappingData::targetId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('targetId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::MappingData::targetId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation11MappingData8targetId',
        self._valueOf(value),
    )

  @skeleton.SET
  def _setSkeleton(self, value: Qt3DAnimation.Animation.Skeleton) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::Animation::Skeleton *
    Qt3DAnimation::Animation::MappingData::skeleton'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.Animation.Skeleton, NoneType)):
      raise TypeException(
          'skeleton', value, Qt3DAnimation.Animation.Skeleton, NoneType)
    #  writes the data member Skeleton *
    #      Qt3DAnimation::Animation::MappingData::skeleton
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation11MappingData8skeleton',
        self._addressOf(value),
    )

  @jointIndex.SET
  def _setJointIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::MappingData::jointIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('jointIndex', value, int)
    #  writes the data member int
    #      Qt3DAnimation::Animation::MappingData::jointIndex
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation11MappingData10jointIndex',
        value,
    )

  @jointTransformComponent.SET
  def _setJointTransformComponent(
      self,
      value: Qt3DAnimation.Animation.JointTransformComponent,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DAnimation::Animation::JointTransformComponent
    Qt3DAnimation::Animation::MappingData::jointTransformComponent'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.Animation.JointTransformComponent):
      raise TypeException(
          'jointTransformComponent', value, Qt3DAnimation.Animation.JointTransformComponent)
    #  writes the data member JointTransformComponent
    #      Qt3DAnimation::Animation::MappingData::jointTransformComponent
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation11MappingData23jointTransformC'
        'omponent',
        value.value,
    )

  @propertyName.SET
  def _setPropertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    Qt3DAnimation::Animation::MappingData::propertyName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('propertyName', value, str)
    #  writes the data member const char *
    #      Qt3DAnimation::Animation::MappingData::propertyName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation11MappingData12propertyName',
        self._bytesOf(value),
    )

  @callback.SET
  def _setCallback(self, value: Qt3DAnimation.QAnimationCallback) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationCallback *
    Qt3DAnimation::Animation::MappingData::callback'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QAnimationCallback, NoneType)):
      raise TypeException(
          'callback', value, Qt3DAnimation.QAnimationCallback, NoneType)
    #  writes the data member QAnimationCallback *
    #      Qt3DAnimation::Animation::MappingData::callback
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation11MappingData8callback',
        self._addressOf(value),
    )

  @callbackFlags.SET
  def _setCallbackFlags(
      self,
      value: Qt3DAnimation.QAnimationCallback.Flags,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationCallback::Flags
    Qt3DAnimation::Animation::MappingData::callbackFlags'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QAnimationCallback.Flags):
      raise TypeException(
          'callbackFlags', value, Qt3DAnimation.QAnimationCallback.Flags)
    #  writes the data member QAnimationCallback::Flags
    #      Qt3DAnimation::Animation::MappingData::callbackFlags
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation11MappingData13callbackFlags',
        value.value,
    )

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::MappingData::type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member int Qt3DAnimation::Animation::MappingData::type
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation11MappingData4type', value,
    )

  @channelIndices.SET
  def _setChannelIndices(self, value: QList['qint64']) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::Animation::ComponentIndices
    Qt3DAnimation::Animation::MappingData::channelIndices'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['qint64'](value)
    if not isinstance(value, QList['qint64']):
      raise TypeException('channelIndices', value, QList['qint64'])
    #  writes the data member ComponentIndices
    #      Qt3DAnimation::Animation::MappingData::channelIndices
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation11MappingData14channelIndices',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MappingData:
    """
    Gives a new Qt3DAnimation::Animation::MappingData made by Qt's copy
    constructor: a C++ Qt3DAnimation::Animation::MappingData of its own,
    which Python owns, holding what this one holds.
    """
    return MappingData(self)

  def __deepcopy__(self, memo: dict) -> MappingData:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::MappingData whole."""
    return MappingData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::MappingData::MappingData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-mappingdata.html
    """
    #  Qt3DAnimation::Animation::MappingData::MappingData()
    self._noteCreation(MappingData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation11MappingDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: MappingData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::MappingData::MappingData(const
    Qt3DAnimation::Animation::MappingData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-mappingdata.html

    Parameters
    ----------

    other : MappingData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::MappingData, which stays Python's own.
    """
    #  Qt3DAnimation::Animation::MappingData::MappingData(const
    #      Qt3DAnimation::Animation::MappingData &other)
    self._noteCreation(MappingData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation11MappingDataC1ERKS1_',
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


#  Qt's 'QList<Qt3DAnimation::Animation::MappingData>': the list of
#  Qt3DAnimation::Animation::MappingData, which 'QList[MappingData]' gives.
#  It is made here, so that there is one as soon as there can be a
#  Qt3DAnimation::Animation::MappingData.
QList.createSpecialization(
    MappingData, 'value',
    make='ritual_list_make_Qt3DAnimation__Animation__MappingData',
    add='ritual_list_add_Qt3DAnimation__Animation__MappingData',
    size='ritual_list_size_Qt3DAnimation__Animation__MappingData',
    at='ritual_list_at_Qt3DAnimation__Animation__MappingData',
    drop='ritual_list_drop_Qt3DAnimation__Animation__MappingData',
)
