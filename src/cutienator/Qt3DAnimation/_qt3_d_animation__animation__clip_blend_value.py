"""
Qt3DAnimation::Animation::ClipBlendValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/clipblendvalue_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::ClipBlendValue to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ClipBlendValue(Qt3DAnimation.Animation.ClipBlendNode):
  """
  The cute side of Qt's Qt3DAnimation::Animation::ClipBlendValue: a plain
  Python object standing in front of one C++
  Qt3DAnimation::Animation::ClipBlendValue.

  It is built on the cute 'Qt3DAnimation::Animation::ClipBlendNode', as Qt's
  Qt3DAnimation::Animation::ClipBlendValue is built on Qt's
  Qt3DAnimation::Animation::ClipBlendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::ClipBlendValue that has a
  ritual and that Python can call so far, 8 names in all: 'clipId',
  'setClipId', 'syncFromFrontEnd', 'allDependencyIds',
  'currentDependencyIds', 'duration', 'setClipFormat', 'clipFormat'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::ClipBlendValue that Python can read are
  attributes, 3 in all: 'm_clipId', 'm_animatorIds', 'm_clipFormats'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::Animation::ClipBlendValue::~ClipBlendValue()': the
    destructor: Python never removes a C++
    Qt3DAnimation::Animation::ClipBlendValue.
  - Qt's 'const ClipFormat
    &Qt3DAnimation::Animation::ClipBlendValue::clipFormat(Qt3DCore::QNodeId
    animatorId) const': takes in Python what 'ClipFormat
    &Qt3DAnimation::Animation::ClipBlendValue::clipFormat(Qt3DCore::QNodeId
    animatorId)' takes.
  - Qt's 'ClipResults Qt3DAnimation::Animation::ClipBlendValue::doBlend(const
    QList<ClipResults> &blendData) const': names
    'QList<Qt3DAnimation::Animation::ClipResults>', which has no cute class
    yet.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::ClipBlendValue is created at the first
    use, not by 'Qt3DAnimation::Animation::ClipBlendValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::Animation::ClipBlendValue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::ClipBlendValue'

  #  A C++ Qt3DAnimation::Animation::ClipBlendValue Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_Animation_ClipBlendValue'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::ClipBlendValue, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_clipId = Field()
  m_animatorIds = Field()
  m_clipFormats = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clipId.GET
  def _getM_clipId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::ClipBlendValue::m_clipId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::ClipBlendValue. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::ClipBlendValue::m_clipId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ClipBlendValue8m_clipId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_animatorIds.GET
  def _getM_animatorIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DAnimation::Animation::ClipBlendValue::m_animatorIds' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::Animation::ClipBlendValue. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DAnimation::Animation::ClipBlendValue::m_animatorIds
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ClipBlendValue13m_animatorId'
        's',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_clipFormats.GET
  def _getM_clipFormats(self) -> QList[Qt3DAnimation.Animation.ClipFormat]:
    """
    Reads Qt's data member 'QList<Qt3DAnimation::Animation::ClipFormat>
    Qt3DAnimation::Animation::ClipBlendValue::m_clipFormats' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::Animation::ClipBlendValue. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<ClipFormat>
    #      Qt3DAnimation::Animation::ClipBlendValue::m_clipFormats
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation14ClipBlendValue13m_clipFormat'
        's',
    )
    return QList[Qt3DAnimation.Animation.ClipFormat]._cuteInside(address, self)

  def clipId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::ClipBlendValue::clipId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendvalue.html#clipId

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DAnimation::Animation::ClipBlendValue::clipId()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation14ClipBlendValue6clipIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def allDependencyIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DAnimation::Animation::ClipBlendValue::allDependencyIds() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendvalue.html

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DAnimation::Animation::ClipBlendValue::allDependencyIds() const
    ritual = (
        'ritual_ZNK13Qt3DAnimation9Animation14ClipBlendValue16allDependency'
        'IdsEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK13Qt3DAnimation9Animation14ClipBlendValue16allDepe'
          'ndencyIdsEv')
    address = self.uglySide.call(ritual)
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def currentDependencyIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DAnimation::Animation::ClipBlendValue::currentDependencyIds() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendvalue.html

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DAnimation::Animation::ClipBlendValue::currentDependencyIds()
    #      const
    ritual = (
        'ritual_ZNK13Qt3DAnimation9Animation14ClipBlendValue20currentDepend'
        'encyIdsEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK13Qt3DAnimation9Animation14ClipBlendValue20current'
          'DependencyIdsEv')
    address = self.uglySide.call(ritual)
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def duration(self) -> float:
    """
    Calls Qt's 'double Qt3DAnimation::Animation::ClipBlendValue::duration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendvalue.html
    """
    #  double Qt3DAnimation::Animation::ClipBlendValue::duration() const
    ritual = 'ritual_ZNK13Qt3DAnimation9Animation14ClipBlendValue8durationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK13Qt3DAnimation9Animation14ClipBlendValue8duration'
          'Ev')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clipId.SET
  def _setM_clipId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::ClipBlendValue::m_clipId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_clipId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::ClipBlendValue::m_clipId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ClipBlendValue8m_clipId',
        self._valueOf(value),
    )

  @m_animatorIds.SET
  def _setM_animatorIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DAnimation::Animation::ClipBlendValue::m_animatorIds'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_animatorIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DAnimation::Animation::ClipBlendValue::m_animatorIds
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ClipBlendValue13m_animatorId'
        's',
        self._valueOf(value),
    )

  @m_clipFormats.SET
  def _setM_clipFormats(
      self,
      value: QList[Qt3DAnimation.Animation.ClipFormat],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DAnimation::Animation::ClipFormat>
    Qt3DAnimation::Animation::ClipBlendValue::m_clipFormats'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.ClipFormat](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.ClipFormat]):
      raise TypeException(
          'm_clipFormats', value, QList[Qt3DAnimation.Animation.ClipFormat])
    #  writes the data member QList<ClipFormat>
    #      Qt3DAnimation::Animation::ClipBlendValue::m_clipFormats
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation14ClipBlendValue13m_clipFormat'
        's',
        self._valueOf(value),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def setClipId(self, clipId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ClipBlendValue::setClipId(Qt3DCore::QNodeId
    clipId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendvalue.html

    Parameters
    ----------

    clipId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DAnimation::Animation::ClipBlendValue::setClipId(Qt3DCore::
    #      QNodeId clipId)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ClipBlendValue9setClipIdEN8Qt3'
        'DCore7QNodeIdE',
        self._valueOf(clipId),
    )

  @overload(
      WAIT['Qt3DCore.QNodeId'], WAIT['Qt3DAnimation.Animation.ClipFormat'],
  )
  def setClipFormat(
      self,
      animatorId: Qt3DCore.QNodeId,
      formatIndices: Qt3DAnimation.Animation.ClipFormat,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ClipBlendValue::setClipFormat(Qt3DCore::QNodeId
    animatorId, const ClipFormat &formatIndices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendvalue.html

    Parameters
    ----------

    animatorId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    formatIndices : Qt3DAnimation.Animation.ClipFormat
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::ClipFormat, which stays Python's own.
    """
    #  void Qt3DAnimation::Animation::ClipBlendValue::setClipFormat(
    #      Qt3DCore::QNodeId animatorId, const ClipFormat &formatIndices)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ClipBlendValue13setClipFormatE'
        'N8Qt3DCore7QNodeIdERKNS0_10ClipFormatE',
        self._valueOf(animatorId), self._valueOf(formatIndices),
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
    'Qt3DAnimation::Animation::ClipBlendValue::ClipBlendValue()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendvalue.html
    """
    #  Qt3DAnimation::Animation::ClipBlendValue::ClipBlendValue()
    self._noteCreation(ClipBlendValue, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation14ClipBlendValueC1Ev'))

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

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ClipBlendValue::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendvalue.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::ClipBlendValue::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN13Qt3DAnimation9Animation14ClipBlendValue16syncFromFrontE'
        'ndEPKN8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13Qt3DAnimation9Animation14ClipBlendValue16syncFrom'
          'FrontEndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def clipFormat(
      self,
      animatorId: Qt3DCore.QNodeId,
  ) -> Optional[Qt3DAnimation.Animation.ClipFormat]:
    """
    Calls Qt's 'ClipFormat
    &Qt3DAnimation::Animation::ClipBlendValue::clipFormat(Qt3DCore::QNodeId
    animatorId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendvalue.html

    Parameters
    ----------

    animatorId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DAnimation.Animation.ClipFormat]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  ClipFormat
    #      &Qt3DAnimation::Animation::ClipBlendValue::clipFormat(Qt3DCore::
    #      QNodeId animatorId)
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation14ClipBlendValue10clipFormatEN8Q'
        't3DCore7QNodeIdE',
        self._valueOf(animatorId),
    )
    return Qt3DAnimation.Animation.ClipFormat._cuteAt(address)
