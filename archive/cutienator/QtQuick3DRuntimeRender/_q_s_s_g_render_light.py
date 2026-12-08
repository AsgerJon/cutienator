"""
QSSGRenderLight binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderlight_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderLight to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QSSGRenderGraphObject, QSSGRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderLight(QSSGRenderNode):
  """
  The cute side of Qt's QSSGRenderLight: a plain Python object standing in
  front of one C++ QSSGRenderLight.

  It is built on the cute 'QSSGRenderNode', as Qt's QSSGRenderLight is built
  on Qt's QSSGRenderNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderLight that has a ritual and that Python
  can call so far, 4 names in all: 'isEnabled', 'isDirty', 'markDirty',
  'clearDirty'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QSSGRenderLight that Python can read are attributes,
  28 in all: 'm_scope', 'm_diffuseColor', 'm_specularColor',
  'm_ambientColor', 'm_brightness', 'm_constantFade', 'm_linearFade',
  'm_quadraticFade', 'm_coneAngle', 'm_innerConeAngle', 'm_lightDirtyFlags',
  'm_castShadow', 'm_shadowBias', 'm_shadowFactor', 'm_shadowMapRes',
  'm_shadowMapFar', 'm_shadowFilter', 'm_softShadowQuality', 'm_pcfFactor',
  'm_use32BitShadowmap', 'm_bakingEnabled', 'm_fullyBaked', 'm_csmSplit1',
  'm_csmSplit2', 'm_csmSplit3', 'm_csmNumSplits', 'm_csmBlendRatio',
  'm_lockShadowmapTexels'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QSSGRenderLight is created at the first use, not by
    'QSSGRenderLight(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderLight.
  """

  #  The enums Qt writes inside QSSGRenderLight, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DirtyFlag(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLight::DirtyFlag' of Qt, with the 1 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    LightDirty = Kee[int](1)

  class SoftShadowQuality(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLight::SoftShadowQuality' of Qt, with the 6 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Hard = Kee[int](0)
    PCF4 = Kee[int](1)
    PCF8 = Kee[int](2)
    PCF16 = Kee[int](3)
    PCF32 = Kee[int](4)
    PCF64 = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderLight'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderLight, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_scope = Field()
  m_diffuseColor = Field()
  m_specularColor = Field()
  m_ambientColor = Field()
  m_brightness = Field()
  m_constantFade = Field()
  m_linearFade = Field()
  m_quadraticFade = Field()
  m_coneAngle = Field()
  m_innerConeAngle = Field()
  m_lightDirtyFlags = Field()
  m_castShadow = Field()
  m_shadowBias = Field()
  m_shadowFactor = Field()
  m_shadowMapRes = Field()
  m_shadowMapFar = Field()
  m_shadowFilter = Field()
  m_softShadowQuality = Field()
  m_pcfFactor = Field()
  m_use32BitShadowmap = Field()
  m_bakingEnabled = Field()
  m_fullyBaked = Field()
  m_csmSplit1 = Field()
  m_csmSplit2 = Field()
  m_csmSplit3 = Field()
  m_csmNumSplits = Field()
  m_csmBlendRatio = Field()
  m_lockShadowmapTexels = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scope.GET
  def _getM_scope(self) -> Optional[QSSGRenderNode]:
    """
    Reads Qt's data member 'QSSGRenderNode * QSSGRenderLight::m_scope'.
    """
    #  reads the data member QSSGRenderNode * QSSGRenderLight::m_scope
    address = self.uglySide.call('ritual_get_15QSSGRenderLight7m_scope')
    return QSSGRenderNode._cuteAt(address)

  @m_diffuseColor.GET
  def _getM_diffuseColor(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderLight::m_diffuseColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderLight. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D QSSGRenderLight::m_diffuseColor
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderLight14m_diffuseColor',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_specularColor.GET
  def _getM_specularColor(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderLight::m_specularColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderLight. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D QSSGRenderLight::m_specularColor
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderLight15m_specularColor',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_ambientColor.GET
  def _getM_ambientColor(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderLight::m_ambientColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderLight. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D QSSGRenderLight::m_ambientColor
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderLight14m_ambientColor',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_brightness.GET
  def _getM_brightness(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_brightness'.
    """
    #  reads the data member float QSSGRenderLight::m_brightness
    return self.uglySide.call('ritual_get_15QSSGRenderLight12m_brightness')

  @m_constantFade.GET
  def _getM_constantFade(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_constantFade'.
    """
    #  reads the data member float QSSGRenderLight::m_constantFade
    return self.uglySide.call('ritual_get_15QSSGRenderLight14m_constantFade')

  @m_linearFade.GET
  def _getM_linearFade(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_linearFade'.
    """
    #  reads the data member float QSSGRenderLight::m_linearFade
    return self.uglySide.call('ritual_get_15QSSGRenderLight12m_linearFade')

  @m_quadraticFade.GET
  def _getM_quadraticFade(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_quadraticFade'.
    """
    #  reads the data member float QSSGRenderLight::m_quadraticFade
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLight15m_quadraticFade',
    )

  @m_coneAngle.GET
  def _getM_coneAngle(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_coneAngle'.
    """
    #  reads the data member float QSSGRenderLight::m_coneAngle
    return self.uglySide.call('ritual_get_15QSSGRenderLight11m_coneAngle')

  @m_innerConeAngle.GET
  def _getM_innerConeAngle(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_innerConeAngle'.
    """
    #  reads the data member float QSSGRenderLight::m_innerConeAngle
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLight16m_innerConeAngle',
    )

  @m_lightDirtyFlags.GET
  def _getM_lightDirtyFlags(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderLight::FlagT
    QSSGRenderLight::m_lightDirtyFlags'.
    """
    #  reads the data member FlagT QSSGRenderLight::m_lightDirtyFlags
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLight17m_lightDirtyFlags',
    )

  @m_castShadow.GET
  def _getM_castShadow(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLight::m_castShadow'.
    """
    #  reads the data member bool QSSGRenderLight::m_castShadow
    return self.uglySide.call('ritual_get_15QSSGRenderLight12m_castShadow')

  @m_shadowBias.GET
  def _getM_shadowBias(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_shadowBias'.
    """
    #  reads the data member float QSSGRenderLight::m_shadowBias
    return self.uglySide.call('ritual_get_15QSSGRenderLight12m_shadowBias')

  @m_shadowFactor.GET
  def _getM_shadowFactor(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_shadowFactor'.
    """
    #  reads the data member float QSSGRenderLight::m_shadowFactor
    return self.uglySide.call('ritual_get_15QSSGRenderLight14m_shadowFactor')

  @m_shadowMapRes.GET
  def _getM_shadowMapRes(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderLight::m_shadowMapRes'.
    """
    #  reads the data member quint32 QSSGRenderLight::m_shadowMapRes
    return self.uglySide.call('ritual_get_15QSSGRenderLight14m_shadowMapRes')

  @m_shadowMapFar.GET
  def _getM_shadowMapFar(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_shadowMapFar'.
    """
    #  reads the data member float QSSGRenderLight::m_shadowMapFar
    return self.uglySide.call('ritual_get_15QSSGRenderLight14m_shadowMapFar')

  @m_shadowFilter.GET
  def _getM_shadowFilter(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_shadowFilter'.
    """
    #  reads the data member float QSSGRenderLight::m_shadowFilter
    return self.uglySide.call('ritual_get_15QSSGRenderLight14m_shadowFilter')

  @m_softShadowQuality.GET
  def _getM_softShadowQuality(self) -> SoftShadowQuality:
    """
    Reads Qt's data member 'QSSGRenderLight::SoftShadowQuality
    QSSGRenderLight::m_softShadowQuality'.
    """
    #  reads the data member SoftShadowQuality
    #      QSSGRenderLight::m_softShadowQuality
    return QSSGRenderLight.SoftShadowQuality(self.uglySide.call(
        'ritual_get_15QSSGRenderLight19m_softShadowQuality',
    ))

  @m_pcfFactor.GET
  def _getM_pcfFactor(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_pcfFactor'.
    """
    #  reads the data member float QSSGRenderLight::m_pcfFactor
    return self.uglySide.call('ritual_get_15QSSGRenderLight11m_pcfFactor')

  @m_use32BitShadowmap.GET
  def _getM_use32BitShadowmap(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLight::m_use32BitShadowmap'.
    """
    #  reads the data member bool QSSGRenderLight::m_use32BitShadowmap
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLight19m_use32BitShadowmap',
    )

  @m_bakingEnabled.GET
  def _getM_bakingEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLight::m_bakingEnabled'.
    """
    #  reads the data member bool QSSGRenderLight::m_bakingEnabled
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLight15m_bakingEnabled',
    )

  @m_fullyBaked.GET
  def _getM_fullyBaked(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLight::m_fullyBaked'.
    """
    #  reads the data member bool QSSGRenderLight::m_fullyBaked
    return self.uglySide.call('ritual_get_15QSSGRenderLight12m_fullyBaked')

  @m_csmSplit1.GET
  def _getM_csmSplit1(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_csmSplit1'.
    """
    #  reads the data member float QSSGRenderLight::m_csmSplit1
    return self.uglySide.call('ritual_get_15QSSGRenderLight11m_csmSplit1')

  @m_csmSplit2.GET
  def _getM_csmSplit2(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_csmSplit2'.
    """
    #  reads the data member float QSSGRenderLight::m_csmSplit2
    return self.uglySide.call('ritual_get_15QSSGRenderLight11m_csmSplit2')

  @m_csmSplit3.GET
  def _getM_csmSplit3(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_csmSplit3'.
    """
    #  reads the data member float QSSGRenderLight::m_csmSplit3
    return self.uglySide.call('ritual_get_15QSSGRenderLight11m_csmSplit3')

  @m_csmNumSplits.GET
  def _getM_csmNumSplits(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderLight::m_csmNumSplits'.
    """
    #  reads the data member int QSSGRenderLight::m_csmNumSplits
    return self.uglySide.call('ritual_get_15QSSGRenderLight14m_csmNumSplits')

  @m_csmBlendRatio.GET
  def _getM_csmBlendRatio(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLight::m_csmBlendRatio'.
    """
    #  reads the data member float QSSGRenderLight::m_csmBlendRatio
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLight15m_csmBlendRatio',
    )

  @m_lockShadowmapTexels.GET
  def _getM_lockShadowmapTexels(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLight::m_lockShadowmapTexels'.
    """
    #  reads the data member bool QSSGRenderLight::m_lockShadowmapTexels
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLight21m_lockShadowmapTexels',
    )

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderLight::isEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlight.html#isEnabled
    """
    #  bool QSSGRenderLight::isEnabled() const
    return self.uglySide.call('ritual_ZNK15QSSGRenderLight9isEnabledEv')

  @overload(DirtyFlag)
  def isDirty(self, dirtyFlag: DirtyFlag) -> bool:
    """
    Calls Qt's 'bool QSSGRenderLight::isDirty(DirtyFlag dirtyFlag) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlight.html#isDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  bool QSSGRenderLight::isDirty(DirtyFlag dirtyFlag) const
    return self.uglySide.call(
        'ritual_ZNK15QSSGRenderLight7isDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scope.SET
  def _setM_scope(self, value: QSSGRenderNode) -> None:
    """
    Writes Qt's data member 'QSSGRenderNode * QSSGRenderLight::m_scope'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderNode, NoneType)):
      raise TypeException('m_scope', value, QSSGRenderNode, NoneType)
    #  writes the data member QSSGRenderNode * QSSGRenderLight::m_scope
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight7m_scope', self._addressOf(value),
    )

  @m_diffuseColor.SET
  def _setM_diffuseColor(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderLight::m_diffuseColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_diffuseColor', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderLight::m_diffuseColor
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight14m_diffuseColor', self._valueOf(value),
    )

  @m_specularColor.SET
  def _setM_specularColor(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderLight::m_specularColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_specularColor', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderLight::m_specularColor
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight15m_specularColor',
        self._valueOf(value),
    )

  @m_ambientColor.SET
  def _setM_ambientColor(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderLight::m_ambientColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_ambientColor', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderLight::m_ambientColor
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight14m_ambientColor', self._valueOf(value),
    )

  @m_brightness.SET
  def _setM_brightness(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_brightness'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_brightness', value, int, float)
    #  writes the data member float QSSGRenderLight::m_brightness
    self.uglySide.call('ritual_set_15QSSGRenderLight12m_brightness', value)

  @m_constantFade.SET
  def _setM_constantFade(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_constantFade'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_constantFade', value, int, float)
    #  writes the data member float QSSGRenderLight::m_constantFade
    self.uglySide.call('ritual_set_15QSSGRenderLight14m_constantFade', value)

  @m_linearFade.SET
  def _setM_linearFade(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_linearFade'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_linearFade', value, int, float)
    #  writes the data member float QSSGRenderLight::m_linearFade
    self.uglySide.call('ritual_set_15QSSGRenderLight12m_linearFade', value)

  @m_quadraticFade.SET
  def _setM_quadraticFade(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_quadraticFade'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_quadraticFade', value, int, float)
    #  writes the data member float QSSGRenderLight::m_quadraticFade
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight15m_quadraticFade', value,
    )

  @m_coneAngle.SET
  def _setM_coneAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_coneAngle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_coneAngle', value, int, float)
    #  writes the data member float QSSGRenderLight::m_coneAngle
    self.uglySide.call('ritual_set_15QSSGRenderLight11m_coneAngle', value)

  @m_innerConeAngle.SET
  def _setM_innerConeAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_innerConeAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_innerConeAngle', value, int, float)
    #  writes the data member float QSSGRenderLight::m_innerConeAngle
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight16m_innerConeAngle', value,
    )

  @m_lightDirtyFlags.SET
  def _setM_lightDirtyFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderLight::FlagT
    QSSGRenderLight::m_lightDirtyFlags'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lightDirtyFlags', value, int)
    #  writes the data member FlagT QSSGRenderLight::m_lightDirtyFlags
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight17m_lightDirtyFlags', value,
    )

  @m_castShadow.SET
  def _setM_castShadow(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLight::m_castShadow'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_castShadow', value, bool)
    #  writes the data member bool QSSGRenderLight::m_castShadow
    self.uglySide.call('ritual_set_15QSSGRenderLight12m_castShadow', value)

  @m_shadowBias.SET
  def _setM_shadowBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_shadowBias'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowBias', value, int, float)
    #  writes the data member float QSSGRenderLight::m_shadowBias
    self.uglySide.call('ritual_set_15QSSGRenderLight12m_shadowBias', value)

  @m_shadowFactor.SET
  def _setM_shadowFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_shadowFactor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowFactor', value, int, float)
    #  writes the data member float QSSGRenderLight::m_shadowFactor
    self.uglySide.call('ritual_set_15QSSGRenderLight14m_shadowFactor', value)

  @m_shadowMapRes.SET
  def _setM_shadowMapRes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderLight::m_shadowMapRes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shadowMapRes', value, int)
    #  writes the data member quint32 QSSGRenderLight::m_shadowMapRes
    self.uglySide.call('ritual_set_15QSSGRenderLight14m_shadowMapRes', value)

  @m_shadowMapFar.SET
  def _setM_shadowMapFar(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_shadowMapFar'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowMapFar', value, int, float)
    #  writes the data member float QSSGRenderLight::m_shadowMapFar
    self.uglySide.call('ritual_set_15QSSGRenderLight14m_shadowMapFar', value)

  @m_shadowFilter.SET
  def _setM_shadowFilter(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_shadowFilter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowFilter', value, int, float)
    #  writes the data member float QSSGRenderLight::m_shadowFilter
    self.uglySide.call('ritual_set_15QSSGRenderLight14m_shadowFilter', value)

  @m_softShadowQuality.SET
  def _setM_softShadowQuality(self, value: SoftShadowQuality) -> None:
    """
    Writes Qt's data member 'QSSGRenderLight::SoftShadowQuality
    QSSGRenderLight::m_softShadowQuality'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLight.SoftShadowQuality):
      raise TypeException(
          'm_softShadowQuality', value, QSSGRenderLight.SoftShadowQuality)
    #  writes the data member SoftShadowQuality
    #      QSSGRenderLight::m_softShadowQuality
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight19m_softShadowQuality', value.value,
    )

  @m_pcfFactor.SET
  def _setM_pcfFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_pcfFactor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_pcfFactor', value, int, float)
    #  writes the data member float QSSGRenderLight::m_pcfFactor
    self.uglySide.call('ritual_set_15QSSGRenderLight11m_pcfFactor', value)

  @m_use32BitShadowmap.SET
  def _setM_use32BitShadowmap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLight::m_use32BitShadowmap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_use32BitShadowmap', value, bool)
    #  writes the data member bool QSSGRenderLight::m_use32BitShadowmap
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight19m_use32BitShadowmap', value,
    )

  @m_bakingEnabled.SET
  def _setM_bakingEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLight::m_bakingEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_bakingEnabled', value, bool)
    #  writes the data member bool QSSGRenderLight::m_bakingEnabled
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight15m_bakingEnabled', value,
    )

  @m_fullyBaked.SET
  def _setM_fullyBaked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLight::m_fullyBaked'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_fullyBaked', value, bool)
    #  writes the data member bool QSSGRenderLight::m_fullyBaked
    self.uglySide.call('ritual_set_15QSSGRenderLight12m_fullyBaked', value)

  @m_csmSplit1.SET
  def _setM_csmSplit1(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_csmSplit1'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_csmSplit1', value, int, float)
    #  writes the data member float QSSGRenderLight::m_csmSplit1
    self.uglySide.call('ritual_set_15QSSGRenderLight11m_csmSplit1', value)

  @m_csmSplit2.SET
  def _setM_csmSplit2(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_csmSplit2'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_csmSplit2', value, int, float)
    #  writes the data member float QSSGRenderLight::m_csmSplit2
    self.uglySide.call('ritual_set_15QSSGRenderLight11m_csmSplit2', value)

  @m_csmSplit3.SET
  def _setM_csmSplit3(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_csmSplit3'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_csmSplit3', value, int, float)
    #  writes the data member float QSSGRenderLight::m_csmSplit3
    self.uglySide.call('ritual_set_15QSSGRenderLight11m_csmSplit3', value)

  @m_csmNumSplits.SET
  def _setM_csmNumSplits(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderLight::m_csmNumSplits'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_csmNumSplits', value, int)
    #  writes the data member int QSSGRenderLight::m_csmNumSplits
    self.uglySide.call('ritual_set_15QSSGRenderLight14m_csmNumSplits', value)

  @m_csmBlendRatio.SET
  def _setM_csmBlendRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLight::m_csmBlendRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_csmBlendRatio', value, int, float)
    #  writes the data member float QSSGRenderLight::m_csmBlendRatio
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight15m_csmBlendRatio', value,
    )

  @m_lockShadowmapTexels.SET
  def _setM_lockShadowmapTexels(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLight::m_lockShadowmapTexels'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_lockShadowmapTexels', value, bool)
    #  writes the data member bool QSSGRenderLight::m_lockShadowmapTexels
    self.uglySide.call(
        'ritual_set_15QSSGRenderLight21m_lockShadowmapTexels', value,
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
  @overload(QSSGRenderGraphObject.Type)
  def __init__(
      self,
      type: QSSGRenderGraphObject.Type = (
          QSSGRenderGraphObject.Type.DirectionalLight),
  ) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderLight::QSSGRenderLight(Type
    type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderlight.html#QSSGRenderLight

    Parameters
    ----------

    type : QSSGRenderGraphObject.Type
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRenderGraphObject.Type.DirectionalLight.
    """
    #  QSSGRenderLight::QSSGRenderLight(Type type)
    self._noteCreation(QSSGRenderLight, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN15QSSGRenderLightC1EN21QSSGRenderGraphObject4TypeE',
        type.value,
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

  @overload(DirtyFlag)
  def markDirty(self, dirtyFlag: DirtyFlag) -> None:
    """
    Calls Qt's 'void QSSGRenderLight::markDirty(DirtyFlag dirtyFlag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlight.html#markDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderLight::markDirty(DirtyFlag dirtyFlag)
    self.uglySide.call(
        'ritual_ZN15QSSGRenderLight9markDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  @overload(DirtyFlag)
  def clearDirty(self, dirtyFlag: DirtyFlag) -> None:
    """
    Calls Qt's 'void QSSGRenderLight::clearDirty(DirtyFlag dirtyFlag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlight.html#clearDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderLight::clearDirty(DirtyFlag dirtyFlag)
    self.uglySide.call(
        'ritual_ZN15QSSGRenderLight10clearDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )
