"""
QSSGRenderModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermodel_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderModel to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderModel(QSSGRenderNode):
  """
  The cute side of Qt's QSSGRenderModel: a plain Python object standing in
  front of one C++ QSSGRenderModel.

  It is built on the cute 'QSSGRenderNode', as Qt's QSSGRenderModel is built
  on Qt's QSSGRenderNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderModel that has a ritual and that Python
  can call so far, 4 names in all: 'instanceCount', 'instancing',
  'hasLightmap', 'usesBoneTexture'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSSGRenderModel that Python can read
  are attributes, 28 in all: 'materials', 'morphTargets', 'geometry',
  'meshPath', 'skeleton', 'skin', 'inverseBindPoses', 'm_depthBiasSq',
  'castsShadows', 'receivesShadows', 'instancingLodFactor',
  'instancingLodMin', 'instancingLodMax', 'instanceLodCount',
  'instanceTable', 'particleBuffer', 'particleMatrix', 'hasTransparency',
  'morphWeights', 'morphAttributes', 'receivesReflections',
  'castsReflections', 'usedInBakedLighting', 'lightmapKey', 'texelsPerUnit',
  'motionVectorEnabled', 'motionVectorScale', 'levelOfDetailBias'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QSSGRenderModel is created at the first use, not by
    'QSSGRenderModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderModel.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderModel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderModel, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  materials = Field()
  morphTargets = Field()
  geometry = Field()
  meshPath = Field()
  skeleton = Field()
  skin = Field()
  inverseBindPoses = Field()
  m_depthBiasSq = Field()
  castsShadows = Field()
  receivesShadows = Field()
  instancingLodFactor = Field()
  instancingLodMin = Field()
  instancingLodMax = Field()
  instanceLodCount = Field()
  instanceTable = Field()
  particleBuffer = Field()
  particleMatrix = Field()
  hasTransparency = Field()
  morphWeights = Field()
  morphAttributes = Field()
  receivesReflections = Field()
  castsReflections = Field()
  usedInBakedLighting = Field()
  lightmapKey = Field()
  texelsPerUnit = Field()
  motionVectorEnabled = Field()
  motionVectorScale = Field()
  levelOfDetailBias = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @materials.GET
  def _getMaterials(self) -> QList[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QVector<QSSGRenderGraphObject *>
    QSSGRenderModel::materials' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGRenderModel. It
    keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGRenderGraphObject *>
    #      QSSGRenderModel::materials
    address = self.uglySide.call('ritual_get_15QSSGRenderModel9materials')
    return QList[QSSGRenderGraphObject]._cuteInside(address, self)

  @morphTargets.GET
  def _getMorphTargets(self) -> QList[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QVector<QSSGRenderGraphObject *>
    QSSGRenderModel::morphTargets' in place: what it gives stands for the
    member itself, and a change made through it changes this QSSGRenderModel.
    It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGRenderGraphObject *>
    #      QSSGRenderModel::morphTargets
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderModel12morphTargets',
    )
    return QList[QSSGRenderGraphObject]._cuteInside(address, self)

  @geometry.GET
  def _getGeometry(self) -> Optional[QSSGRenderGeometry]:
    """
    Reads Qt's data member 'QSSGRenderGeometry * QSSGRenderModel::geometry'.
    """
    #  reads the data member QSSGRenderGeometry * QSSGRenderModel::geometry
    address = self.uglySide.call('ritual_get_15QSSGRenderModel8geometry')
    from . import QSSGRenderGeometry
    return QSSGRenderGeometry._cuteAt(address)

  @meshPath.GET
  def _getMeshPath(self) -> QSSGRenderPath:
    """
    Reads Qt's data member 'QSSGRenderPath QSSGRenderModel::meshPath' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderModel. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGRenderPath QSSGRenderModel::meshPath
    address = self.uglySide.call('ritual_get_15QSSGRenderModel8meshPath')
    from . import QSSGRenderPath
    return QSSGRenderPath._cuteInside(address, self)

  @skeleton.GET
  def _getSkeleton(self) -> Optional[QSSGRenderSkeleton]:
    """
    Reads Qt's data member 'QSSGRenderSkeleton * QSSGRenderModel::skeleton'.
    """
    #  reads the data member QSSGRenderSkeleton * QSSGRenderModel::skeleton
    address = self.uglySide.call('ritual_get_15QSSGRenderModel8skeleton')
    from . import QSSGRenderSkeleton
    return QSSGRenderSkeleton._cuteAt(address)

  @skin.GET
  def _getSkin(self) -> Optional[QSSGRenderSkin]:
    """
    Reads Qt's data member 'QSSGRenderSkin * QSSGRenderModel::skin'.
    """
    #  reads the data member QSSGRenderSkin * QSSGRenderModel::skin
    address = self.uglySide.call('ritual_get_15QSSGRenderModel4skin')
    from . import QSSGRenderSkin
    return QSSGRenderSkin._cuteAt(address)

  @inverseBindPoses.GET
  def _getInverseBindPoses(self) -> QList[QMatrix4x4]:
    """
    Reads Qt's data member 'QVector<QMatrix4x4>
    QSSGRenderModel::inverseBindPoses' in place: what it gives stands for the
    member itself, and a change made through it changes this QSSGRenderModel.
    It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QMatrix4x4>
    #      QSSGRenderModel::inverseBindPoses
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderModel16inverseBindPoses',
    )
    from ..QtGui import QMatrix4x4
    return QList[QMatrix4x4]._cuteInside(address, self)

  @m_depthBiasSq.GET
  def _getM_depthBiasSq(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderModel::m_depthBiasSq'.
    """
    #  reads the data member float QSSGRenderModel::m_depthBiasSq
    return self.uglySide.call('ritual_get_15QSSGRenderModel13m_depthBiasSq')

  @castsShadows.GET
  def _getCastsShadows(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderModel::castsShadows'.
    """
    #  reads the data member bool QSSGRenderModel::castsShadows
    return self.uglySide.call('ritual_get_15QSSGRenderModel12castsShadows')

  @receivesShadows.GET
  def _getReceivesShadows(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderModel::receivesShadows'.
    """
    #  reads the data member bool QSSGRenderModel::receivesShadows
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel15receivesShadows',
    )

  @instancingLodFactor.GET
  def _getInstancingLodFactor(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderModel::instancingLodFactor'.
    """
    #  reads the data member float QSSGRenderModel::instancingLodFactor
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel19instancingLodFactor',
    )

  @instancingLodMin.GET
  def _getInstancingLodMin(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderModel::instancingLodMin'.
    """
    #  reads the data member float QSSGRenderModel::instancingLodMin
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel16instancingLodMin',
    )

  @instancingLodMax.GET
  def _getInstancingLodMax(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderModel::instancingLodMax'.
    """
    #  reads the data member float QSSGRenderModel::instancingLodMax
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel16instancingLodMax',
    )

  @instanceLodCount.GET
  def _getInstanceLodCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderModel::instanceLodCount'.
    """
    #  reads the data member int QSSGRenderModel::instanceLodCount
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel16instanceLodCount',
    )

  @instanceTable.GET
  def _getInstanceTable(self) -> Optional[QSSGRenderInstanceTable]:
    """
    Reads Qt's data member 'QSSGRenderInstanceTable *
    QSSGRenderModel::instanceTable'.
    """
    #  reads the data member QSSGRenderInstanceTable *
    #      QSSGRenderModel::instanceTable
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderModel13instanceTable',
    )
    from . import QSSGRenderInstanceTable
    return QSSGRenderInstanceTable._cuteAt(address)

  @particleBuffer.GET
  def _getParticleBuffer(self) -> Optional[QSSGParticleBuffer]:
    """
    Reads Qt's data member 'QSSGParticleBuffer *
    QSSGRenderModel::particleBuffer'.
    """
    #  reads the data member QSSGParticleBuffer *
    #      QSSGRenderModel::particleBuffer
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderModel14particleBuffer',
    )
    from . import QSSGParticleBuffer
    return QSSGParticleBuffer._cuteAt(address)

  @particleMatrix.GET
  def _getParticleMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QSSGRenderModel::particleMatrix' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderModel. It keeps this object alive while
    it is held.
    """
    #  reads the data member QMatrix4x4 QSSGRenderModel::particleMatrix
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderModel14particleMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @hasTransparency.GET
  def _getHasTransparency(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderModel::hasTransparency'.
    """
    #  reads the data member bool QSSGRenderModel::hasTransparency
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel15hasTransparency',
    )

  @morphWeights.GET
  def _getMorphWeights(self) -> QList['float']:
    """
    Reads Qt's data member 'QVector<float> QSSGRenderModel::morphWeights' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderModel. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector<float> QSSGRenderModel::morphWeights
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderModel12morphWeights',
    )
    return QList['float']._cuteInside(address, self)

  @morphAttributes.GET
  def _getMorphAttributes(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QVector<quint32>
    QSSGRenderModel::morphAttributes' in place: what it gives stands for the
    member itself, and a change made through it changes this QSSGRenderModel.
    It keeps this object alive while it is held.
    """
    #  reads the data member QVector<quint32>
    #      QSSGRenderModel::morphAttributes
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderModel15morphAttributes',
    )
    return QList['quint32']._cuteInside(address, self)

  @receivesReflections.GET
  def _getReceivesReflections(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderModel::receivesReflections'.
    """
    #  reads the data member bool QSSGRenderModel::receivesReflections
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel19receivesReflections',
    )

  @castsReflections.GET
  def _getCastsReflections(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderModel::castsReflections'.
    """
    #  reads the data member bool QSSGRenderModel::castsReflections
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel16castsReflections',
    )

  @usedInBakedLighting.GET
  def _getUsedInBakedLighting(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderModel::usedInBakedLighting'.
    """
    #  reads the data member bool QSSGRenderModel::usedInBakedLighting
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel19usedInBakedLighting',
    )

  @lightmapKey.GET
  def _getLightmapKey(self) -> str:
    """
    Reads Qt's data member 'QString QSSGRenderModel::lightmapKey'.
    """
    #  reads the data member QString QSSGRenderModel::lightmapKey
    return self.uglySide.call('ritual_get_15QSSGRenderModel11lightmapKey')

  @texelsPerUnit.GET
  def _getTexelsPerUnit(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderModel::texelsPerUnit'.
    """
    #  reads the data member float QSSGRenderModel::texelsPerUnit
    return self.uglySide.call('ritual_get_15QSSGRenderModel13texelsPerUnit')

  @motionVectorEnabled.GET
  def _getMotionVectorEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderModel::motionVectorEnabled'.
    """
    #  reads the data member bool QSSGRenderModel::motionVectorEnabled
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel19motionVectorEnabled',
    )

  @motionVectorScale.GET
  def _getMotionVectorScale(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderModel::motionVectorScale'.
    """
    #  reads the data member float QSSGRenderModel::motionVectorScale
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel17motionVectorScale',
    )

  @levelOfDetailBias.GET
  def _getLevelOfDetailBias(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderModel::levelOfDetailBias'.
    """
    #  reads the data member float QSSGRenderModel::levelOfDetailBias
    return self.uglySide.call(
        'ritual_get_15QSSGRenderModel17levelOfDetailBias',
    )

  def instanceCount(self) -> int:
    """
    Calls Qt's 'int QSSGRenderModel::instanceCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendermodel.html#instanceCount
    """
    #  int QSSGRenderModel::instanceCount() const
    return self.uglySide.call('ritual_ZNK15QSSGRenderModel13instanceCountEv')

  def instancing(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderModel::instancing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendermodel.html#instancing
    """
    #  bool QSSGRenderModel::instancing() const
    return self.uglySide.call('ritual_ZNK15QSSGRenderModel10instancingEv')

  def hasLightmap(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderModel::hasLightmap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendermodel.html#hasLightmap
    """
    #  bool QSSGRenderModel::hasLightmap() const
    return self.uglySide.call('ritual_ZNK15QSSGRenderModel11hasLightmapEv')

  def usesBoneTexture(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderModel::usesBoneTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermodel.html#usesBoneTexture
    """
    #  bool QSSGRenderModel::usesBoneTexture() const
    return self.uglySide.call(
        'ritual_ZNK15QSSGRenderModel15usesBoneTextureEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @materials.SET
  def _setMaterials(self, value: QList[QSSGRenderGraphObject]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderGraphObject *>
    QSSGRenderModel::materials'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderGraphObject](value)
    if not isinstance(value, QList[QSSGRenderGraphObject]):
      raise TypeException('materials', value, QList[QSSGRenderGraphObject])
    #  writes the data member QVector<QSSGRenderGraphObject *>
    #      QSSGRenderModel::materials
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel9materials', self._valueOf(value),
    )

  @morphTargets.SET
  def _setMorphTargets(self, value: QList[QSSGRenderGraphObject]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderGraphObject *>
    QSSGRenderModel::morphTargets'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderGraphObject](value)
    if not isinstance(value, QList[QSSGRenderGraphObject]):
      raise TypeException(
          'morphTargets', value, QList[QSSGRenderGraphObject])
    #  writes the data member QVector<QSSGRenderGraphObject *>
    #      QSSGRenderModel::morphTargets
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel12morphTargets', self._valueOf(value),
    )

  @geometry.SET
  def _setGeometry(self, value: QSSGRenderGeometry) -> None:
    """
    Writes Qt's data member 'QSSGRenderGeometry * QSSGRenderModel::geometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderGeometry
    if not isinstance(value, (QSSGRenderGeometry, NoneType)):
      raise TypeException('geometry', value, QSSGRenderGeometry, NoneType)
    #  writes the data member QSSGRenderGeometry * QSSGRenderModel::geometry
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel8geometry', self._addressOf(value),
    )

  @meshPath.SET
  def _setMeshPath(self, value: QSSGRenderPath) -> None:
    """
    Writes Qt's data member 'QSSGRenderPath QSSGRenderModel::meshPath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderPath
    if not isinstance(value, QSSGRenderPath):
      raise TypeException('meshPath', value, QSSGRenderPath)
    #  writes the data member QSSGRenderPath QSSGRenderModel::meshPath
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel8meshPath', self._valueOf(value),
    )

  @skeleton.SET
  def _setSkeleton(self, value: QSSGRenderSkeleton) -> None:
    """
    Writes Qt's data member 'QSSGRenderSkeleton * QSSGRenderModel::skeleton'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderSkeleton
    if not isinstance(value, (QSSGRenderSkeleton, NoneType)):
      raise TypeException('skeleton', value, QSSGRenderSkeleton, NoneType)
    #  writes the data member QSSGRenderSkeleton * QSSGRenderModel::skeleton
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel8skeleton', self._addressOf(value),
    )

  @skin.SET
  def _setSkin(self, value: QSSGRenderSkin) -> None:
    """
    Writes Qt's data member 'QSSGRenderSkin * QSSGRenderModel::skin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderSkin
    if not isinstance(value, (QSSGRenderSkin, NoneType)):
      raise TypeException('skin', value, QSSGRenderSkin, NoneType)
    #  writes the data member QSSGRenderSkin * QSSGRenderModel::skin
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel4skin', self._addressOf(value),
    )

  @inverseBindPoses.SET
  def _setInverseBindPoses(self, value: QList[QMatrix4x4]) -> None:
    """
    Writes Qt's data member 'QVector<QMatrix4x4>
    QSSGRenderModel::inverseBindPoses'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if isinstance(value, (list, tuple)):
      value = QList[QMatrix4x4](value)
    if not isinstance(value, QList[QMatrix4x4]):
      raise TypeException('inverseBindPoses', value, QList[QMatrix4x4])
    #  writes the data member QVector<QMatrix4x4>
    #      QSSGRenderModel::inverseBindPoses
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel16inverseBindPoses',
        self._valueOf(value),
    )

  @m_depthBiasSq.SET
  def _setM_depthBiasSq(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderModel::m_depthBiasSq'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_depthBiasSq', value, int, float)
    #  writes the data member float QSSGRenderModel::m_depthBiasSq
    self.uglySide.call('ritual_set_15QSSGRenderModel13m_depthBiasSq', value)

  @castsShadows.SET
  def _setCastsShadows(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderModel::castsShadows'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('castsShadows', value, bool)
    #  writes the data member bool QSSGRenderModel::castsShadows
    self.uglySide.call('ritual_set_15QSSGRenderModel12castsShadows', value)

  @receivesShadows.SET
  def _setReceivesShadows(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderModel::receivesShadows'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('receivesShadows', value, bool)
    #  writes the data member bool QSSGRenderModel::receivesShadows
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel15receivesShadows', value,
    )

  @instancingLodFactor.SET
  def _setInstancingLodFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderModel::instancingLodFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('instancingLodFactor', value, int, float)
    #  writes the data member float QSSGRenderModel::instancingLodFactor
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel19instancingLodFactor', value,
    )

  @instancingLodMin.SET
  def _setInstancingLodMin(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderModel::instancingLodMin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('instancingLodMin', value, int, float)
    #  writes the data member float QSSGRenderModel::instancingLodMin
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel16instancingLodMin', value,
    )

  @instancingLodMax.SET
  def _setInstancingLodMax(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderModel::instancingLodMax'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('instancingLodMax', value, int, float)
    #  writes the data member float QSSGRenderModel::instancingLodMax
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel16instancingLodMax', value,
    )

  @instanceLodCount.SET
  def _setInstanceLodCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderModel::instanceLodCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('instanceLodCount', value, int)
    #  writes the data member int QSSGRenderModel::instanceLodCount
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel16instanceLodCount', value,
    )

  @instanceTable.SET
  def _setInstanceTable(self, value: QSSGRenderInstanceTable) -> None:
    """
    Writes Qt's data member 'QSSGRenderInstanceTable *
    QSSGRenderModel::instanceTable'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderInstanceTable
    if not isinstance(value, (QSSGRenderInstanceTable, NoneType)):
      raise TypeException(
          'instanceTable', value, QSSGRenderInstanceTable, NoneType)
    #  writes the data member QSSGRenderInstanceTable *
    #      QSSGRenderModel::instanceTable
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel13instanceTable',
        self._addressOf(value),
    )

  @particleBuffer.SET
  def _setParticleBuffer(self, value: QSSGParticleBuffer) -> None:
    """
    Writes Qt's data member 'QSSGParticleBuffer *
    QSSGRenderModel::particleBuffer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGParticleBuffer
    if not isinstance(value, (QSSGParticleBuffer, NoneType)):
      raise TypeException(
          'particleBuffer', value, QSSGParticleBuffer, NoneType)
    #  writes the data member QSSGParticleBuffer *
    #      QSSGRenderModel::particleBuffer
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel14particleBuffer',
        self._addressOf(value),
    )

  @particleMatrix.SET
  def _setParticleMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 QSSGRenderModel::particleMatrix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('particleMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QSSGRenderModel::particleMatrix
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel14particleMatrix', self._valueOf(value),
    )

  @hasTransparency.SET
  def _setHasTransparency(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderModel::hasTransparency'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasTransparency', value, bool)
    #  writes the data member bool QSSGRenderModel::hasTransparency
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel15hasTransparency', value,
    )

  @morphWeights.SET
  def _setMorphWeights(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QVector<float> QSSGRenderModel::morphWeights'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('morphWeights', value, QList['float'])
    #  writes the data member QVector<float> QSSGRenderModel::morphWeights
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel12morphWeights', self._valueOf(value),
    )

  @morphAttributes.SET
  def _setMorphAttributes(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QVector<quint32>
    QSSGRenderModel::morphAttributes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('morphAttributes', value, QList['quint32'])
    #  writes the data member QVector<quint32>
    #      QSSGRenderModel::morphAttributes
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel15morphAttributes',
        self._valueOf(value),
    )

  @receivesReflections.SET
  def _setReceivesReflections(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderModel::receivesReflections'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('receivesReflections', value, bool)
    #  writes the data member bool QSSGRenderModel::receivesReflections
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel19receivesReflections', value,
    )

  @castsReflections.SET
  def _setCastsReflections(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderModel::castsReflections'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('castsReflections', value, bool)
    #  writes the data member bool QSSGRenderModel::castsReflections
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel16castsReflections', value,
    )

  @usedInBakedLighting.SET
  def _setUsedInBakedLighting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderModel::usedInBakedLighting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('usedInBakedLighting', value, bool)
    #  writes the data member bool QSSGRenderModel::usedInBakedLighting
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel19usedInBakedLighting', value,
    )

  @lightmapKey.SET
  def _setLightmapKey(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGRenderModel::lightmapKey'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('lightmapKey', value, str)
    #  writes the data member QString QSSGRenderModel::lightmapKey
    self.uglySide.call('ritual_set_15QSSGRenderModel11lightmapKey', value)

  @texelsPerUnit.SET
  def _setTexelsPerUnit(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderModel::texelsPerUnit'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('texelsPerUnit', value, int, float)
    #  writes the data member float QSSGRenderModel::texelsPerUnit
    self.uglySide.call('ritual_set_15QSSGRenderModel13texelsPerUnit', value)

  @motionVectorEnabled.SET
  def _setMotionVectorEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderModel::motionVectorEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('motionVectorEnabled', value, bool)
    #  writes the data member bool QSSGRenderModel::motionVectorEnabled
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel19motionVectorEnabled', value,
    )

  @motionVectorScale.SET
  def _setMotionVectorScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderModel::motionVectorScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('motionVectorScale', value, int, float)
    #  writes the data member float QSSGRenderModel::motionVectorScale
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel17motionVectorScale', value,
    )

  @levelOfDetailBias.SET
  def _setLevelOfDetailBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderModel::levelOfDetailBias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('levelOfDetailBias', value, int, float)
    #  writes the data member float QSSGRenderModel::levelOfDetailBias
    self.uglySide.call(
        'ritual_set_15QSSGRenderModel17levelOfDetailBias', value,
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
    Notes what was given, for Qt's 'QSSGRenderModel::QSSGRenderModel()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermodel.html#QSSGRenderModel
    """
    #  QSSGRenderModel::QSSGRenderModel()
    self._noteCreation(QSSGRenderModel, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN15QSSGRenderModelC1Ev',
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
