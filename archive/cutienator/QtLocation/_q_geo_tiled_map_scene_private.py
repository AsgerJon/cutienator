"""
QGeoTiledMapScenePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeotiledmapscene_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoTiledMapScenePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtQuick import QSGImageNode
  from . import QGeoTileSpec, QGeoTileTexture, QGeoTiledMapScene
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoTileSpec = WAIT['QGeoTileSpec']
  QGeoTileTexture = WAIT['QGeoTileTexture']
  QSGImageNode = WAIT['QSGImageNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoTiledMapScenePrivate(QObjectPrivate):
  """
  The cute side of Qt's QGeoTiledMapScenePrivate: a plain Python object
  standing in front of one C++ QGeoTiledMapScenePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QGeoTiledMapScenePrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGeoTiledMapScenePrivate that has a ritual and that
  Python can call so far, 8 names in all: 'q_func', 'addTile',
  'setVisibleTiles', 'removeTiles', 'buildGeometry', 'updateTileBounds',
  'setupCamera', 'isTiltedOrRotated'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QGeoTiledMapScenePrivate that
  Python can read are attributes, 20 in all: 'm_screenSize', 'm_tileSize',
  'm_cameraData', 'm_visibleArea', 'm_visibleTiles', 'm_cameraUp',
  'm_cameraEye', 'm_cameraCenter', 'm_projectionMatrix', 'm_scaleFactor',
  'm_intZoomLevel', 'm_sideLength', 'm_updatedTextures', 'm_minTileX',
  'm_minTileY', 'm_maxTileX', 'm_maxTileY', 'm_tileXWrapsBelow',
  'm_linearScaling', 'm_dropTextures'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGeoTiledMapScene *QGeoTiledMapScenePrivate::q_func() const':
    takes in Python what 'QGeoTiledMapScene
    *QGeoTiledMapScenePrivate::q_func()' takes.
  - Qt's 'QGeoTiledMapScenePrivate::~QGeoTiledMapScenePrivate()': the
    destructor: Python never removes a C++ QGeoTiledMapScenePrivate.

  What to expect
  --------------

  - The C++ QGeoTiledMapScenePrivate is created at the first use, not by
    'QGeoTiledMapScenePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoTiledMapScenePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoTiledMapScenePrivate'

  #  A C++ QGeoTiledMapScenePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoTiledMapScenePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoTiledMapScenePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_screenSize = Field()
  m_tileSize = Field()
  m_cameraData = Field()
  m_visibleArea = Field()
  m_visibleTiles = Field()
  m_cameraUp = Field()
  m_cameraEye = Field()
  m_cameraCenter = Field()
  m_projectionMatrix = Field()
  m_scaleFactor = Field()
  m_intZoomLevel = Field()
  m_sideLength = Field()
  m_updatedTextures = Field()
  m_minTileX = Field()
  m_minTileY = Field()
  m_maxTileX = Field()
  m_maxTileY = Field()
  m_tileXWrapsBelow = Field()
  m_linearScaling = Field()
  m_dropTextures = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_screenSize.GET
  def _getM_screenSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QGeoTiledMapScenePrivate::m_screenSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoTiledMapScenePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QGeoTiledMapScenePrivate::m_screenSize
    address = self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate12m_screenSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_tileSize.GET
  def _getM_tileSize(self) -> int:
    """
    Reads Qt's data member 'int QGeoTiledMapScenePrivate::m_tileSize'.
    """
    #  reads the data member int QGeoTiledMapScenePrivate::m_tileSize
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate10m_tileSize',
    )

  @m_cameraData.GET
  def _getM_cameraData(self) -> QGeoCameraData:
    """
    Reads Qt's data member 'QGeoCameraData
    QGeoTiledMapScenePrivate::m_cameraData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoTiledMapScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QGeoCameraData
    #      QGeoTiledMapScenePrivate::m_cameraData
    address = self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate12m_cameraData',
    )
    from . import QGeoCameraData
    return QGeoCameraData._cuteInside(address, self)

  @m_visibleArea.GET
  def _getM_visibleArea(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGeoTiledMapScenePrivate::m_visibleArea'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoTiledMapScenePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QGeoTiledMapScenePrivate::m_visibleArea
    address = self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate13m_visibleArea',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_visibleTiles.GET
  def _getM_visibleTiles(self) -> QSet[QGeoTileSpec]:
    """
    Reads Qt's data member 'QSet<QGeoTileSpec>
    QGeoTiledMapScenePrivate::m_visibleTiles' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoTiledMapScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QGeoTileSpec>
    #      QGeoTiledMapScenePrivate::m_visibleTiles
    address = self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate14m_visibleTiles',
    )
    from . import QGeoTileSpec
    return QSet[QGeoTileSpec]._cuteInside(address, self)

  @m_cameraUp.GET
  def _getM_cameraUp(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoTiledMapScenePrivate::m_cameraUp' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGeoTiledMapScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoTiledMapScenePrivate::m_cameraUp
    address = self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate10m_cameraUp',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_cameraEye.GET
  def _getM_cameraEye(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoTiledMapScenePrivate::m_cameraEye' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGeoTiledMapScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoTiledMapScenePrivate::m_cameraEye
    address = self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate11m_cameraEye',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_cameraCenter.GET
  def _getM_cameraCenter(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoTiledMapScenePrivate::m_cameraCenter' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoTiledMapScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoTiledMapScenePrivate::m_cameraCenter
    address = self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate14m_cameraCenter',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_projectionMatrix.GET
  def _getM_projectionMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    QGeoTiledMapScenePrivate::m_projectionMatrix' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoTiledMapScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      QGeoTiledMapScenePrivate::m_projectionMatrix
    address = self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate18m_projectionMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_scaleFactor.GET
  def _getM_scaleFactor(self) -> float:
    """
    Reads Qt's data member 'double QGeoTiledMapScenePrivate::m_scaleFactor'.
    """
    #  reads the data member double QGeoTiledMapScenePrivate::m_scaleFactor
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate13m_scaleFactor',
    )

  @m_intZoomLevel.GET
  def _getM_intZoomLevel(self) -> int:
    """
    Reads Qt's data member 'int QGeoTiledMapScenePrivate::m_intZoomLevel'.
    """
    #  reads the data member int QGeoTiledMapScenePrivate::m_intZoomLevel
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate14m_intZoomLevel',
    )

  @m_sideLength.GET
  def _getM_sideLength(self) -> int:
    """
    Reads Qt's data member 'int QGeoTiledMapScenePrivate::m_sideLength'.
    """
    #  reads the data member int QGeoTiledMapScenePrivate::m_sideLength
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate12m_sideLength',
    )

  @m_updatedTextures.GET
  def _getM_updatedTextures(self) -> QList[QGeoTileSpec]:
    """
    Reads Qt's data member 'QList<QGeoTileSpec>
    QGeoTiledMapScenePrivate::m_updatedTextures' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoTiledMapScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGeoTileSpec>
    #      QGeoTiledMapScenePrivate::m_updatedTextures
    address = self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate17m_updatedTextures',
    )
    from . import QGeoTileSpec
    return QList[QGeoTileSpec]._cuteInside(address, self)

  @m_minTileX.GET
  def _getM_minTileX(self) -> int:
    """
    Reads Qt's data member 'int QGeoTiledMapScenePrivate::m_minTileX'.
    """
    #  reads the data member int QGeoTiledMapScenePrivate::m_minTileX
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate10m_minTileX',
    )

  @m_minTileY.GET
  def _getM_minTileY(self) -> int:
    """
    Reads Qt's data member 'int QGeoTiledMapScenePrivate::m_minTileY'.
    """
    #  reads the data member int QGeoTiledMapScenePrivate::m_minTileY
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate10m_minTileY',
    )

  @m_maxTileX.GET
  def _getM_maxTileX(self) -> int:
    """
    Reads Qt's data member 'int QGeoTiledMapScenePrivate::m_maxTileX'.
    """
    #  reads the data member int QGeoTiledMapScenePrivate::m_maxTileX
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate10m_maxTileX',
    )

  @m_maxTileY.GET
  def _getM_maxTileY(self) -> int:
    """
    Reads Qt's data member 'int QGeoTiledMapScenePrivate::m_maxTileY'.
    """
    #  reads the data member int QGeoTiledMapScenePrivate::m_maxTileY
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate10m_maxTileY',
    )

  @m_tileXWrapsBelow.GET
  def _getM_tileXWrapsBelow(self) -> int:
    """
    Reads Qt's data member 'int QGeoTiledMapScenePrivate::m_tileXWrapsBelow'.
    """
    #  reads the data member int QGeoTiledMapScenePrivate::m_tileXWrapsBelow
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate17m_tileXWrapsBelow',
    )

  @m_linearScaling.GET
  def _getM_linearScaling(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoTiledMapScenePrivate::m_linearScaling'.
    """
    #  reads the data member bool QGeoTiledMapScenePrivate::m_linearScaling
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate15m_linearScaling',
    )

  @m_dropTextures.GET
  def _getM_dropTextures(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoTiledMapScenePrivate::m_dropTextures'.
    """
    #  reads the data member bool QGeoTiledMapScenePrivate::m_dropTextures
    return self.uglySide.call(
        'ritual_get_24QGeoTiledMapScenePrivate14m_dropTextures',
    )

  def isTiltedOrRotated(self) -> bool:
    """
    Calls Qt's 'bool QGeoTiledMapScenePrivate::isTiltedOrRotated() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapsceneprivate.html#isTiltedOrRotated
    """
    #  bool QGeoTiledMapScenePrivate::isTiltedOrRotated() const
    return self.uglySide.call(
        'ritual_ZNK24QGeoTiledMapScenePrivate17isTiltedOrRotatedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_screenSize.SET
  def _setM_screenSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QGeoTiledMapScenePrivate::m_screenSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_screenSize', value, QSize)
    #  writes the data member QSize QGeoTiledMapScenePrivate::m_screenSize
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate12m_screenSize',
        self._valueOf(value),
    )

  @m_tileSize.SET
  def _setM_tileSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoTiledMapScenePrivate::m_tileSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tileSize', value, int)
    #  writes the data member int QGeoTiledMapScenePrivate::m_tileSize
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate10m_tileSize', value,
    )

  @m_cameraData.SET
  def _setM_cameraData(self, value: QGeoCameraData) -> None:
    """
    Writes Qt's data member 'QGeoCameraData
    QGeoTiledMapScenePrivate::m_cameraData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGeoCameraData
    if not isinstance(value, QGeoCameraData):
      raise TypeException('m_cameraData', value, QGeoCameraData)
    #  writes the data member QGeoCameraData
    #      QGeoTiledMapScenePrivate::m_cameraData
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate12m_cameraData',
        self._valueOf(value),
    )

  @m_visibleArea.SET
  def _setM_visibleArea(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGeoTiledMapScenePrivate::m_visibleArea'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_visibleArea', value, QRectF)
    #  writes the data member QRectF QGeoTiledMapScenePrivate::m_visibleArea
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate13m_visibleArea',
        self._valueOf(value),
    )

  @m_visibleTiles.SET
  def _setM_visibleTiles(self, value: QSet[QGeoTileSpec]) -> None:
    """
    Writes Qt's data member 'QSet<QGeoTileSpec>
    QGeoTiledMapScenePrivate::m_visibleTiles'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGeoTileSpec
    if isinstance(value, (list, tuple)):
      value = QSet[QGeoTileSpec](value)
    if not isinstance(value, QSet[QGeoTileSpec]):
      raise TypeException('m_visibleTiles', value, QSet[QGeoTileSpec])
    #  writes the data member QSet<QGeoTileSpec>
    #      QGeoTiledMapScenePrivate::m_visibleTiles
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate14m_visibleTiles',
        self._valueOf(value),
    )

  @m_cameraUp.SET
  def _setM_cameraUp(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoTiledMapScenePrivate::m_cameraUp'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_cameraUp', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoTiledMapScenePrivate::m_cameraUp
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate10m_cameraUp',
        self._valueOf(value),
    )

  @m_cameraEye.SET
  def _setM_cameraEye(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoTiledMapScenePrivate::m_cameraEye'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_cameraEye', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoTiledMapScenePrivate::m_cameraEye
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate11m_cameraEye',
        self._valueOf(value),
    )

  @m_cameraCenter.SET
  def _setM_cameraCenter(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoTiledMapScenePrivate::m_cameraCenter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_cameraCenter', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoTiledMapScenePrivate::m_cameraCenter
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate14m_cameraCenter',
        self._valueOf(value),
    )

  @m_projectionMatrix.SET
  def _setM_projectionMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QGeoTiledMapScenePrivate::m_projectionMatrix'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_projectionMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      QGeoTiledMapScenePrivate::m_projectionMatrix
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate18m_projectionMatrix',
        self._valueOf(value),
    )

  @m_scaleFactor.SET
  def _setM_scaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGeoTiledMapScenePrivate::m_scaleFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleFactor', value, int, float)
    #  writes the data member double QGeoTiledMapScenePrivate::m_scaleFactor
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate13m_scaleFactor', value,
    )

  @m_intZoomLevel.SET
  def _setM_intZoomLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoTiledMapScenePrivate::m_intZoomLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_intZoomLevel', value, int)
    #  writes the data member int QGeoTiledMapScenePrivate::m_intZoomLevel
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate14m_intZoomLevel', value,
    )

  @m_sideLength.SET
  def _setM_sideLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoTiledMapScenePrivate::m_sideLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sideLength', value, int)
    #  writes the data member int QGeoTiledMapScenePrivate::m_sideLength
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate12m_sideLength', value,
    )

  @m_updatedTextures.SET
  def _setM_updatedTextures(self, value: QList[QGeoTileSpec]) -> None:
    """
    Writes Qt's data member 'QList<QGeoTileSpec>
    QGeoTiledMapScenePrivate::m_updatedTextures'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGeoTileSpec
    if isinstance(value, (list, tuple)):
      value = QList[QGeoTileSpec](value)
    if not isinstance(value, QList[QGeoTileSpec]):
      raise TypeException('m_updatedTextures', value, QList[QGeoTileSpec])
    #  writes the data member QList<QGeoTileSpec>
    #      QGeoTiledMapScenePrivate::m_updatedTextures
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate17m_updatedTextures',
        self._valueOf(value),
    )

  @m_minTileX.SET
  def _setM_minTileX(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoTiledMapScenePrivate::m_minTileX'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minTileX', value, int)
    #  writes the data member int QGeoTiledMapScenePrivate::m_minTileX
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate10m_minTileX', value,
    )

  @m_minTileY.SET
  def _setM_minTileY(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoTiledMapScenePrivate::m_minTileY'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minTileY', value, int)
    #  writes the data member int QGeoTiledMapScenePrivate::m_minTileY
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate10m_minTileY', value,
    )

  @m_maxTileX.SET
  def _setM_maxTileX(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoTiledMapScenePrivate::m_maxTileX'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTileX', value, int)
    #  writes the data member int QGeoTiledMapScenePrivate::m_maxTileX
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate10m_maxTileX', value,
    )

  @m_maxTileY.SET
  def _setM_maxTileY(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoTiledMapScenePrivate::m_maxTileY'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTileY', value, int)
    #  writes the data member int QGeoTiledMapScenePrivate::m_maxTileY
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate10m_maxTileY', value,
    )

  @m_tileXWrapsBelow.SET
  def _setM_tileXWrapsBelow(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGeoTiledMapScenePrivate::m_tileXWrapsBelow'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tileXWrapsBelow', value, int)
    #  writes the data member int QGeoTiledMapScenePrivate::m_tileXWrapsBelow
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate17m_tileXWrapsBelow', value,
    )

  @m_linearScaling.SET
  def _setM_linearScaling(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoTiledMapScenePrivate::m_linearScaling'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_linearScaling', value, bool)
    #  writes the data member bool QGeoTiledMapScenePrivate::m_linearScaling
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate15m_linearScaling', value,
    )

  @m_dropTextures.SET
  def _setM_dropTextures(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoTiledMapScenePrivate::m_dropTextures'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dropTextures', value, bool)
    #  writes the data member bool QGeoTiledMapScenePrivate::m_dropTextures
    self.uglySide.call(
        'ritual_set_24QGeoTiledMapScenePrivate14m_dropTextures', value,
    )

  @overload(QSet[QGeoTileSpec])
  def setVisibleTiles(self, visibleTiles: QSet[QGeoTileSpec]) -> None:
    """
    Calls Qt's 'void QGeoTiledMapScenePrivate::setVisibleTiles(const
    QSet<QGeoTileSpec> &visibleTiles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapsceneprivate.html#setVisibleTiles

    Parameters
    ----------

    visibleTiles : QSet[QGeoTileSpec]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QGeoTiledMapScenePrivate::setVisibleTiles(const
    #      QSet<QGeoTileSpec> &visibleTiles)
    self.uglySide.call(
        'ritual_ZN24QGeoTiledMapScenePrivate15setVisibleTilesERK4QSetI12QGe'
        'oTileSpecE',
        self._valueOf(visibleTiles),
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
    'QGeoTiledMapScenePrivate::QGeoTiledMapScenePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapsceneprivate.html
    """
    #  QGeoTiledMapScenePrivate::QGeoTiledMapScenePrivate()
    self._noteCreation(QGeoTiledMapScenePrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN24QGeoTiledMapScenePrivateC1Ev',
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

  def q_func(self) -> Optional[QGeoTiledMapScene]:
    """
    Calls Qt's 'QGeoTiledMapScene *QGeoTiledMapScenePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapsceneprivate.html#q_func

    Returns
    -------

    Optional[QGeoTiledMapScene]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoTiledMapScene *QGeoTiledMapScenePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QGeoTiledMapScenePrivate6q_funcEv',
    )
    from . import QGeoTiledMapScene
    return QGeoTiledMapScene._cuteAt(address)

  @overload(QGeoTileSpec, QGeoTileTexture)
  @overload(QGeoTileSpec, NoneType)
  def addTile(
      self,
      spec: QGeoTileSpec,
      texture: Optional[QGeoTileTexture],
  ) -> None:
    """
    Calls Qt's 'void QGeoTiledMapScenePrivate::addTile(const QGeoTileSpec
    &spec, QSharedPointer<QGeoTileTexture> texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapsceneprivate.html#addTile

    Parameters
    ----------

    spec : QGeoTileSpec
      Passed on as a value: Qt reads the C++ QGeoTileSpec, which stays
      Python's own.

    texture : Optional[QGeoTileTexture]
      Passed on as a QSharedPointer<QGeoTileTexture> Qt shares the object by:
      the one the object holds, or, for an object Python owned alone, a first
      one, which takes the object over. None is passed on as no object.
    """
    #  void QGeoTiledMapScenePrivate::addTile(const QGeoTileSpec &spec,
    #      QSharedPointer<QGeoTileTexture> texture)
    self.uglySide.call(
        'ritual_ZN24QGeoTiledMapScenePrivate7addTileERK12QGeoTileSpec14QSha'
        'redPointerI15QGeoTileTextureE',
        self._valueOf(spec), self._sharedOf(texture, 'QtLocation',
        'QGeoTiledMapScenePrivate__qsp_QGeoTileTexture'),
    )

  @overload(QSet[QGeoTileSpec])
  def removeTiles(self, oldTiles: QSet[QGeoTileSpec]) -> None:
    """
    Calls Qt's 'void QGeoTiledMapScenePrivate::removeTiles(const
    QSet<QGeoTileSpec> &oldTiles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapsceneprivate.html#removeTiles

    Parameters
    ----------

    oldTiles : QSet[QGeoTileSpec]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QGeoTiledMapScenePrivate::removeTiles(const QSet<QGeoTileSpec>
    #      &oldTiles)
    self.uglySide.call(
        'ritual_ZN24QGeoTiledMapScenePrivate11removeTilesERK4QSetI12QGeoTil'
        'eSpecE',
        self._valueOf(oldTiles),
    )

  @overload(QGeoTileSpec, QSGImageNode, bool)
  @overload(QGeoTileSpec, NoneType, bool)
  def buildGeometry(
      self,
      spec: QGeoTileSpec,
      imageNode: Optional[QSGImageNode],
      overzooming: bool,
  ) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool QGeoTiledMapScenePrivate::buildGeometry(const
    QGeoTileSpec &spec, QSGImageNode *imageNode, bool &overzooming)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapsceneprivate.html#buildGeometry

    Parameters
    ----------

    spec : QGeoTileSpec
      Passed on as a value: Qt reads the C++ QGeoTileSpec, which stays
      Python's own.

    imageNode : Optional[QSGImageNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    overzooming : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'overzooming'.
    """
    #  bool QGeoTiledMapScenePrivate::buildGeometry(const QGeoTileSpec &spec,
    #      QSGImageNode *imageNode, bool &overzooming)
    overzooming = ctypes.c_bool(overzooming)
    given = self.uglySide.call(
        'ritual_ZN24QGeoTiledMapScenePrivate13buildGeometryERK12QGeoTileSpe'
        'cP12QSGImageNodeRb',
        self._valueOf(spec), self._addressOf(imageNode),
        ctypes.addressof(overzooming),
    )
    return given, overzooming.value

  @overload(QSet[QGeoTileSpec])
  def updateTileBounds(self, tiles: QSet[QGeoTileSpec]) -> None:
    """
    Calls Qt's 'void QGeoTiledMapScenePrivate::updateTileBounds(const
    QSet<QGeoTileSpec> &tiles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapsceneprivate.html#updateTileBounds

    Parameters
    ----------

    tiles : QSet[QGeoTileSpec]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QGeoTiledMapScenePrivate::updateTileBounds(const
    #      QSet<QGeoTileSpec> &tiles)
    self.uglySide.call(
        'ritual_ZN24QGeoTiledMapScenePrivate16updateTileBoundsERK4QSetI12QG'
        'eoTileSpecE',
        self._valueOf(tiles),
    )

  def setupCamera(self) -> None:
    """
    Calls Qt's 'void QGeoTiledMapScenePrivate::setupCamera()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapsceneprivate.html#setupCamera
    """
    #  void QGeoTiledMapScenePrivate::setupCamera()
    self.uglySide.call('ritual_ZN24QGeoTiledMapScenePrivate11setupCameraEv')
