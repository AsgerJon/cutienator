"""
Qt3DAnimation::Animation::AnimationClip binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationclip_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::AnimationClip to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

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

  from ..QtCore import QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AnimationClip(Qt3DAnimation.Animation.BackendNode):
  """
  The cute side of Qt's Qt3DAnimation::Animation::AnimationClip: a plain
  Python object standing in front of one C++
  Qt3DAnimation::Animation::AnimationClip.

  It is built on the cute 'Qt3DAnimation::Animation::BackendNode', as Qt's
  Qt3DAnimation::Animation::AnimationClip is built on Qt's
  Qt3DAnimation::Animation::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::AnimationClip that has a
  ritual and that Python can call so far, 21 names in all: 'cleanup',
  'setSource', 'source', 'setStatus', 'status', 'syncFromFrontEnd',
  'addDependingClipAnimator', 'addDependingBlendedClipAnimator', 'name',
  'channels', 'loadAnimation', 'setDuration', 'duration', 'channelIndex',
  'channelCount', 'channelComponentBaseIndex', 'loadAnimationFromUrl',
  'loadAnimationFromData', 'clearData', 'findDuration',
  'findChannelComponentCount'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::AnimationClip that Python can read are
  attributes, 10 in all: 'm_source', 'm_status', 'm_clipData', 'm_dataType',
  'm_name', 'm_channels', 'm_duration', 'm_channelComponentCount',
  'm_dependingAnimators', 'm_dependingBlendedAnimators'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::AnimationClip is created at the first
    use, not by 'Qt3DAnimation::Animation::AnimationClip(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::Animation::AnimationClip.
  """

  #  The enums Qt writes inside Qt3DAnimation::Animation::AnimationClip, each
  #  a class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class ClipDataType(CuteNum):
    """
    The enum 'Qt3DAnimation::Animation::AnimationClip::ClipDataType' of Qt,
    with the 3 names Qt gives in it.
    """

    Unknown = Kee[int](0)
    File = Kee[int](1)
    Data = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::AnimationClip'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::AnimationClip, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_source = Field()
  m_status = Field()
  m_clipData = Field()
  m_dataType = Field()
  m_name = Field()
  m_channels = Field()
  m_duration = Field()
  m_channelComponentCount = Field()
  m_dependingAnimators = Field()
  m_dependingBlendedAnimators = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DAnimation::Animation::AnimationClip::m_source' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::AnimationClip. It keeps this object alive
    while it is held.
    """
    #  reads the data member QUrl
    #      Qt3DAnimation::Animation::AnimationClip::m_source
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13AnimationClip8m_source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_status.GET
  def _getM_status(self) -> Qt3DAnimation.QAnimationClipLoader.Status:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationClipLoader::Status
    Qt3DAnimation::Animation::AnimationClip::m_status'.
    """
    #  reads the data member QAnimationClipLoader::Status
    #      Qt3DAnimation::Animation::AnimationClip::m_status
    return Qt3DAnimation.QAnimationClipLoader.Status(self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13AnimationClip8m_status',
    ))

  @m_clipData.GET
  def _getM_clipData(self) -> Qt3DAnimation.QAnimationClipData:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationClipData
    Qt3DAnimation::Animation::AnimationClip::m_clipData' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::AnimationClip. It keeps this object alive
    while it is held.
    """
    #  reads the data member QAnimationClipData
    #      Qt3DAnimation::Animation::AnimationClip::m_clipData
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13AnimationClip10m_clipData',
    )
    return Qt3DAnimation.QAnimationClipData._cuteInside(address, self)

  @m_dataType.GET
  def _getM_dataType(self) -> ClipDataType:
    """
    Reads Qt's data member
    'Qt3DAnimation::Animation::AnimationClip::ClipDataType
    Qt3DAnimation::Animation::AnimationClip::m_dataType'.
    """
    #  reads the data member ClipDataType
    #      Qt3DAnimation::Animation::AnimationClip::m_dataType
    return AnimationClip.ClipDataType(self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13AnimationClip10m_dataType',
    ))

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::Animation::AnimationClip::m_name'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::Animation::AnimationClip::m_name
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13AnimationClip6m_name',
    )

  @m_channels.GET
  def _getM_channels(self) -> QList[Qt3DAnimation.Animation.Channel]:
    """
    Reads Qt's data member 'QVector<Qt3DAnimation::Animation::Channel>
    Qt3DAnimation::Animation::AnimationClip::m_channels' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::AnimationClip. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector<Channel>
    #      Qt3DAnimation::Animation::AnimationClip::m_channels
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13AnimationClip10m_channels',
    )
    return QList[Qt3DAnimation.Animation.Channel]._cuteInside(address, self)

  @m_duration.GET
  def _getM_duration(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::Animation::AnimationClip::m_duration'.
    """
    #  reads the data member float
    #      Qt3DAnimation::Animation::AnimationClip::m_duration
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13AnimationClip10m_duration',
    )

  @m_channelComponentCount.GET
  def _getM_channelComponentCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    Qt3DAnimation::Animation::AnimationClip::m_channelComponentCount'.
    """
    #  reads the data member qsizetype
    #      Qt3DAnimation::Animation::AnimationClip::m_channelComponentCount
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13AnimationClip23m_channelComp'
        'onentCount',
    )

  @m_dependingAnimators.GET
  def _getM_dependingAnimators(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DAnimation::Animation::AnimationClip::m_dependingAnimators' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::Animation::AnimationClip. It keeps this
    object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DAnimation::Animation::AnimationClip::m_dependingAnimators
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13AnimationClip20m_dependingAn'
        'imators',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_dependingBlendedAnimators.GET
  def _getM_dependingBlendedAnimators(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DAnimation::Animation::AnimationClip::m_dependingBlendedAnimators' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DAnimation::Animation::AnimationClip. It keeps
    this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DAnimation::Animation::AnimationClip::
    #      m_dependingBlendedAnimators
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13AnimationClip27m_dependingBl'
        'endedAnimators',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  def source(self) -> QUrl:
    """
    Calls Qt's 'QUrl Qt3DAnimation::Animation::AnimationClip::source()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl Qt3DAnimation::Animation::AnimationClip::source() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13AnimationClip6sourceEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def status(self) -> Qt3DAnimation.QAnimationClipLoader.Status:
    """
    Calls Qt's 'QAnimationClipLoader::Status
    Qt3DAnimation::Animation::AnimationClip::status() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html#status

    Returns
    -------

    Qt3DAnimation.QAnimationClipLoader.Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DAnimation.QAnimationClipLoader.Status(number)' gives.
    """
    #  QAnimationClipLoader::Status
    #      Qt3DAnimation::Animation::AnimationClip::status() const
    return Qt3DAnimation.QAnimationClipLoader.Status(self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13AnimationClip6statusEv',
    ))

  def name(self) -> str:
    """
    Calls Qt's 'QString Qt3DAnimation::Animation::AnimationClip::name()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DAnimation::Animation::AnimationClip::name() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13AnimationClip4nameEv',
    )

  def channels(self) -> QList[Qt3DAnimation.Animation.Channel]:
    """
    Calls Qt's 'const QVector<Channel>
    &Qt3DAnimation::Animation::AnimationClip::channels() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html

    Returns
    -------

    QList[Qt3DAnimation.Animation.Channel]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QVector<Channel>
    #      &Qt3DAnimation::Animation::AnimationClip::channels() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13AnimationClip8channelsEv',
    )
    return QList[Qt3DAnimation.Animation.Channel]._cuteOwning(address)

  def duration(self) -> float:
    """
    Calls Qt's 'float Qt3DAnimation::Animation::AnimationClip::duration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html
    """
    #  float Qt3DAnimation::Animation::AnimationClip::duration() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13AnimationClip8durationEv',
    )

  @overload(str, int)
  def channelIndex(self, channelName: str, jointIndex: int) -> int:
    """
    Calls Qt's 'qsizetype
    Qt3DAnimation::Animation::AnimationClip::channelIndex(const QString
    &channelName, qsizetype jointIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html

    Parameters
    ----------

    channelName : str
      Passed on as it is: a QString is made of it for the call.

    jointIndex : int
      Passed on as it is.
    """
    #  qsizetype Qt3DAnimation::Animation::AnimationClip::channelIndex(const
    #      QString &channelName, qsizetype jointIndex) const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13AnimationClip12channelIndexER'
        'K7QStringx',
        channelName, jointIndex,
    )

  def channelCount(self) -> int:
    """
    Calls Qt's 'qsizetype
    Qt3DAnimation::Animation::AnimationClip::channelCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html
    """
    #  qsizetype Qt3DAnimation::Animation::AnimationClip::channelCount()
    #      const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13AnimationClip12channelCountEv',
    )

  @overload(int)
  def channelComponentBaseIndex(self, channelGroupIndex: int) -> int:
    """
    Calls Qt's 'qsizetype
    Qt3DAnimation::Animation::AnimationClip::channelComponentBaseIndex(
    qsizetype channelGroupIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html

    Parameters
    ----------

    channelGroupIndex : int
      Passed on as it is.
    """
    #  qsizetype Qt3DAnimation::Animation::AnimationClip::
    #      channelComponentBaseIndex(qsizetype channelGroupIndex) const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13AnimationClip25channelCompone'
        'ntBaseIndexEx',
        channelGroupIndex,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DAnimation::Animation::AnimationClip::m_source'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DAnimation::Animation::AnimationClip::m_source
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13AnimationClip8m_source',
        self._valueOf(value),
    )

  @m_status.SET
  def _setM_status(
      self,
      value: Qt3DAnimation.QAnimationClipLoader.Status,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationClipLoader::Status
    Qt3DAnimation::Animation::AnimationClip::m_status'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QAnimationClipLoader.Status):
      raise TypeException(
          'm_status', value, Qt3DAnimation.QAnimationClipLoader.Status)
    #  writes the data member QAnimationClipLoader::Status
    #      Qt3DAnimation::Animation::AnimationClip::m_status
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13AnimationClip8m_status',
        value.value,
    )

  @m_clipData.SET
  def _setM_clipData(self, value: Qt3DAnimation.QAnimationClipData) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationClipData
    Qt3DAnimation::Animation::AnimationClip::m_clipData'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QAnimationClipData):
      raise TypeException(
          'm_clipData', value, Qt3DAnimation.QAnimationClipData)
    #  writes the data member QAnimationClipData
    #      Qt3DAnimation::Animation::AnimationClip::m_clipData
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13AnimationClip10m_clipData',
        self._valueOf(value),
    )

  @m_dataType.SET
  def _setM_dataType(self, value: ClipDataType) -> None:
    """
    Writes Qt's data member
    'Qt3DAnimation::Animation::AnimationClip::ClipDataType
    Qt3DAnimation::Animation::AnimationClip::m_dataType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, AnimationClip.ClipDataType):
      raise TypeException('m_dataType', value, AnimationClip.ClipDataType)
    #  writes the data member ClipDataType
    #      Qt3DAnimation::Animation::AnimationClip::m_dataType
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13AnimationClip10m_dataType',
        value.value,
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::Animation::AnimationClip::m_name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::Animation::AnimationClip::m_name
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13AnimationClip6m_name', value,
    )

  @m_channels.SET
  def _setM_channels(
      self,
      value: QList[Qt3DAnimation.Animation.Channel],
  ) -> None:
    """
    Writes Qt's data member 'QVector<Qt3DAnimation::Animation::Channel>
    Qt3DAnimation::Animation::AnimationClip::m_channels'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.Channel](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.Channel]):
      raise TypeException(
          'm_channels', value, QList[Qt3DAnimation.Animation.Channel])
    #  writes the data member QVector<Channel>
    #      Qt3DAnimation::Animation::AnimationClip::m_channels
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13AnimationClip10m_channels',
        self._valueOf(value),
    )

  @m_duration.SET
  def _setM_duration(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::Animation::AnimationClip::m_duration'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_duration', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::Animation::AnimationClip::m_duration
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13AnimationClip10m_duration',
        value,
    )

  @m_channelComponentCount.SET
  def _setM_channelComponentCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    Qt3DAnimation::Animation::AnimationClip::m_channelComponentCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_channelComponentCount', value, int)
    #  writes the data member qsizetype
    #      Qt3DAnimation::Animation::AnimationClip::m_channelComponentCount
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13AnimationClip23m_channelComp'
        'onentCount',
        value,
    )

  @m_dependingAnimators.SET
  def _setM_dependingAnimators(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DAnimation::Animation::AnimationClip::m_dependingAnimators'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_dependingAnimators', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DAnimation::Animation::AnimationClip::m_dependingAnimators
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13AnimationClip20m_dependingAn'
        'imators',
        self._valueOf(value),
    )

  @m_dependingBlendedAnimators.SET
  def _setM_dependingBlendedAnimators(
      self,
      value: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DAnimation::Animation::AnimationClip::m_dependingBlendedAnimators'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_dependingBlendedAnimators', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DAnimation::Animation::AnimationClip::
    #      m_dependingBlendedAnimators
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13AnimationClip27m_dependingBl'
        'endedAnimators',
        self._valueOf(value),
    )

  @overload(QUrl)
  def setSource(self, source: QUrl) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::AnimationClip::setSource(const
    QUrl &source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html

    Parameters
    ----------

    source : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void Qt3DAnimation::Animation::AnimationClip::setSource(const QUrl
    #      &source)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip9setSourceERK4QUr'
        'l',
        self._valueOf(source),
    )

  @overload(Qt3DAnimation.QAnimationClipLoader.Status)
  def setStatus(
      self,
      status: Qt3DAnimation.QAnimationClipLoader.Status,
  ) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::AnimationClip::setStatus(
    QAnimationClipLoader::Status status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html

    Parameters
    ----------

    status : Qt3DAnimation.QAnimationClipLoader.Status
      Passed on as its number.
    """
    #  void Qt3DAnimation::Animation::AnimationClip::setStatus(
    #      QAnimationClipLoader::Status status)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip9setStatusENS_20Q'
        'AnimationClipLoader6StatusE',
        status.value,
    )

  @overload(float)
  def setDuration(self, duration: float) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::AnimationClip::setDuration(float duration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html

    Parameters
    ----------

    duration : float
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::AnimationClip::setDuration(float
    #      duration)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip11setDurationEf',
        duration,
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
    'Qt3DAnimation::Animation::AnimationClip::AnimationClip()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html
    """
    #  Qt3DAnimation::Animation::AnimationClip::AnimationClip()
    self._noteCreation(AnimationClip, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClipC1Ev',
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
    Calls Qt's 'void Qt3DAnimation::Animation::AnimationClip::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html#cleanup
    """
    #  void Qt3DAnimation::Animation::AnimationClip::cleanup()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip7cleanupEv',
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
    Qt3DAnimation::Animation::AnimationClip::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::AnimationClip::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip16syncFromFrontEn'
        'dEPKN8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13Qt3DAnimation9Animation13AnimationClip16syncFromF'
          'rontEndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def addDependingClipAnimator(self, id: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::AnimationClip::addDependingClipAnimator(const
    Qt3DCore::QNodeId &id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void
    #      Qt3DAnimation::Animation::AnimationClip::addDependingClipAnimator(
    #      const Qt3DCore::QNodeId &id)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip24addDependingCli'
        'pAnimatorERKN8Qt3DCore7QNodeIdE',
        self._valueOf(id),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def addDependingBlendedClipAnimator(self, id: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::AnimationClip::addDependingBlendedClipAnimator(
    const Qt3DCore::QNodeId &id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DAnimation::Animation::AnimationClip::
    #      addDependingBlendedClipAnimator(const Qt3DCore::QNodeId &id)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip31addDependingBle'
        'ndedClipAnimatorERKN8Qt3DCore7QNodeIdE',
        self._valueOf(id),
    )

  def loadAnimation(self) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::AnimationClip::loadAnimation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html
    """
    #  void Qt3DAnimation::Animation::AnimationClip::loadAnimation()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip13loadAnimationEv',
    )

  def loadAnimationFromUrl(self) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::AnimationClip::loadAnimationFromUrl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html
    """
    #  void Qt3DAnimation::Animation::AnimationClip::loadAnimationFromUrl()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip20loadAnimationFr'
        'omUrlEv',
    )

  def loadAnimationFromData(self) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::AnimationClip::loadAnimationFromData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html
    """
    #  void Qt3DAnimation::Animation::AnimationClip::loadAnimationFromData()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip21loadAnimationFr'
        'omDataEv',
    )

  def clearData(self) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::AnimationClip::clearData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html
    """
    #  void Qt3DAnimation::Animation::AnimationClip::clearData()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip9clearDataEv',
    )

  def findDuration(self) -> float:
    """
    Calls Qt's 'float
    Qt3DAnimation::Animation::AnimationClip::findDuration()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html
    """
    #  float Qt3DAnimation::Animation::AnimationClip::findDuration()
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip12findDurationEv',
    )

  def findChannelComponentCount(self) -> int:
    """
    Calls Qt's 'qsizetype
    Qt3DAnimation::Animation::AnimationClip::findChannelComponentCount()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationclip.html
    """
    #  qsizetype Qt3DAnimation::Animation::AnimationClip::
    #      findChannelComponentCount()
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13AnimationClip25findChannelComp'
        'onentCountEv',
    )
