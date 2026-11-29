"""
Qt3DAnimation::Animation::BlendedClipAnimator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/blendedclipanimator_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::BlendedClipAnimator to be private: it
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


class BlendedClipAnimator(Qt3DAnimation.Animation.BackendNode):
  """
  The cute side of Qt's Qt3DAnimation::Animation::BlendedClipAnimator: a
  plain Python object standing in front of one C++
  Qt3DAnimation::Animation::BlendedClipAnimator.

  It is built on the cute 'Qt3DAnimation::Animation::BackendNode', as Qt's
  Qt3DAnimation::Animation::BlendedClipAnimator is built on Qt's
  Qt3DAnimation::Animation::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::BlendedClipAnimator that
  has a ritual and that Python can call so far, 26 names in all: 'cleanup',
  'syncFromFrontEnd', 'blendTreeRootId', 'mapperId', 'clockId', 'isRunning',
  'setNormalizedLocalTime', 'normalizedLocalTime', 'canRun',
  'setBlendTreeRootId', 'setMapperId', 'setClockId', 'setRunning',
  'setStartTime', 'setLoops', 'loops', 'currentLoop', 'setCurrentLoop',
  'animationClipMarkedDirty', 'nsSincePreviousFrame', 'setLastGlobalTimeNS',
  'lastLocalTime', 'setLastLocalTime', 'lastNormalizedLocalTime',
  'setLastNormalizedLocalTime', 'isSeeking'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::BlendedClipAnimator that Python can read are
  attributes, 11 in all: 'm_blendTreeRootId', 'm_mapperId', 'm_clockId',
  'm_running', 'm_lastGlobalTimeNS', 'm_lastLocalTime', 'm_currentLoop',
  'm_loops', 'm_normalizedLocalTime', 'm_lastNormalizedLocalTime',
  'm_mappingData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setMappingData(const
    QVector<MappingData> &mappingData)': names
    'QVector<Qt3DAnimation::Animation::MappingData>', which has no cute class
    yet.
  - Qt's 'QVector<MappingData>
    Qt3DAnimation::Animation::BlendedClipAnimator::mappingData() const':
    gives a type Python has no way to take yet.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::BlendedClipAnimator is created at the
    first use, not by 'Qt3DAnimation::Animation::BlendedClipAnimator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DAnimation::Animation::BlendedClipAnimator.
  - Each name of Qt's Qt3DAnimation::Animation::BlendedClipAnimator that has
    no cute function yet, 'mappingData', 'setMappingData', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::BlendedClipAnimator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::BlendedClipAnimator,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_blendTreeRootId = Field()
  m_mapperId = Field()
  m_clockId = Field()
  m_running = Field()
  m_lastGlobalTimeNS = Field()
  m_lastLocalTime = Field()
  m_currentLoop = Field()
  m_loops = Field()
  m_normalizedLocalTime = Field()
  m_lastNormalizedLocalTime = Field()
  m_mappingData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_blendTreeRootId.GET
  def _getM_blendTreeRootId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::BlendedClipAnimator::m_blendTreeRootId' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DAnimation::Animation::BlendedClipAnimator. It
    keeps this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_blendTreeRootId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19BlendedClipAnimator17m_blend'
        'TreeRootId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_mapperId.GET
  def _getM_mapperId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::BlendedClipAnimator::m_mapperId' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::Animation::BlendedClipAnimator. It keeps this
    object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_mapperId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19BlendedClipAnimator10m_mappe'
        'rId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_clockId.GET
  def _getM_clockId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::BlendedClipAnimator::m_clockId' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::Animation::BlendedClipAnimator. It keeps this
    object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_clockId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19BlendedClipAnimator9m_clockI'
        'd',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_running.GET
  def _getM_running(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DAnimation::Animation::BlendedClipAnimator::m_running'.
    """
    #  reads the data member bool
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_running
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19BlendedClipAnimator9m_runnin'
        'g',
    )

  @m_lastGlobalTimeNS.GET
  def _getM_lastGlobalTimeNS(self) -> int:
    """
    Reads Qt's data member 'qint64
    Qt3DAnimation::Animation::BlendedClipAnimator::m_lastGlobalTimeNS'.
    """
    #  reads the data member qint64
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_lastGlobalTimeNS
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19BlendedClipAnimator18m_lastG'
        'lobalTimeNS',
    )

  @m_lastLocalTime.GET
  def _getM_lastLocalTime(self) -> float:
    """
    Reads Qt's data member 'double
    Qt3DAnimation::Animation::BlendedClipAnimator::m_lastLocalTime'.
    """
    #  reads the data member double
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_lastLocalTime
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19BlendedClipAnimator15m_lastL'
        'ocalTime',
    )

  @m_currentLoop.GET
  def _getM_currentLoop(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::Animation::BlendedClipAnimator::m_currentLoop'.
    """
    #  reads the data member int
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_currentLoop
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19BlendedClipAnimator13m_curre'
        'ntLoop',
    )

  @m_loops.GET
  def _getM_loops(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::Animation::BlendedClipAnimator::m_loops'.
    """
    #  reads the data member int
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_loops
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19BlendedClipAnimator7m_loops',
    )

  @m_normalizedLocalTime.GET
  def _getM_normalizedLocalTime(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::Animation::BlendedClipAnimator::m_normalizedLocalTime'.
    """
    #  reads the data member float
    #      Qt3DAnimation::Animation::BlendedClipAnimator::
    #      m_normalizedLocalTime
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19BlendedClipAnimator21m_norma'
        'lizedLocalTime',
    )

  @m_lastNormalizedLocalTime.GET
  def _getM_lastNormalizedLocalTime(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::Animation::BlendedClipAnimator::m_lastNormalizedLocalTime'.
    """
    #  reads the data member float
    #      Qt3DAnimation::Animation::BlendedClipAnimator::
    #      m_lastNormalizedLocalTime
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19BlendedClipAnimator25m_lastN'
        'ormalizedLocalTime',
    )

  @m_mappingData.GET
  def _getM_mappingData(self) -> QList[Qt3DAnimation.Animation.MappingData]:
    """
    Reads Qt's data member 'QVector<Qt3DAnimation::Animation::MappingData>
    Qt3DAnimation::Animation::BlendedClipAnimator::m_mappingData' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::Animation::BlendedClipAnimator. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVector<MappingData>
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_mappingData
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19BlendedClipAnimator13m_mappi'
        'ngData',
    )
    return QList[Qt3DAnimation.Animation.MappingData]._cuteInside(address, self)

  def blendTreeRootId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::BlendedClipAnimator::blendTreeRootId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::BlendedClipAnimator::blendTreeRootId()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19BlendedClipAnimator15blendTre'
        'eRootIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def mapperId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::BlendedClipAnimator::mapperId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::BlendedClipAnimator::mapperId() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19BlendedClipAnimator8mapperIdE'
        'v',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def clockId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::BlendedClipAnimator::clockId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::BlendedClipAnimator::clockId() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19BlendedClipAnimator7clockIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DAnimation::Animation::BlendedClipAnimator::isRunning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html
    """
    #  bool Qt3DAnimation::Animation::BlendedClipAnimator::isRunning() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19BlendedClipAnimator9isRunning'
        'Ev',
    )

  def normalizedLocalTime(self) -> float:
    """
    Calls Qt's 'float
    Qt3DAnimation::Animation::BlendedClipAnimator::normalizedLocalTime()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html
    """
    #  float Qt3DAnimation::Animation::BlendedClipAnimator::
    #      normalizedLocalTime() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19BlendedClipAnimator19normaliz'
        'edLocalTimeEv',
    )

  def canRun(self) -> bool:
    """
    Calls Qt's 'bool Qt3DAnimation::Animation::BlendedClipAnimator::canRun()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html
    """
    #  bool Qt3DAnimation::Animation::BlendedClipAnimator::canRun() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19BlendedClipAnimator6canRunEv',
    )

  def loops(self) -> int:
    """
    Calls Qt's 'int Qt3DAnimation::Animation::BlendedClipAnimator::loops()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html
    """
    #  int Qt3DAnimation::Animation::BlendedClipAnimator::loops() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19BlendedClipAnimator5loopsEv',
    )

  def currentLoop(self) -> int:
    """
    Calls Qt's 'int
    Qt3DAnimation::Animation::BlendedClipAnimator::currentLoop() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html
    """
    #  int Qt3DAnimation::Animation::BlendedClipAnimator::currentLoop() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19BlendedClipAnimator11currentL'
        'oopEv',
    )

  def lastLocalTime(self) -> float:
    """
    Calls Qt's 'double
    Qt3DAnimation::Animation::BlendedClipAnimator::lastLocalTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html
    """
    #  double Qt3DAnimation::Animation::BlendedClipAnimator::lastLocalTime()
    #      const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19BlendedClipAnimator13lastLoca'
        'lTimeEv',
    )

  def isSeeking(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DAnimation::Animation::BlendedClipAnimator::isSeeking() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html
    """
    #  bool Qt3DAnimation::Animation::BlendedClipAnimator::isSeeking() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19BlendedClipAnimator9isSeeking'
        'Ev',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_blendTreeRootId.SET
  def _setM_blendTreeRootId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::BlendedClipAnimator::m_blendTreeRootId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_blendTreeRootId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_blendTreeRootId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19BlendedClipAnimator17m_blend'
        'TreeRootId',
        self._valueOf(value),
    )

  @m_mapperId.SET
  def _setM_mapperId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::BlendedClipAnimator::m_mapperId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_mapperId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_mapperId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19BlendedClipAnimator10m_mappe'
        'rId',
        self._valueOf(value),
    )

  @m_clockId.SET
  def _setM_clockId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::BlendedClipAnimator::m_clockId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_clockId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_clockId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19BlendedClipAnimator9m_clockI'
        'd',
        self._valueOf(value),
    )

  @m_running.SET
  def _setM_running(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DAnimation::Animation::BlendedClipAnimator::m_running'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_running', value, bool)
    #  writes the data member bool
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_running
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19BlendedClipAnimator9m_runnin'
        'g',
        value,
    )

  @m_lastGlobalTimeNS.SET
  def _setM_lastGlobalTimeNS(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    Qt3DAnimation::Animation::BlendedClipAnimator::m_lastGlobalTimeNS'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastGlobalTimeNS', value, int)
    #  writes the data member qint64
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_lastGlobalTimeNS
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19BlendedClipAnimator18m_lastG'
        'lobalTimeNS',
        value,
    )

  @m_lastLocalTime.SET
  def _setM_lastLocalTime(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    Qt3DAnimation::Animation::BlendedClipAnimator::m_lastLocalTime'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lastLocalTime', value, int, float)
    #  writes the data member double
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_lastLocalTime
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19BlendedClipAnimator15m_lastL'
        'ocalTime',
        value,
    )

  @m_currentLoop.SET
  def _setM_currentLoop(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::BlendedClipAnimator::m_currentLoop'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentLoop', value, int)
    #  writes the data member int
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_currentLoop
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19BlendedClipAnimator13m_curre'
        'ntLoop',
        value,
    )

  @m_loops.SET
  def _setM_loops(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::BlendedClipAnimator::m_loops'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_loops', value, int)
    #  writes the data member int
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_loops
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19BlendedClipAnimator7m_loops',
        value,
    )

  @m_normalizedLocalTime.SET
  def _setM_normalizedLocalTime(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::Animation::BlendedClipAnimator::m_normalizedLocalTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_normalizedLocalTime', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::Animation::BlendedClipAnimator::
    #      m_normalizedLocalTime
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19BlendedClipAnimator21m_norma'
        'lizedLocalTime',
        value,
    )

  @m_lastNormalizedLocalTime.SET
  def _setM_lastNormalizedLocalTime(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::Animation::BlendedClipAnimator::m_lastNormalizedLocalTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lastNormalizedLocalTime', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::Animation::BlendedClipAnimator::
    #      m_lastNormalizedLocalTime
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19BlendedClipAnimator25m_lastN'
        'ormalizedLocalTime',
        value,
    )

  @m_mappingData.SET
  def _setM_mappingData(
      self,
      value: QList[Qt3DAnimation.Animation.MappingData],
  ) -> None:
    """
    Writes Qt's data member 'QVector<Qt3DAnimation::Animation::MappingData>
    Qt3DAnimation::Animation::BlendedClipAnimator::m_mappingData'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.MappingData](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.MappingData]):
      raise TypeException(
          'm_mappingData', value, QList[Qt3DAnimation.Animation.MappingData])
    #  writes the data member QVector<MappingData>
    #      Qt3DAnimation::Animation::BlendedClipAnimator::m_mappingData
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19BlendedClipAnimator13m_mappi'
        'ngData',
        self._valueOf(value),
    )

  @overload(float)
  @overload(float, bool)
  def setNormalizedLocalTime(
      self,
      normalizedTime: float,
      allowMarkDirty: bool = True,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setNormalizedLocalTime(
    float normalizedTime, bool allowMarkDirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    normalizedTime : float
      Passed on as it is.

    allowMarkDirty : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::
    #      setNormalizedLocalTime(float normalizedTime, bool allowMarkDirty)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator22setNormal'
        'izedLocalTimeEfb',
        normalizedTime, allowMarkDirty,
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def setBlendTreeRootId(self, blendTreeRootId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setBlendTreeRootId(
    Qt3DCore::QNodeId blendTreeRootId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    blendTreeRootId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void
    #      Qt3DAnimation::Animation::BlendedClipAnimator::setBlendTreeRootId(
    #      Qt3DCore::QNodeId blendTreeRootId)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator18setBlendT'
        'reeRootIdEN8Qt3DCore7QNodeIdE',
        self._valueOf(blendTreeRootId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def setMapperId(self, mapperId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setMapperId(Qt3DCore::
    QNodeId mapperId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    mapperId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::setMapperId(
    #      Qt3DCore::QNodeId mapperId)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator11setMapper'
        'IdEN8Qt3DCore7QNodeIdE',
        self._valueOf(mapperId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def setClockId(self, clockId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setClockId(Qt3DCore::
    QNodeId clockId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    clockId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::setClockId(
    #      Qt3DCore::QNodeId clockId)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator10setClockI'
        'dEN8Qt3DCore7QNodeIdE',
        self._valueOf(clockId),
    )

  @overload(bool)
  def setRunning(self, running: bool) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setRunning(bool running)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    running : bool
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::setRunning(bool
    #      running)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator10setRunnin'
        'gEb',
        running,
    )

  @overload(int)
  def setStartTime(self, globalTime: int) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setStartTime(qint64
    globalTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    globalTime : int
      Passed on as it is.
    """
    #  void
    #      Qt3DAnimation::Animation::BlendedClipAnimator::setStartTime(qint64
    #      globalTime)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator12setStartT'
        'imeEx',
        globalTime,
    )

  @overload(int)
  def setLoops(self, loops: int) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setLoops(int loops)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    loops : int
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::setLoops(int
    #      loops)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator8setLoopsEi',
        loops,
    )

  @overload(int)
  def setCurrentLoop(self, currentLoop: int) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setCurrentLoop(int
    currentLoop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    currentLoop : int
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::setCurrentLoop(int
    #      currentLoop)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator14setCurren'
        'tLoopEi',
        currentLoop,
    )

  @overload(int)
  def setLastGlobalTimeNS(self, lastGlobalTimeNS: int) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setLastGlobalTimeNS(const
    qint64 &lastGlobalTimeNS)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    lastGlobalTimeNS : int
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::
    #      setLastGlobalTimeNS(const qint64 &lastGlobalTimeNS)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator19setLastGl'
        'obalTimeNSERKx',
        lastGlobalTimeNS,
    )

  @overload(float)
  def setLastLocalTime(self, lastLocalTime: float) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setLastLocalTime(double
    lastLocalTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    lastLocalTime : float
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::setLastLocalTime(
    #      double lastLocalTime)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator16setLastLo'
        'calTimeEd',
        lastLocalTime,
    )

  @overload(float)
  def setLastNormalizedLocalTime(self, normalizedTime: float) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::BlendedClipAnimator::
    setLastNormalizedLocalTime(float normalizedTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    normalizedTime : float
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::
    #      setLastNormalizedLocalTime(float normalizedTime)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator26setLastNo'
        'rmalizedLocalTimeEf',
        normalizedTime,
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
    'Qt3DAnimation::Animation::BlendedClipAnimator::BlendedClipAnimator()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html
    """
    #  Qt3DAnimation::Animation::BlendedClipAnimator::BlendedClipAnimator()
    self._noteCreation(BlendedClipAnimator, lambda: Rituals.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimatorC1Ev',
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
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::cleanup()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator7cleanupEv',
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
    Qt3DAnimation::Animation::BlendedClipAnimator::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::syncFromFrontEnd(
    #      const Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator16syncFromF'
        'rontEndEPKN8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13Qt3DAnimation9Animation19BlendedClipAnimator16syn'
          'cFromFrontEndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  def animationClipMarkedDirty(self) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::animationClipMarkedDirty(
    )'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html
    """
    #  void Qt3DAnimation::Animation::BlendedClipAnimator::
    #      animationClipMarkedDirty()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator24animation'
        'ClipMarkedDirtyEv',
    )

  @overload(int)
  def nsSincePreviousFrame(self, currentGlobalTimeNS: int) -> int:
    """
    Calls Qt's 'qint64
    Qt3DAnimation::Animation::BlendedClipAnimator::nsSincePreviousFrame(
    qint64 currentGlobalTimeNS)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html

    Parameters
    ----------

    currentGlobalTimeNS : int
      Passed on as it is.
    """
    #  qint64 Qt3DAnimation::Animation::BlendedClipAnimator::
    #      nsSincePreviousFrame(qint64 currentGlobalTimeNS)
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator20nsSincePr'
        'eviousFrameEx',
        currentGlobalTimeNS,
    )

  def lastNormalizedLocalTime(self) -> float:
    """
    Calls Qt's 'float
    Qt3DAnimation::Animation::BlendedClipAnimator::lastNormalizedLocalTime(
    )'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-blendedclipanimator.html
    """
    #  float Qt3DAnimation::Animation::BlendedClipAnimator::
    #      lastNormalizedLocalTime()
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19BlendedClipAnimator23lastNorma'
        'lizedLocalTimeEv',
    )

  @staticmethod
  def mappingData(*__, **_) -> Never:
    """
    Qt's 'QVector<MappingData>
    Qt3DAnimation::Animation::BlendedClipAnimator::mappingData() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.BlendedClipAnimator.mappingData' has no "
        "cute function yet. Qt's 'QVector<MappingData> "
        "Qt3DAnimation::Animation::BlendedClipAnimator::mappingData() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def setMappingData(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DAnimation::Animation::BlendedClipAnimator::setMappingData(const
    QVector<MappingData> &mappingData)': names
    'QVector<Qt3DAnimation::Animation::MappingData>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.BlendedClipAnimator.setMappingData' has "
        "no cute function yet. Qt's 'void "
        "Qt3DAnimation::Animation::BlendedClipAnimator::setMappingData(const"
        " QVector<MappingData> &mappingData)': names "
        "'QVector<Qt3DAnimation::Animation::MappingData>', which has no "
        "cute class yet.")
