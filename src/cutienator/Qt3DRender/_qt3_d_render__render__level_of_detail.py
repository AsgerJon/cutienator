"""
Qt3DRender::Render::LevelOfDetail binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/levelofdetail_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::LevelOfDetail to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QVector3D

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class LevelOfDetail(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::LevelOfDetail: a plain Python
  object standing in front of one C++ Qt3DRender::Render::LevelOfDetail.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::LevelOfDetail is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::LevelOfDetail that has a ritual
  and that Python can call so far, 10 names in all: 'cleanup',
  'syncFromFrontEnd', 'camera', 'currentIndex', 'thresholdType',
  'thresholds', 'radius', 'center', 'hasBoundingVolumeOverride',
  'setCurrentIndex'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's Qt3DRender::Render::LevelOfDetail that Python can
  read are attributes, 5 in all: 'm_camera', 'm_currentIndex',
  'm_thresholdType', 'm_thresholds', 'm_volumeOverride'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::LevelOfDetail::~LevelOfDetail()': the
    destructor: Python never removes a C++ Qt3DRender::Render::LevelOfDetail.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::LevelOfDetail is created at the first use,
    not by 'Qt3DRender::Render::LevelOfDetail(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::LevelOfDetail.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::LevelOfDetail'

  #  A C++ Qt3DRender::Render::LevelOfDetail Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_LevelOfDetail'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::LevelOfDetail, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_camera = Field()
  m_currentIndex = Field()
  m_thresholdType = Field()
  m_thresholds = Field()
  m_volumeOverride = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_camera.GET
  def _getM_camera(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::LevelOfDetail::m_camera' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::LevelOfDetail. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::LevelOfDetail::m_camera
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13LevelOfDetail8m_camera',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_currentIndex.GET
  def _getM_currentIndex(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::LevelOfDetail::m_currentIndex'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::LevelOfDetail::m_currentIndex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13LevelOfDetail14m_currentIndex',
    )

  @m_thresholdType.GET
  def _getM_thresholdType(self) -> Qt3DRender.QLevelOfDetail.ThresholdType:
    """
    Reads Qt's data member 'Qt3DRender::QLevelOfDetail::ThresholdType
    Qt3DRender::Render::LevelOfDetail::m_thresholdType'.
    """
    #  reads the data member QLevelOfDetail::ThresholdType
    #      Qt3DRender::Render::LevelOfDetail::m_thresholdType
    return Qt3DRender.QLevelOfDetail.ThresholdType(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13LevelOfDetail15m_thresholdType',
    ))

  @m_thresholds.GET
  def _getM_thresholds(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal>
    Qt3DRender::Render::LevelOfDetail::m_thresholds' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::LevelOfDetail. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<qreal>
    #      Qt3DRender::Render::LevelOfDetail::m_thresholds
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13LevelOfDetail12m_thresholds',
    )
    return QList[float]._cuteInside(address, self)

  @m_volumeOverride.GET
  def _getM_volumeOverride(self) -> Qt3DRender.QLevelOfDetailBoundingSphere:
    """
    Reads Qt's data member 'Qt3DRender::QLevelOfDetailBoundingSphere
    Qt3DRender::Render::LevelOfDetail::m_volumeOverride' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::LevelOfDetail. It keeps this object alive while
    it is held.
    """
    #  reads the data member QLevelOfDetailBoundingSphere
    #      Qt3DRender::Render::LevelOfDetail::m_volumeOverride
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13LevelOfDetail16m_volumeOverride',
    )
    return Qt3DRender.QLevelOfDetailBoundingSphere._cuteInside(address, self)

  def camera(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId Qt3DRender::Render::LevelOfDetail::camera()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-levelofdetail.html#camera

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DRender::Render::LevelOfDetail::camera() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13LevelOfDetail6cameraEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def currentIndex(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::LevelOfDetail::currentIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-levelofdetail.html#currentIndex
    """
    #  int Qt3DRender::Render::LevelOfDetail::currentIndex() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13LevelOfDetail12currentIndexEv',
    )

  def thresholdType(self) -> Qt3DRender.QLevelOfDetail.ThresholdType:
    """
    Calls Qt's 'QLevelOfDetail::ThresholdType
    Qt3DRender::Render::LevelOfDetail::thresholdType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-levelofdetail.html#thresholdType

    Returns
    -------

    Qt3DRender.QLevelOfDetail.ThresholdType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QLevelOfDetail.ThresholdType(number)' gives.
    """
    #  QLevelOfDetail::ThresholdType
    #      Qt3DRender::Render::LevelOfDetail::thresholdType() const
    return Qt3DRender.QLevelOfDetail.ThresholdType(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13LevelOfDetail13thresholdTypeEv',
    ))

  def thresholds(self) -> QList[float]:
    """
    Calls Qt's 'QList<qreal> Qt3DRender::Render::LevelOfDetail::thresholds()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-levelofdetail.html#thresholds

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qreal> Qt3DRender::Render::LevelOfDetail::thresholds() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13LevelOfDetail10thresholdsEv',
    )
    return QList[float]._cuteOwning(address)

  def radius(self) -> float:
    """
    Calls Qt's 'float Qt3DRender::Render::LevelOfDetail::radius() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-levelofdetail.html#radius
    """
    #  float Qt3DRender::Render::LevelOfDetail::radius() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13LevelOfDetail6radiusEv',
    )

  def center(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D Qt3DRender::Render::LevelOfDetail::center() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-levelofdetail.html#center

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D Qt3DRender::Render::LevelOfDetail::center() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13LevelOfDetail6centerEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def hasBoundingVolumeOverride(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::LevelOfDetail::hasBoundingVolumeOverride() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-levelofdetail.html
    """
    #  bool Qt3DRender::Render::LevelOfDetail::hasBoundingVolumeOverride()
    #      const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13LevelOfDetail25hasBoundingVolumeOve'
        'rrideEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_camera.SET
  def _setM_camera(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::LevelOfDetail::m_camera'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_camera', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::LevelOfDetail::m_camera
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13LevelOfDetail8m_camera',
        self._valueOf(value),
    )

  @m_currentIndex.SET
  def _setM_currentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::LevelOfDetail::m_currentIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentIndex', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::LevelOfDetail::m_currentIndex
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13LevelOfDetail14m_currentIndex',
        value,
    )

  @m_thresholdType.SET
  def _setM_thresholdType(
      self,
      value: Qt3DRender.QLevelOfDetail.ThresholdType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QLevelOfDetail::ThresholdType
    Qt3DRender::Render::LevelOfDetail::m_thresholdType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QLevelOfDetail.ThresholdType):
      raise TypeException(
          'm_thresholdType', value, Qt3DRender.QLevelOfDetail.ThresholdType)
    #  writes the data member QLevelOfDetail::ThresholdType
    #      Qt3DRender::Render::LevelOfDetail::m_thresholdType
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13LevelOfDetail15m_thresholdType',
        value.value,
    )

  @m_thresholds.SET
  def _setM_thresholds(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal>
    Qt3DRender::Render::LevelOfDetail::m_thresholds'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('m_thresholds', value, QList[float])
    #  writes the data member QList<qreal>
    #      Qt3DRender::Render::LevelOfDetail::m_thresholds
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13LevelOfDetail12m_thresholds',
        self._valueOf(value),
    )

  @m_volumeOverride.SET
  def _setM_volumeOverride(
      self,
      value: Qt3DRender.QLevelOfDetailBoundingSphere,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QLevelOfDetailBoundingSphere
    Qt3DRender::Render::LevelOfDetail::m_volumeOverride'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QLevelOfDetailBoundingSphere):
      raise TypeException(
          'm_volumeOverride', value, Qt3DRender.QLevelOfDetailBoundingSphere)
    #  writes the data member QLevelOfDetailBoundingSphere
    #      Qt3DRender::Render::LevelOfDetail::m_volumeOverride
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13LevelOfDetail16m_volumeOverride',
        self._valueOf(value),
    )

  @overload(int)
  def setCurrentIndex(self, currentIndex: int) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::LevelOfDetail::setCurrentIndex(int
    currentIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-levelofdetail.html

    Parameters
    ----------

    currentIndex : int
      Passed on as it is.
    """
    #  void Qt3DRender::Render::LevelOfDetail::setCurrentIndex(int
    #      currentIndex)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render13LevelOfDetail15setCurrentIndexEi',
        currentIndex,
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
    'Qt3DRender::Render::LevelOfDetail::LevelOfDetail()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-levelofdetail.html#LevelOfDetail
    """
    #  Qt3DRender::Render::LevelOfDetail::LevelOfDetail()
    self._noteCreation(LevelOfDetail, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render13LevelOfDetailC1Ev',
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
    Calls Qt's 'void Qt3DRender::Render::LevelOfDetail::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-levelofdetail.html#cleanup
    """
    #  void Qt3DRender::Render::LevelOfDetail::cleanup()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render13LevelOfDetail7cleanupEv',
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
    Qt3DRender::Render::LevelOfDetail::syncFromFrontEnd(const Qt3DCore::QNode
    *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-levelofdetail.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::LevelOfDetail::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render13LevelOfDetail16syncFromFrontEndEPKN8'
        'Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render13LevelOfDetail16syncFromFrontEn'
          'dEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
