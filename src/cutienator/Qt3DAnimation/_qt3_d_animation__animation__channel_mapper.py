"""
Qt3DAnimation::Animation::ChannelMapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/channelmapper_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::ChannelMapper to be private: it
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
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ChannelMapper(Qt3DAnimation.Animation.BackendNode):
  """
  The cute side of Qt's Qt3DAnimation::Animation::ChannelMapper: a plain
  Python object standing in front of one C++
  Qt3DAnimation::Animation::ChannelMapper.

  It is built on the cute 'Qt3DAnimation::Animation::BackendNode', as Qt's
  Qt3DAnimation::Animation::ChannelMapper is built on Qt's
  Qt3DAnimation::Animation::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::ChannelMapper that has a
  ritual and that Python can call so far, 5 names in all: 'cleanup',
  'syncFromFrontEnd', 'setMappingIds', 'mappingIds', 'updateMappings'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::ChannelMapper that Python can read are
  attributes, 3 in all: 'm_mappingIds', 'm_mappings', 'm_isDirty'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVector<ChannelMapping *>
    Qt3DAnimation::Animation::ChannelMapper::mappings() const': gives a type
    Python has no way to take yet.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::ChannelMapper is created at the first
    use, not by 'Qt3DAnimation::Animation::ChannelMapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::Animation::ChannelMapper.
  - Each name of Qt's Qt3DAnimation::Animation::ChannelMapper that has no
    cute function yet, 'mappings', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::ChannelMapper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::ChannelMapper, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_mappingIds = Field()
  m_mappings = Field()
  m_isDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mappingIds.GET
  def _getM_mappingIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DAnimation::Animation::ChannelMapper::m_mappingIds' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::ChannelMapper. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DAnimation::Animation::ChannelMapper::m_mappingIds
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13ChannelMapper12m_mappingIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_mappings.GET
  def _getM_mappings(self) -> QList[Qt3DAnimation.Animation.ChannelMapping]:
    """
    Reads Qt's data member 'QVector<Qt3DAnimation::Animation::ChannelMapping
    *> Qt3DAnimation::Animation::ChannelMapper::m_mappings' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::ChannelMapper. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector<ChannelMapping *>
    #      Qt3DAnimation::Animation::ChannelMapper::m_mappings
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13ChannelMapper10m_mappings',
    )
    return QList[Qt3DAnimation.Animation.ChannelMapping]._cuteInside(address, self)

  @m_isDirty.GET
  def _getM_isDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DAnimation::Animation::ChannelMapper::m_isDirty'.
    """
    #  reads the data member bool
    #      Qt3DAnimation::Animation::ChannelMapper::m_isDirty
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13ChannelMapper9m_isDirty',
    )

  def mappingIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'Qt3DCore::QNodeIdVector
    Qt3DAnimation::Animation::ChannelMapper::mappingIds() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapper.html

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  Qt3DCore::QNodeIdVector
    #      Qt3DAnimation::Animation::ChannelMapper::mappingIds() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13ChannelMapper10mappingIdsEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mappingIds.SET
  def _setM_mappingIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DAnimation::Animation::ChannelMapper::m_mappingIds'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_mappingIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DAnimation::Animation::ChannelMapper::m_mappingIds
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13ChannelMapper12m_mappingIds',
        self._valueOf(value),
    )

  @m_mappings.SET
  def _setM_mappings(
      self,
      value: QList[Qt3DAnimation.Animation.ChannelMapping],
  ) -> None:
    """
    Writes Qt's data member 'QVector<Qt3DAnimation::Animation::ChannelMapping
    *> Qt3DAnimation::Animation::ChannelMapper::m_mappings'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.ChannelMapping](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.ChannelMapping]):
      raise TypeException(
          'm_mappings', value, QList[Qt3DAnimation.Animation.ChannelMapping])
    #  writes the data member QVector<ChannelMapping *>
    #      Qt3DAnimation::Animation::ChannelMapper::m_mappings
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13ChannelMapper10m_mappings',
        self._valueOf(value),
    )

  @m_isDirty.SET
  def _setM_isDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DAnimation::Animation::ChannelMapper::m_isDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDirty', value, bool)
    #  writes the data member bool
    #      Qt3DAnimation::Animation::ChannelMapper::m_isDirty
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13ChannelMapper9m_isDirty',
        value,
    )

  @overload(QList[WAIT['Qt3DCore.QNodeId']])
  def setMappingIds(self, mappingIds: QList[Qt3DCore.QNodeId]) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ChannelMapper::setMappingIds(const
    Qt3DCore::QNodeIdVector &mappingIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapper.html

    Parameters
    ----------

    mappingIds : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DAnimation::Animation::ChannelMapper::setMappingIds(const
    #      Qt3DCore::QNodeIdVector &mappingIds)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13ChannelMapper13setMappingIdsER'
        'K5QListIN8Qt3DCore7QNodeIdEE',
        self._valueOf(mappingIds),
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
    'Qt3DAnimation::Animation::ChannelMapper::ChannelMapper()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapper.html
    """
    #  Qt3DAnimation::Animation::ChannelMapper::ChannelMapper()
    self._noteCreation(ChannelMapper, lambda: Rituals.call(
        'ritual_ZN13Qt3DAnimation9Animation13ChannelMapperC1Ev',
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
    Calls Qt's 'void Qt3DAnimation::Animation::ChannelMapper::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapper.html#cleanup
    """
    #  void Qt3DAnimation::Animation::ChannelMapper::cleanup()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13ChannelMapper7cleanupEv',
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
    Qt3DAnimation::Animation::ChannelMapper::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapper.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::ChannelMapper::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN13Qt3DAnimation9Animation13ChannelMapper16syncFromFrontEn'
        'dEPKN8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13Qt3DAnimation9Animation13ChannelMapper16syncFromF'
          'rontEndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  def updateMappings(self) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ChannelMapper::updateMappings() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channelmapper.html
    """
    #  void Qt3DAnimation::Animation::ChannelMapper::updateMappings() const
    self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13ChannelMapper14updateMappings'
        'Ev',
    )

  @staticmethod
  def mappings(*__, **_) -> Never:
    """
    Qt's 'QVector<ChannelMapping *>
    Qt3DAnimation::Animation::ChannelMapper::mappings() const': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.ChannelMapper.mappings' has no cute "
        "function yet. Qt's 'QVector<ChannelMapping *> "
        "Qt3DAnimation::Animation::ChannelMapper::mappings() const': gives "
        "a type Python has no way to take yet.")
