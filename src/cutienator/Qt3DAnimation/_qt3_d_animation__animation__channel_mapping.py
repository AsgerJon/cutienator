"""
Qt3DAnimation::Animation::ChannelMapping binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/channelmapping_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::ChannelMapping to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ChannelMapping(Qt3DAnimation.Animation.BackendNode):
  """
  The cute side of Qt's Qt3DAnimation::Animation::ChannelMapping: a plain
  Python object standing in front of one C++
  Qt3DAnimation::Animation::ChannelMapping.

  It is built on the cute 'Qt3DAnimation::Animation::BackendNode', as Qt's
  Qt3DAnimation::Animation::ChannelMapping is built on Qt's
  Qt3DAnimation::Animation::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::ChannelMapping that has a
  ritual and that Python can call so far, 21 names in all: 'cleanup',
  'syncFromFrontEnd', 'setChannelName', 'channelName', 'setTargetId',
  'targetId', 'setType', 'type', 'setPropertyName', 'propertyName',
  'setComponentCount', 'componentCount', 'setCallback', 'callback',
  'setCallbackFlags', 'callbackFlags', 'setSkeletonId', 'skeletonId',
  'skeleton', 'setMappingType', 'mappingType'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::ChannelMapping that Python can read are
  attributes, 9 in all: 'm_channelName', 'm_targetId', 'm_type',
  'm_componentCount', 'm_propertyName', 'm_callback', 'm_callbackFlags',
  'm_skeletonId', 'm_mappingType'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::ChannelMapping is created at the first
    use, not by 'Qt3DAnimation::Animation::ChannelMapping(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::Animation::ChannelMapping.
  """

  #  The enums Qt writes inside Qt3DAnimation::Animation::ChannelMapping,
  #  each a class in here as in C++, and the names Qt has for the
  #  combinations of its flags enums.

  class MappingType(CuteNum):
    """
    The enum 'Qt3DAnimation::Animation::ChannelMapping::MappingType' of Qt,
    with the 3 names Qt gives in it.
    """

    ChannelMappingType = Kee[int](0)
    SkeletonMappingType = Kee[int](1)
    CallbackMappingType = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::ChannelMapping'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::ChannelMapping, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_channelName = Field()
  m_targetId = Field()
  m_type = Field()
  m_componentCount = Field()
  m_propertyName = Field()
  m_callback = Field()
  m_callbackFlags = Field()
  m_skeletonId = Field()
  m_mappingType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_channelName.GET
  def _getM_channelName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::Animation::ChannelMapping::m_channelName'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::Animation::ChannelMapping::m_channelName
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ChannelMapping13m_channelNam'
        'e',
    )

  @m_targetId.GET
  def _getM_targetId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::ChannelMapping::m_targetId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::ChannelMapping. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::ChannelMapping::m_targetId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ChannelMapping10m_targetId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_type.GET
  def _getM_type(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::Animation::ChannelMapping::m_type'.
    """
    #  reads the data member int
    #      Qt3DAnimation::Animation::ChannelMapping::m_type
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ChannelMapping6m_type',
    )

  @m_componentCount.GET
  def _getM_componentCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::Animation::ChannelMapping::m_componentCount'.
    """
    #  reads the data member int
    #      Qt3DAnimation::Animation::ChannelMapping::m_componentCount
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ChannelMapping16m_componentC'
        'ount',
    )

  @m_propertyName.GET
  def _getM_propertyName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    Qt3DAnimation::Animation::ChannelMapping::m_propertyName'.
    """
    #  reads the data member const char *
    #      Qt3DAnimation::Animation::ChannelMapping::m_propertyName
    chars = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ChannelMapping14m_propertyNa'
        'me',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @m_callback.GET
  def _getM_callback(self) -> Optional[Qt3DAnimation.QAnimationCallback]:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationCallback *
    Qt3DAnimation::Animation::ChannelMapping::m_callback'.
    """
    #  reads the data member QAnimationCallback *
    #      Qt3DAnimation::Animation::ChannelMapping::m_callback
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ChannelMapping10m_callback',
    )
    return Qt3DAnimation.QAnimationCallback._cuteAt(address)

  @m_callbackFlags.GET
  def _getM_callbackFlags(self) -> Qt3DAnimation.QAnimationCallback.Flags:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationCallback::Flags
    Qt3DAnimation::Animation::ChannelMapping::m_callbackFlags'.
    """
    #  reads the data member QAnimationCallback::Flags
    #      Qt3DAnimation::Animation::ChannelMapping::m_callbackFlags
    return Qt3DAnimation.QAnimationCallback.Flags(self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ChannelMapping15m_callbackFl'
        'ags',
    ))

  @m_skeletonId.GET
  def _getM_skeletonId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::ChannelMapping::m_skeletonId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::ChannelMapping. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::ChannelMapping::m_skeletonId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ChannelMapping12m_skeletonId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_mappingType.GET
  def _getM_mappingType(self) -> MappingType:
    """
    Reads Qt's data member
    'Qt3DAnimation::Animation::ChannelMapping::MappingType
    Qt3DAnimation::Animation::ChannelMapping::m_mappingType'.
    """
    #  reads the data member MappingType
    #      Qt3DAnimation::Animation::ChannelMapping::m_mappingType
    return ChannelMapping.MappingType(self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ChannelMapping13m_mappingTyp'
        'e',
    ))

  def channelName(self) -> str:
    """
    Calls Qt's 'QString
    Qt3DAnimation::Animation::ChannelMapping::channelName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DAnimation::Animation::ChannelMapping::channelName() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation14ChannelMapping11channelNameEv',
    )

  def targetId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::ChannelMapping::targetId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DAnimation::Animation::ChannelMapping::targetId()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation14ChannelMapping8targetIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def type(self) -> int:
    """
    Calls Qt's 'int Qt3DAnimation::Animation::ChannelMapping::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html#type
    """
    #  int Qt3DAnimation::Animation::ChannelMapping::type() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation14ChannelMapping4typeEv',
    )

  def propertyName(self) -> Optional[str]:
    """
    Calls Qt's 'const char
    *Qt3DAnimation::Animation::ChannelMapping::propertyName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *Qt3DAnimation::Animation::ChannelMapping::propertyName()
    #      const
    chars = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation14ChannelMapping12propertyNameE'
        'v',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  def componentCount(self) -> int:
    """
    Calls Qt's 'int
    Qt3DAnimation::Animation::ChannelMapping::componentCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html
    """
    #  int Qt3DAnimation::Animation::ChannelMapping::componentCount() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation14ChannelMapping14componentCoun'
        'tEv',
    )

  def callback(self) -> Optional[Qt3DAnimation.QAnimationCallback]:
    """
    Calls Qt's 'QAnimationCallback
    *Qt3DAnimation::Animation::ChannelMapping::callback() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Returns
    -------

    Optional[Qt3DAnimation.QAnimationCallback]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationCallback
    #      *Qt3DAnimation::Animation::ChannelMapping::callback() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation14ChannelMapping8callbackEv',
    )
    return Qt3DAnimation.QAnimationCallback._cuteAt(address)

  def callbackFlags(self) -> Qt3DAnimation.QAnimationCallback.Flags:
    """
    Calls Qt's 'QAnimationCallback::Flags
    Qt3DAnimation::Animation::ChannelMapping::callbackFlags() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Returns
    -------

    Qt3DAnimation.QAnimationCallback.Flags
      The value standing for the combination Qt gave back.
    """
    #  QAnimationCallback::Flags
    #      Qt3DAnimation::Animation::ChannelMapping::callbackFlags() const
    return Qt3DAnimation.QAnimationCallback.Flags(self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation14ChannelMapping13callbackFlags'
        'Ev',
    ))

  def skeletonId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::ChannelMapping::skeletonId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::ChannelMapping::skeletonId() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation14ChannelMapping10skeletonIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def skeleton(self) -> Optional[Qt3DAnimation.Animation.Skeleton]:
    """
    Calls Qt's 'Skeleton
    *Qt3DAnimation::Animation::ChannelMapping::skeleton() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Returns
    -------

    Optional[Qt3DAnimation.Animation.Skeleton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Skeleton *Qt3DAnimation::Animation::ChannelMapping::skeleton() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation14ChannelMapping8skeletonEv',
    )
    return Qt3DAnimation.Animation.Skeleton._cuteAt(address)

  def mappingType(self) -> MappingType:
    """
    Calls Qt's 'MappingType
    Qt3DAnimation::Animation::ChannelMapping::mappingType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Returns
    -------

    MappingType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'MappingType(number)'
      gives.
    """
    #  MappingType Qt3DAnimation::Animation::ChannelMapping::mappingType()
    #      const
    return ChannelMapping.MappingType(self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation14ChannelMapping11mappingTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_channelName.SET
  def _setM_channelName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::Animation::ChannelMapping::m_channelName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_channelName', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::Animation::ChannelMapping::m_channelName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ChannelMapping13m_channelNam'
        'e',
        value,
    )

  @m_targetId.SET
  def _setM_targetId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::ChannelMapping::m_targetId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_targetId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::ChannelMapping::m_targetId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ChannelMapping10m_targetId',
        self._valueOf(value),
    )

  @m_type.SET
  def _setM_type(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::ChannelMapping::m_type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_type', value, int)
    #  writes the data member int
    #      Qt3DAnimation::Animation::ChannelMapping::m_type
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ChannelMapping6m_type', value,
    )

  @m_componentCount.SET
  def _setM_componentCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::ChannelMapping::m_componentCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_componentCount', value, int)
    #  writes the data member int
    #      Qt3DAnimation::Animation::ChannelMapping::m_componentCount
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ChannelMapping16m_componentC'
        'ount',
        value,
    )

  @m_propertyName.SET
  def _setM_propertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    Qt3DAnimation::Animation::ChannelMapping::m_propertyName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_propertyName', value, str)
    #  writes the data member const char *
    #      Qt3DAnimation::Animation::ChannelMapping::m_propertyName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ChannelMapping14m_propertyNa'
        'me',
        self._bytesOf(value),
    )

  @m_callback.SET
  def _setM_callback(self, value: Qt3DAnimation.QAnimationCallback) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationCallback *
    Qt3DAnimation::Animation::ChannelMapping::m_callback'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QAnimationCallback, NoneType)):
      raise TypeException(
          'm_callback', value, Qt3DAnimation.QAnimationCallback, NoneType)
    #  writes the data member QAnimationCallback *
    #      Qt3DAnimation::Animation::ChannelMapping::m_callback
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ChannelMapping10m_callback',
        self._addressOf(value),
    )

  @m_callbackFlags.SET
  def _setM_callbackFlags(
      self,
      value: Qt3DAnimation.QAnimationCallback.Flags,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationCallback::Flags
    Qt3DAnimation::Animation::ChannelMapping::m_callbackFlags'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QAnimationCallback.Flags):
      raise TypeException(
          'm_callbackFlags', value, Qt3DAnimation.QAnimationCallback.Flags)
    #  writes the data member QAnimationCallback::Flags
    #      Qt3DAnimation::Animation::ChannelMapping::m_callbackFlags
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ChannelMapping15m_callbackFl'
        'ags',
        value.value,
    )

  @m_skeletonId.SET
  def _setM_skeletonId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::ChannelMapping::m_skeletonId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_skeletonId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::ChannelMapping::m_skeletonId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ChannelMapping12m_skeletonId',
        self._valueOf(value),
    )

  @m_mappingType.SET
  def _setM_mappingType(self, value: MappingType) -> None:
    """
    Writes Qt's data member
    'Qt3DAnimation::Animation::ChannelMapping::MappingType
    Qt3DAnimation::Animation::ChannelMapping::m_mappingType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, ChannelMapping.MappingType):
      raise TypeException('m_mappingType', value, ChannelMapping.MappingType)
    #  writes the data member MappingType
    #      Qt3DAnimation::Animation::ChannelMapping::m_mappingType
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ChannelMapping13m_mappingTyp'
        'e',
        value.value,
    )

  @overload(str)
  def setChannelName(self, channelName: str) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ChannelMapping::setChannelName(const QString
    &channelName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Parameters
    ----------

    channelName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DAnimation::Animation::ChannelMapping::setChannelName(const
    #      QString &channelName)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMapping14setChannelName'
        'ERK7QString',
        channelName,
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def setTargetId(self, targetId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ChannelMapping::setTargetId(Qt3DCore::QNodeId
    targetId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Parameters
    ----------

    targetId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DAnimation::Animation::ChannelMapping::setTargetId(Qt3DCore::
    #      QNodeId targetId)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMapping11setTargetIdEN8'
        'Qt3DCore7QNodeIdE',
        self._valueOf(targetId),
    )

  @overload(int)
  def setType(self, type: int) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::ChannelMapping::setType(int
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Parameters
    ----------

    type : int
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::ChannelMapping::setType(int type)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMapping7setTypeEi', type,
    )

  @overload(str)
  @overload(NoneType)
  def setPropertyName(self, propertyName: Optional[str]) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ChannelMapping::setPropertyName(const char
    *propertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Parameters
    ----------

    propertyName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void Qt3DAnimation::Animation::ChannelMapping::setPropertyName(const
    #      char *propertyName)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMapping15setPropertyNam'
        'eEPKc',
        self._bytesOf(propertyName),
    )

  @overload(int)
  def setComponentCount(self, componentCount: int) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ChannelMapping::setComponentCount(int
    componentCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Parameters
    ----------

    componentCount : int
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::ChannelMapping::setComponentCount(int
    #      componentCount)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMapping17setComponentCo'
        'untEi',
        componentCount,
    )

  @overload(WAIT['Qt3DAnimation.QAnimationCallback'])
  @overload(NoneType)
  def setCallback(
      self,
      callback: Optional[Qt3DAnimation.QAnimationCallback],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ChannelMapping::setCallback(QAnimationCallback
    *callback)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Parameters
    ----------

    callback : Optional[Qt3DAnimation.QAnimationCallback]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DAnimation::Animation::ChannelMapping::setCallback(
    #      QAnimationCallback *callback)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMapping11setCallbackEPN'
        'S_18QAnimationCallbackE',
        self._addressOf(callback),
    )

  @overload(Qt3DAnimation.QAnimationCallback.Flags)
  def setCallbackFlags(
      self,
      flags: Qt3DAnimation.QAnimationCallback.Flags,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ChannelMapping::setCallbackFlags(
    QAnimationCallback::Flags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Parameters
    ----------

    flags : Qt3DAnimation.QAnimationCallback.Flags
      Passed on as its number.
    """
    #  void Qt3DAnimation::Animation::ChannelMapping::setCallbackFlags(
    #      QAnimationCallback::Flags flags)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMapping16setCallbackFla'
        'gsE6QFlagsINS_18QAnimationCallback4FlagEE',
        flags.value,
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def setSkeletonId(self, skeletonId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ChannelMapping::setSkeletonId(Qt3DCore::QNodeId
    skeletonId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Parameters
    ----------

    skeletonId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DAnimation::Animation::ChannelMapping::setSkeletonId(
    #      Qt3DCore::QNodeId skeletonId)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMapping13setSkeletonIdE'
        'N8Qt3DCore7QNodeIdE',
        self._valueOf(skeletonId),
    )

  @overload(MappingType)
  def setMappingType(self, mappingType: MappingType) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ChannelMapping::setMappingType(MappingType
    mappingType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Parameters
    ----------

    mappingType : MappingType
      Passed on as its number.
    """
    #  void Qt3DAnimation::Animation::ChannelMapping::setMappingType(
    #      MappingType mappingType)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMapping14setMappingType'
        'ENS1_11MappingTypeE',
        mappingType.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ChannelMapping::ChannelMapping()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html
    """
    #  Qt3DAnimation::Animation::ChannelMapping::ChannelMapping()
    self._noteCreation(ChannelMapping, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMappingC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::ChannelMapping::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html
    """
    #  void Qt3DAnimation::Animation::ChannelMapping::cleanup()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMapping7cleanupEv',
    )

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ChannelMapping::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapping.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::ChannelMapping::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN13Qt3DAnimation9Animation14ChannelMapping16syncFromFrontE'
        'ndEPKN8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13Qt3DAnimation9Animation14ChannelMapping16syncFrom'
          'FrontEndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)


#  Qt's 'QList<Qt3DAnimation::Animation::ChannelMapping *>': the list of
#  Qt3DAnimation::Animation::ChannelMapping, which 'QList[ChannelMapping]'
#  gives. It is made here, so that there is one as soon as there can be a
#  Qt3DAnimation::Animation::ChannelMapping.
QList.createSpecialization(
    ChannelMapping, 'address',
    make='ritual_list_make_Qt3DAnimation__Animation__ChannelMapping_ptr',
    add='ritual_list_add_Qt3DAnimation__Animation__ChannelMapping_ptr',
    size='ritual_list_size_Qt3DAnimation__Animation__ChannelMapping_ptr',
    at='ritual_list_at_Qt3DAnimation__Animation__ChannelMapping_ptr',
    drop='ritual_list_drop_Qt3DAnimation__Animation__ChannelMapping_ptr',
)
