"""
QSSGShaderLightData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderLightData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGShaderLightData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderLightData: a plain Python object standing
  in front of one C++ QSSGShaderLightData.

  C++ hands a QSSGShaderLightData around as a copy, so every C++
  QSSGShaderLightData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGShaderLightData yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QSSGShaderLightData that
  Python can read are attributes, 16 in all: 'coneAngle', 'innerConeAngle',
  'constantAttenuation', 'linearAttenuation', 'lightmapState',
  'shadowPcfSamples', 'quadraticAttenuation', 'shadowTextureSize',
  'shadowAtlasLayer0', 'shadowAtlasLayer1', 'shadowPcfFactor',
  'enableShadows', 'shadowBias', 'shadowFactor', 'shadowClipNear',
  'shadowMapFar'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderLightData::~QSSGShaderLightData()': the destructor:
    Python removes its C++ QSSGShaderLightData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGShaderLightData is created at the first use, not by
    'QSSGShaderLightData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderLightData back gives a copy the ritual made
    for Python, in a new cute QSSGShaderLightData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderLightData'

  #  Qt's '~QSSGShaderLightData()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGShaderLightData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSSGShaderLightDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShaderLightData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  coneAngle = Field()
  innerConeAngle = Field()
  constantAttenuation = Field()
  linearAttenuation = Field()
  lightmapState = Field()
  shadowPcfSamples = Field()
  quadraticAttenuation = Field()
  shadowTextureSize = Field()
  shadowAtlasLayer0 = Field()
  shadowAtlasLayer1 = Field()
  shadowPcfFactor = Field()
  enableShadows = Field()
  shadowBias = Field()
  shadowFactor = Field()
  shadowClipNear = Field()
  shadowMapFar = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @coneAngle.GET
  def _getConeAngle(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::coneAngle'.
    """
    #  reads the data member float QSSGShaderLightData::coneAngle
    return self.uglySide.call('ritual_get_19QSSGShaderLightData9coneAngle')

  @innerConeAngle.GET
  def _getInnerConeAngle(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::innerConeAngle'.
    """
    #  reads the data member float QSSGShaderLightData::innerConeAngle
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData14innerConeAngle',
    )

  @constantAttenuation.GET
  def _getConstantAttenuation(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::constantAttenuation'.
    """
    #  reads the data member float QSSGShaderLightData::constantAttenuation
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData19constantAttenuation',
    )

  @linearAttenuation.GET
  def _getLinearAttenuation(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::linearAttenuation'.
    """
    #  reads the data member float QSSGShaderLightData::linearAttenuation
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData17linearAttenuation',
    )

  @lightmapState.GET
  def _getLightmapState(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGShaderLightData::lightmapState'.
    """
    #  reads the data member quint32 QSSGShaderLightData::lightmapState
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData13lightmapState',
    )

  @shadowPcfSamples.GET
  def _getShadowPcfSamples(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGShaderLightData::shadowPcfSamples'.
    """
    #  reads the data member quint32 QSSGShaderLightData::shadowPcfSamples
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData16shadowPcfSamples',
    )

  @quadraticAttenuation.GET
  def _getQuadraticAttenuation(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::quadraticAttenuation'.
    """
    #  reads the data member float QSSGShaderLightData::quadraticAttenuation
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData20quadraticAttenuation',
    )

  @shadowTextureSize.GET
  def _getShadowTextureSize(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::shadowTextureSize'.
    """
    #  reads the data member float QSSGShaderLightData::shadowTextureSize
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData17shadowTextureSize',
    )

  @shadowAtlasLayer0.GET
  def _getShadowAtlasLayer0(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::shadowAtlasLayer0'.
    """
    #  reads the data member float QSSGShaderLightData::shadowAtlasLayer0
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData17shadowAtlasLayer0',
    )

  @shadowAtlasLayer1.GET
  def _getShadowAtlasLayer1(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::shadowAtlasLayer1'.
    """
    #  reads the data member float QSSGShaderLightData::shadowAtlasLayer1
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData17shadowAtlasLayer1',
    )

  @shadowPcfFactor.GET
  def _getShadowPcfFactor(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::shadowPcfFactor'.
    """
    #  reads the data member float QSSGShaderLightData::shadowPcfFactor
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData15shadowPcfFactor',
    )

  @enableShadows.GET
  def _getEnableShadows(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::enableShadows'.
    """
    #  reads the data member float QSSGShaderLightData::enableShadows
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData13enableShadows',
    )

  @shadowBias.GET
  def _getShadowBias(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::shadowBias'.
    """
    #  reads the data member float QSSGShaderLightData::shadowBias
    return self.uglySide.call('ritual_get_19QSSGShaderLightData10shadowBias')

  @shadowFactor.GET
  def _getShadowFactor(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::shadowFactor'.
    """
    #  reads the data member float QSSGShaderLightData::shadowFactor
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData12shadowFactor',
    )

  @shadowClipNear.GET
  def _getShadowClipNear(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::shadowClipNear'.
    """
    #  reads the data member float QSSGShaderLightData::shadowClipNear
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData14shadowClipNear',
    )

  @shadowMapFar.GET
  def _getShadowMapFar(self) -> float:
    """
    Reads Qt's data member 'float QSSGShaderLightData::shadowMapFar'.
    """
    #  reads the data member float QSSGShaderLightData::shadowMapFar
    return self.uglySide.call(
        'ritual_get_19QSSGShaderLightData12shadowMapFar',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @coneAngle.SET
  def _setConeAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::coneAngle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('coneAngle', value, int, float)
    #  writes the data member float QSSGShaderLightData::coneAngle
    self.uglySide.call('ritual_set_19QSSGShaderLightData9coneAngle', value)

  @innerConeAngle.SET
  def _setInnerConeAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::innerConeAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('innerConeAngle', value, int, float)
    #  writes the data member float QSSGShaderLightData::innerConeAngle
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData14innerConeAngle', value,
    )

  @constantAttenuation.SET
  def _setConstantAttenuation(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::constantAttenuation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('constantAttenuation', value, int, float)
    #  writes the data member float QSSGShaderLightData::constantAttenuation
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData19constantAttenuation', value,
    )

  @linearAttenuation.SET
  def _setLinearAttenuation(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::linearAttenuation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('linearAttenuation', value, int, float)
    #  writes the data member float QSSGShaderLightData::linearAttenuation
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData17linearAttenuation', value,
    )

  @lightmapState.SET
  def _setLightmapState(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGShaderLightData::lightmapState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lightmapState', value, int)
    #  writes the data member quint32 QSSGShaderLightData::lightmapState
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData13lightmapState', value,
    )

  @shadowPcfSamples.SET
  def _setShadowPcfSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGShaderLightData::shadowPcfSamples'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('shadowPcfSamples', value, int)
    #  writes the data member quint32 QSSGShaderLightData::shadowPcfSamples
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData16shadowPcfSamples', value,
    )

  @quadraticAttenuation.SET
  def _setQuadraticAttenuation(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGShaderLightData::quadraticAttenuation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('quadraticAttenuation', value, int, float)
    #  writes the data member float QSSGShaderLightData::quadraticAttenuation
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData20quadraticAttenuation', value,
    )

  @shadowTextureSize.SET
  def _setShadowTextureSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::shadowTextureSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowTextureSize', value, int, float)
    #  writes the data member float QSSGShaderLightData::shadowTextureSize
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData17shadowTextureSize', value,
    )

  @shadowAtlasLayer0.SET
  def _setShadowAtlasLayer0(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::shadowAtlasLayer0'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowAtlasLayer0', value, int, float)
    #  writes the data member float QSSGShaderLightData::shadowAtlasLayer0
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData17shadowAtlasLayer0', value,
    )

  @shadowAtlasLayer1.SET
  def _setShadowAtlasLayer1(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::shadowAtlasLayer1'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowAtlasLayer1', value, int, float)
    #  writes the data member float QSSGShaderLightData::shadowAtlasLayer1
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData17shadowAtlasLayer1', value,
    )

  @shadowPcfFactor.SET
  def _setShadowPcfFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::shadowPcfFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowPcfFactor', value, int, float)
    #  writes the data member float QSSGShaderLightData::shadowPcfFactor
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData15shadowPcfFactor', value,
    )

  @enableShadows.SET
  def _setEnableShadows(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::enableShadows'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('enableShadows', value, int, float)
    #  writes the data member float QSSGShaderLightData::enableShadows
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData13enableShadows', value,
    )

  @shadowBias.SET
  def _setShadowBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::shadowBias'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowBias', value, int, float)
    #  writes the data member float QSSGShaderLightData::shadowBias
    self.uglySide.call('ritual_set_19QSSGShaderLightData10shadowBias', value)

  @shadowFactor.SET
  def _setShadowFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::shadowFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowFactor', value, int, float)
    #  writes the data member float QSSGShaderLightData::shadowFactor
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData12shadowFactor', value,
    )

  @shadowClipNear.SET
  def _setShadowClipNear(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::shadowClipNear'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowClipNear', value, int, float)
    #  writes the data member float QSSGShaderLightData::shadowClipNear
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData14shadowClipNear', value,
    )

  @shadowMapFar.SET
  def _setShadowMapFar(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShaderLightData::shadowMapFar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowMapFar', value, int, float)
    #  writes the data member float QSSGShaderLightData::shadowMapFar
    self.uglySide.call(
        'ritual_set_19QSSGShaderLightData12shadowMapFar', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGShaderLightData:
    """
    Gives a new QSSGShaderLightData made by Qt's copy constructor: a C++
    QSSGShaderLightData of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGShaderLightData(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderLightData:
    """As '__copy__': C++ copies a QSSGShaderLightData whole."""
    return QSSGShaderLightData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderLightData::QSSGShaderLightData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlightdata.html#QSSGShaderLightData
    """
    #  QSSGShaderLightData::QSSGShaderLightData()
    self._noteCreation(QSSGShaderLightData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGShaderLightDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGShaderLightData) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderLightData::QSSGShaderLightData(const QSSGShaderLightData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlightdata.html#QSSGShaderLightData

    Parameters
    ----------

    other : QSSGShaderLightData
      Passed on as a value: Qt reads the C++ QSSGShaderLightData, which stays
      Python's own.
    """
    #  QSSGShaderLightData::QSSGShaderLightData(const QSSGShaderLightData
    #      &other)
    self._noteCreation(QSSGShaderLightData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGShaderLightDataC1ERKS_',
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
