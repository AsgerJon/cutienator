"""
QSSGRenderLayer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderLayer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QSet
from . import QSSGRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QVector3D
  from . import QSSGRenderEffect, QSSGRenderRoot
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderEffect = WAIT['QSSGRenderEffect']
  QSSGRenderRoot = WAIT['QSSGRenderRoot']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderLayer(QSSGRenderNode):
  """
  The cute side of Qt's QSSGRenderLayer: a plain Python object standing in
  front of one C++ QSSGRenderLayer.

  It is built on the cute 'QSSGRenderNode', as Qt's QSSGRenderLayer is built
  on Qt's QSSGRenderNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderLayer that has a ritual and that Python
  can call so far, 15 names in all: 'isDirty', 'markDirty', 'clearDirty',
  'ref', 'ssaoEnabled', 'setProbeOrientation', 'addEffect', 'hasEffect',
  'setImportScene', 'removeImportScene', 'isMsaaEnabled', 'isSsaaEnabled',
  'isProgressiveAAEnabled', 'isTemporalAAEnabled',
  'ssaaMultiplierForQuality'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSSGRenderLayer that Python can read
  are attributes, 56 in all: 'rootNode', 'firstEffect', 'renderData',
  'antialiasingMode', 'antialiasingQuality', 'currentAndLastJitter',
  'background', 'clearColor', 'm_layerDirtyFlags', 'viewCount', 'aoStrength',
  'aoDistance', 'aoSoftness', 'aoBias', 'aoSamplerate', 'aoDither',
  'aoEnabled', 'lightProbe', 'skyMaterial', 'skyBoxCubeMap',
  'temporalAAMode', 'temporalAAStrength', 'ssaaMultiplier',
  'specularAAEnabled', 'oitMethod', 'oitMethodDirty', 'oitNodeCount',
  'temporalAAIsActive', 'progressiveAAIsActive', 'tempAAPassIndex',
  'progAAPassIndex', 'renderOverrides', 'tonemapMode', 'layerFlags',
  'skyBoxSrb', 'skyBoxIsRgbe8', 'skyBoxIsSrgb', 'skyboxBlurAmount',
  'gridEnabled', 'gridScale', 'gridFlags', 'gridSrb', 'scissorRect',
  'resourceLoaders', 'debugMode', 'wireframeMode',
  'drawDirectionalLightShadowBoxes', 'drawPointLightShadowBoxes',
  'drawShadowCastingBounds', 'drawShadowReceivingBounds', 'drawCascades',
  'drawSceneCascadeIntersection', 'disableShadowCameraUpdate',
  'drawCulledObjects', 'lightmapSource', 'importSceneNode'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderLayer::~QSSGRenderLayer()': the destructor: Python never
    removes a C++ QSSGRenderLayer.

  What to expect
  --------------

  - The C++ QSSGRenderLayer is created at the first use, not by
    'QSSGRenderLayer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderLayer.
  """

  #  The enums Qt writes inside QSSGRenderLayer, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class AAMode(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::AAMode' of Qt, with the 4 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NoAA = Kee[int](0)
    SSAA = Kee[int](1)
    MSAA = Kee[int](2)
    ProgressiveAA = Kee[int](3)

  class AAQuality(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::AAQuality' of Qt, with the 3 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Normal = Kee[int](2)
    High = Kee[int](4)
    VeryHigh = Kee[int](8)

  class Background(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::Background' of Qt, with the 6 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Transparent = Kee[int](0)
    Unspecified = Kee[int](1)
    Color = Kee[int](2)
    SkyBox = Kee[int](3)
    SkyBoxCubeMap = Kee[int](4)
    SkyMaterial = Kee[int](5)

  class DirtyFlag(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::DirtyFlag' of Qt, with the 2 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    TreeDirty = Kee[int](1)
    VisibilityDirty = Kee[int](2)

  class HorizontalField(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::HorizontalField' of Qt, with the 3 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    LeftWidth = Kee[int](0)
    LeftRight = Kee[int](1)
    WidthRight = Kee[int](2)

  class LayerFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QSSGRenderLayer::LayerFlag' of Qt, with the 3 names Qt
    gives in it. Qt names the type of its combinations
    'QSSGRenderLayer::LayerFlags'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    EnableDepthTest = 0x1
    EnableDepthPrePass = 0x2
    RenderToTarget = 0x3

  LayerFlags = LayerFlag

  class MaterialDebugMode(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::MaterialDebugMode' of Qt, with the 13 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    NULL = Kee[int](0)
    BaseColor = Kee[int](1)
    Roughness = Kee[int](2)
    Metalness = Kee[int](3)
    Diffuse = Kee[int](4)
    Specular = Kee[int](5)
    ShadowOcclusion = Kee[int](6)
    Emission = Kee[int](7)
    AmbientOcclusion = Kee[int](8)
    Normal = Kee[int](9)
    Tangent = Kee[int](10)
    Binormal = Kee[int](11)
    F0 = Kee[int](12)

  class OITMethod(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::OITMethod' of Qt, with the 3 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NULL = Kee[int](0)
    WeightedBlended = Kee[int](1)
    LinkedList = Kee[int](2)

  class RenderExtensionStage(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::RenderExtensionStage' of Qt, with the 4 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    TextureProviders = Kee[int](0)
    Underlay = Kee[int](1)
    Overlay = Kee[int](2)
    Count = Kee[int](3)

  class RenderOverrides(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::RenderOverrides' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    NULL = Kee[int](0)
    DisableInternalPasses = Kee[int](1)

  class TAAMode(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::TAAMode' of Qt, with the 3 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Off = Kee[int](0)
    Default = Kee[int](1)
    MotionVector = Kee[int](2)

  class TonemapMode(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::TonemapMode' of Qt, with the 6 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NULL = Kee[int](0)
    Linear = Kee[int](1)
    Aces = Kee[int](2)
    HejlDawson = Kee[int](3)
    Filmic = Kee[int](4)
    Custom = Kee[int](5)

  class UnitType(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::UnitType' of Qt, with the 2 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Percent = Kee[int](0)
    Pixels = Kee[int](1)

  class VerticalField(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderLayer::VerticalField' of Qt, with the 3 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    TopHeight = Kee[int](0)
    TopBottom = Kee[int](1)
    HeightBottom = Kee[int](2)

  #  The classes Qt writes inside QSSGRenderLayer, each a class in here as in
  #  C++.

  class FogOptions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderLayer::FogOptions: a plain Python object
    standing in front of one C++ QSSGRenderLayer::FogOptions.

    C++ hands a QSSGRenderLayer::FogOptions around as a copy, so every C++
    QSSGRenderLayer::FogOptions behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGRenderLayer::FogOptions yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRenderLayer::FogOptions that Python can read are attributes, 13 in
    all: 'enabled', 'color', 'density', 'depthEnabled', 'depthBegin',
    'depthEnd', 'depthCurve', 'heightEnabled', 'heightMin', 'heightMax',
    'heightCurve', 'transmitEnabled', 'transmitCurve'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderLayer::FogOptions::~FogOptions()': the destructor:
      Python removes its C++ QSSGRenderLayer::FogOptions by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGRenderLayer::FogOptions is created at the first use, not by
      'QSSGRenderLayer::FogOptions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderLayer::FogOptions back gives a copy the
      ritual made for Python, in a new cute QSSGRenderLayer::FogOptions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderLayer::FogOptions'

    #  Qt's '~QSSGRenderLayer::FogOptions()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGRenderLayer::FogOptions behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QSSGRenderLayer10FogOptionsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderLayer::FogOptions, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    enabled = Field()
    color = Field()
    density = Field()
    depthEnabled = Field()
    depthBegin = Field()
    depthEnd = Field()
    depthCurve = Field()
    heightEnabled = Field()
    heightMin = Field()
    heightMax = Field()
    heightCurve = Field()
    transmitEnabled = Field()
    transmitCurve = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @enabled.GET
    def _getEnabled(self) -> bool:
      """
      Reads Qt's data member 'bool QSSGRenderLayer::FogOptions::enabled'.
      """
      #  reads the data member bool QSSGRenderLayer::FogOptions::enabled
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions7enabled',
      )

    @color.GET
    def _getColor(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D QSSGRenderLayer::FogOptions::color'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderLayer::FogOptions. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D QSSGRenderLayer::FogOptions::color
      address = self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions5color',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @density.GET
    def _getDensity(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderLayer::FogOptions::density'.
      """
      #  reads the data member float QSSGRenderLayer::FogOptions::density
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions7density',
      )

    @depthEnabled.GET
    def _getDepthEnabled(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGRenderLayer::FogOptions::depthEnabled'.
      """
      #  reads the data member bool QSSGRenderLayer::FogOptions::depthEnabled
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions12depthEnabled',
      )

    @depthBegin.GET
    def _getDepthBegin(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderLayer::FogOptions::depthBegin'.
      """
      #  reads the data member float QSSGRenderLayer::FogOptions::depthBegin
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions10depthBegin',
      )

    @depthEnd.GET
    def _getDepthEnd(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderLayer::FogOptions::depthEnd'.
      """
      #  reads the data member float QSSGRenderLayer::FogOptions::depthEnd
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions8depthEnd',
      )

    @depthCurve.GET
    def _getDepthCurve(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderLayer::FogOptions::depthCurve'.
      """
      #  reads the data member float QSSGRenderLayer::FogOptions::depthCurve
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions10depthCurve',
      )

    @heightEnabled.GET
    def _getHeightEnabled(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGRenderLayer::FogOptions::heightEnabled'.
      """
      #  reads the data member bool
      #      QSSGRenderLayer::FogOptions::heightEnabled
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions13heightEnabled',
      )

    @heightMin.GET
    def _getHeightMin(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderLayer::FogOptions::heightMin'.
      """
      #  reads the data member float QSSGRenderLayer::FogOptions::heightMin
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions9heightMin',
      )

    @heightMax.GET
    def _getHeightMax(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderLayer::FogOptions::heightMax'.
      """
      #  reads the data member float QSSGRenderLayer::FogOptions::heightMax
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions9heightMax',
      )

    @heightCurve.GET
    def _getHeightCurve(self) -> float:
      """
      Reads Qt's data member 'float
      QSSGRenderLayer::FogOptions::heightCurve'.
      """
      #  reads the data member float QSSGRenderLayer::FogOptions::heightCurve
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions11heightCurve',
      )

    @transmitEnabled.GET
    def _getTransmitEnabled(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGRenderLayer::FogOptions::transmitEnabled'.
      """
      #  reads the data member bool
      #      QSSGRenderLayer::FogOptions::transmitEnabled
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions15transmitEnabled',
      )

    @transmitCurve.GET
    def _getTransmitCurve(self) -> float:
      """
      Reads Qt's data member 'float
      QSSGRenderLayer::FogOptions::transmitCurve'.
      """
      #  reads the data member float
      #      QSSGRenderLayer::FogOptions::transmitCurve
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer10FogOptions13transmitCurve',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @enabled.SET
    def _setEnabled(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QSSGRenderLayer::FogOptions::enabled'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('enabled', value, bool)
      #  writes the data member bool QSSGRenderLayer::FogOptions::enabled
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions7enabled', value,
      )

    @color.SET
    def _setColor(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D QSSGRenderLayer::FogOptions::color'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('color', value, QVector3D)
      #  writes the data member QVector3D QSSGRenderLayer::FogOptions::color
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions5color',
          self._valueOf(value),
      )

    @density.SET
    def _setDensity(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGRenderLayer::FogOptions::density'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('density', value, int, float)
      #  writes the data member float QSSGRenderLayer::FogOptions::density
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions7density', value,
      )

    @depthEnabled.SET
    def _setDepthEnabled(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGRenderLayer::FogOptions::depthEnabled'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('depthEnabled', value, bool)
      #  writes the data member bool
      #      QSSGRenderLayer::FogOptions::depthEnabled
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions12depthEnabled', value,
      )

    @depthBegin.SET
    def _setDepthBegin(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGRenderLayer::FogOptions::depthBegin'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('depthBegin', value, int, float)
      #  writes the data member float QSSGRenderLayer::FogOptions::depthBegin
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions10depthBegin', value,
      )

    @depthEnd.SET
    def _setDepthEnd(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGRenderLayer::FogOptions::depthEnd'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('depthEnd', value, int, float)
      #  writes the data member float QSSGRenderLayer::FogOptions::depthEnd
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions8depthEnd', value,
      )

    @depthCurve.SET
    def _setDepthCurve(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGRenderLayer::FogOptions::depthCurve'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('depthCurve', value, int, float)
      #  writes the data member float QSSGRenderLayer::FogOptions::depthCurve
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions10depthCurve', value,
      )

    @heightEnabled.SET
    def _setHeightEnabled(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGRenderLayer::FogOptions::heightEnabled'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('heightEnabled', value, bool)
      #  writes the data member bool
      #      QSSGRenderLayer::FogOptions::heightEnabled
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions13heightEnabled', value,
      )

    @heightMin.SET
    def _setHeightMin(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGRenderLayer::FogOptions::heightMin'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('heightMin', value, int, float)
      #  writes the data member float QSSGRenderLayer::FogOptions::heightMin
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions9heightMin', value,
      )

    @heightMax.SET
    def _setHeightMax(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGRenderLayer::FogOptions::heightMax'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('heightMax', value, int, float)
      #  writes the data member float QSSGRenderLayer::FogOptions::heightMax
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions9heightMax', value,
      )

    @heightCurve.SET
    def _setHeightCurve(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGRenderLayer::FogOptions::heightCurve'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('heightCurve', value, int, float)
      #  writes the data member float
      #      QSSGRenderLayer::FogOptions::heightCurve
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions11heightCurve', value,
      )

    @transmitEnabled.SET
    def _setTransmitEnabled(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGRenderLayer::FogOptions::transmitEnabled'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('transmitEnabled', value, bool)
      #  writes the data member bool
      #      QSSGRenderLayer::FogOptions::transmitEnabled
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions15transmitEnabled', value,
      )

    @transmitCurve.SET
    def _setTransmitCurve(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGRenderLayer::FogOptions::transmitCurve'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('transmitCurve', value, int, float)
      #  writes the data member float
      #      QSSGRenderLayer::FogOptions::transmitCurve
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer10FogOptions13transmitCurve', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FogOptions:
      """
      Gives a new QSSGRenderLayer::FogOptions made by Qt's copy constructor:
      a C++ QSSGRenderLayer::FogOptions of its own, which Python owns,
      holding what this one holds.
      """
      return QSSGRenderLayer.FogOptions(self)

    def __deepcopy__(self, memo: dict) -> FogOptions:
      """As '__copy__': C++ copies a QSSGRenderLayer::FogOptions whole."""
      return QSSGRenderLayer.FogOptions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderLayer::FogOptions::FogOptions()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderlayer-fogoptions.html#FogOptions
      """
      #  QSSGRenderLayer::FogOptions::FogOptions()
      self._noteCreation(
          QSSGRenderLayer.FogOptions, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN15QSSGRenderLayer10FogOptionsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderLayer.FogOptions) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderLayer::FogOptions::FogOptions(const
      QSSGRenderLayer::FogOptions &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderlayer-fogoptions.html#FogOptions

      Parameters
      ----------

      other : QSSGRenderLayer.FogOptions
        Passed on as a value: Qt reads the C++ QSSGRenderLayer::FogOptions,
        which stays Python's own.
      """
      #  QSSGRenderLayer::FogOptions::FogOptions(const
      #      QSSGRenderLayer::FogOptions &other)
      self._noteCreation(
          QSSGRenderLayer.FogOptions, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN15QSSGRenderLayer10FogOptionsC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class LightProbeSettings(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderLayer::LightProbeSettings: a plain Python
    object standing in front of one C++ QSSGRenderLayer::LightProbeSettings.

    C++ hands a QSSGRenderLayer::LightProbeSettings around as a copy, so
    every C++ QSSGRenderLayer::LightProbeSettings behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderLayer::LightProbeSettings yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRenderLayer::LightProbeSettings that Python can read are attributes,
    3 in all: 'probeExposure', 'probeHorizon', 'probeOrientationAngles'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderLayer::LightProbeSettings::~LightProbeSettings()': the
      destructor: Python removes its C++ QSSGRenderLayer::LightProbeSettings
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGRenderLayer::LightProbeSettings is created at the first
      use, not by 'QSSGRenderLayer::LightProbeSettings(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderLayer::LightProbeSettings back gives a
      copy the ritual made for Python, in a new cute
      QSSGRenderLayer::LightProbeSettings.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderLayer::LightProbeSettings'

    #  Qt's '~QSSGRenderLayer::LightProbeSettings()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGRenderLayer::LightProbeSettings
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QSSGRenderLayer18LightProbeSettingsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderLayer::LightProbeSettings, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    probeExposure = Field()
    probeHorizon = Field()
    probeOrientationAngles = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @probeExposure.GET
    def _getProbeExposure(self) -> float:
      """
      Reads Qt's data member 'float
      QSSGRenderLayer::LightProbeSettings::probeExposure'.
      """
      #  reads the data member float
      #      QSSGRenderLayer::LightProbeSettings::probeExposure
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer18LightProbeSettings13probeExposure',
      )

    @probeHorizon.GET
    def _getProbeHorizon(self) -> float:
      """
      Reads Qt's data member 'float
      QSSGRenderLayer::LightProbeSettings::probeHorizon'.
      """
      #  reads the data member float
      #      QSSGRenderLayer::LightProbeSettings::probeHorizon
      return self.uglySide.call(
          'ritual_get_15QSSGRenderLayer18LightProbeSettings12probeHorizon',
      )

    @probeOrientationAngles.GET
    def _getProbeOrientationAngles(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QSSGRenderLayer::LightProbeSettings::probeOrientationAngles' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QSSGRenderLayer::LightProbeSettings. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D
      #      QSSGRenderLayer::LightProbeSettings::probeOrientationAngles
      address = self.uglySide.call(
          'ritual_get_15QSSGRenderLayer18LightProbeSettings22probeOrientati'
          'onAngles',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @probeExposure.SET
    def _setProbeExposure(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGRenderLayer::LightProbeSettings::probeExposure'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('probeExposure', value, int, float)
      #  writes the data member float
      #      QSSGRenderLayer::LightProbeSettings::probeExposure
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer18LightProbeSettings13probeExposure',
          value,
      )

    @probeHorizon.SET
    def _setProbeHorizon(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGRenderLayer::LightProbeSettings::probeHorizon'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('probeHorizon', value, int, float)
      #  writes the data member float
      #      QSSGRenderLayer::LightProbeSettings::probeHorizon
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer18LightProbeSettings12probeHorizon',
          value,
      )

    @probeOrientationAngles.SET
    def _setProbeOrientationAngles(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QSSGRenderLayer::LightProbeSettings::probeOrientationAngles'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('probeOrientationAngles', value, QVector3D)
      #  writes the data member QVector3D
      #      QSSGRenderLayer::LightProbeSettings::probeOrientationAngles
      self.uglySide.call(
          'ritual_set_15QSSGRenderLayer18LightProbeSettings22probeOrientati'
          'onAngles',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LightProbeSettings:
      """
      Gives a new QSSGRenderLayer::LightProbeSettings made by Qt's copy
      constructor: a C++ QSSGRenderLayer::LightProbeSettings of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGRenderLayer.LightProbeSettings(self)

    def __deepcopy__(self, memo: dict) -> LightProbeSettings:
      """As '__copy__': C++ copies a QSSGRenderLayer::LightProbeSettings whole."""
      return QSSGRenderLayer.LightProbeSettings(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderLayer::LightProbeSettings::LightProbeSettings()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderlayer-lightprobesettings.html
      """
      #  QSSGRenderLayer::LightProbeSettings::LightProbeSettings()
      self._noteCreation(
          QSSGRenderLayer.LightProbeSettings, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN15QSSGRenderLayer18LightProbeSettingsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderLayer.LightProbeSettings) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderLayer::LightProbeSettings::LightProbeSettings(const
      QSSGRenderLayer::LightProbeSettings &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderlayer-lightprobesettings.html

      Parameters
      ----------

      other : QSSGRenderLayer.LightProbeSettings
        Passed on as a value: Qt reads the C++
        QSSGRenderLayer::LightProbeSettings, which stays Python's own.
      """
      #  QSSGRenderLayer::LightProbeSettings::LightProbeSettings(const
      #      QSSGRenderLayer::LightProbeSettings &other)
      self._noteCreation(
          QSSGRenderLayer.LightProbeSettings, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN15QSSGRenderLayer18LightProbeSettingsC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(AAQuality)
  def ssaaMultiplierForQuality(quality: AAQuality) -> float:
    """
    Calls Qt's 'float
    QSSGRenderLayer::ssaaMultiplierForQuality(QSSGRenderLayer::AAQuality
    quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderlayer.html#ssaaMultiplierForQuality

    Parameters
    ----------

    quality : AAQuality
      Passed on as its number.
    """
    #  float QSSGRenderLayer::ssaaMultiplierForQuality(QSSGRenderLayer::
    #      AAQuality quality)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN15QSSGRenderLayer24ssaaMultiplierForQualityENS_9AAQuality'
        'E',
        quality.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderLayer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderLayer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rootNode = Field()
  firstEffect = Field()
  renderData = Field()
  antialiasingMode = Field()
  antialiasingQuality = Field()
  currentAndLastJitter = Field()
  background = Field()
  clearColor = Field()
  m_layerDirtyFlags = Field()
  viewCount = Field()
  aoStrength = Field()
  aoDistance = Field()
  aoSoftness = Field()
  aoBias = Field()
  aoSamplerate = Field()
  aoDither = Field()
  aoEnabled = Field()
  lightProbe = Field()
  skyMaterial = Field()
  skyBoxCubeMap = Field()
  temporalAAMode = Field()
  temporalAAStrength = Field()
  ssaaMultiplier = Field()
  specularAAEnabled = Field()
  oitMethod = Field()
  oitMethodDirty = Field()
  oitNodeCount = Field()
  temporalAAIsActive = Field()
  progressiveAAIsActive = Field()
  tempAAPassIndex = Field()
  progAAPassIndex = Field()
  renderOverrides = Field()
  tonemapMode = Field()
  layerFlags = Field()
  skyBoxSrb = Field()
  skyBoxIsRgbe8 = Field()
  skyBoxIsSrgb = Field()
  skyboxBlurAmount = Field()
  gridEnabled = Field()
  gridScale = Field()
  gridFlags = Field()
  gridSrb = Field()
  scissorRect = Field()
  resourceLoaders = Field()
  debugMode = Field()
  wireframeMode = Field()
  drawDirectionalLightShadowBoxes = Field()
  drawPointLightShadowBoxes = Field()
  drawShadowCastingBounds = Field()
  drawShadowReceivingBounds = Field()
  drawCascades = Field()
  drawSceneCascadeIntersection = Field()
  disableShadowCameraUpdate = Field()
  drawCulledObjects = Field()
  lightmapSource = Field()
  importSceneNode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rootNode.GET
  def _getRootNode(self) -> Optional[QSSGRenderRoot]:
    """
    Reads Qt's data member 'QSSGRenderRoot * QSSGRenderLayer::rootNode'.
    """
    #  reads the data member QSSGRenderRoot * QSSGRenderLayer::rootNode
    address = self.uglySide.call('ritual_get_15QSSGRenderLayer8rootNode')
    from . import QSSGRenderRoot
    return QSSGRenderRoot._cuteAt(address)

  @firstEffect.GET
  def _getFirstEffect(self) -> Optional[QSSGRenderEffect]:
    """
    Reads Qt's data member 'QSSGRenderEffect * QSSGRenderLayer::firstEffect'.
    """
    #  reads the data member QSSGRenderEffect * QSSGRenderLayer::firstEffect
    address = self.uglySide.call('ritual_get_15QSSGRenderLayer11firstEffect')
    from . import QSSGRenderEffect
    return QSSGRenderEffect._cuteAt(address)

  @renderData.GET
  def _getRenderData(self) -> Optional[QSSGLayerRenderData]:
    """
    Reads Qt's data member 'QSSGLayerRenderData *
    QSSGRenderLayer::renderData'.
    """
    #  reads the data member QSSGLayerRenderData *
    #      QSSGRenderLayer::renderData
    address = self.uglySide.call('ritual_get_15QSSGRenderLayer10renderData')
    from . import QSSGLayerRenderData
    return QSSGLayerRenderData._cuteAt(address)

  @antialiasingMode.GET
  def _getAntialiasingMode(self) -> AAMode:
    """
    Reads Qt's data member 'QSSGRenderLayer::AAMode
    QSSGRenderLayer::antialiasingMode'.
    """
    #  reads the data member QSSGRenderLayer::AAMode
    #      QSSGRenderLayer::antialiasingMode
    return QSSGRenderLayer.AAMode(self.uglySide.call(
        'ritual_get_15QSSGRenderLayer16antialiasingMode',
    ))

  @antialiasingQuality.GET
  def _getAntialiasingQuality(self) -> AAQuality:
    """
    Reads Qt's data member 'QSSGRenderLayer::AAQuality
    QSSGRenderLayer::antialiasingQuality'.
    """
    #  reads the data member QSSGRenderLayer::AAQuality
    #      QSSGRenderLayer::antialiasingQuality
    return QSSGRenderLayer.AAQuality(self.uglySide.call(
        'ritual_get_15QSSGRenderLayer19antialiasingQuality',
    ))

  @currentAndLastJitter.GET
  def _getCurrentAndLastJitter(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D QSSGRenderLayer::currentAndLastJitter'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderLayer. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector4D QSSGRenderLayer::currentAndLastJitter
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderLayer20currentAndLastJitter',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @background.GET
  def _getBackground(self) -> Background:
    """
    Reads Qt's data member 'QSSGRenderLayer::Background
    QSSGRenderLayer::background'.
    """
    #  reads the data member QSSGRenderLayer::Background
    #      QSSGRenderLayer::background
    return QSSGRenderLayer.Background(self.uglySide.call(
        'ritual_get_15QSSGRenderLayer10background',
    ))

  @clearColor.GET
  def _getClearColor(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderLayer::clearColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRenderLayer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QSSGRenderLayer::clearColor
    address = self.uglySide.call('ritual_get_15QSSGRenderLayer10clearColor')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_layerDirtyFlags.GET
  def _getM_layerDirtyFlags(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderLayer::FlagT
    QSSGRenderLayer::m_layerDirtyFlags'.
    """
    #  reads the data member FlagT QSSGRenderLayer::m_layerDirtyFlags
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer17m_layerDirtyFlags',
    )

  @viewCount.GET
  def _getViewCount(self) -> int:
    """
    Reads Qt's data member 'quint8 QSSGRenderLayer::viewCount'.
    """
    #  reads the data member quint8 QSSGRenderLayer::viewCount
    return self.uglySide.call('ritual_get_15QSSGRenderLayer9viewCount')

  @aoStrength.GET
  def _getAoStrength(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLayer::aoStrength'.
    """
    #  reads the data member float QSSGRenderLayer::aoStrength
    return self.uglySide.call('ritual_get_15QSSGRenderLayer10aoStrength')

  @aoDistance.GET
  def _getAoDistance(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLayer::aoDistance'.
    """
    #  reads the data member float QSSGRenderLayer::aoDistance
    return self.uglySide.call('ritual_get_15QSSGRenderLayer10aoDistance')

  @aoSoftness.GET
  def _getAoSoftness(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLayer::aoSoftness'.
    """
    #  reads the data member float QSSGRenderLayer::aoSoftness
    return self.uglySide.call('ritual_get_15QSSGRenderLayer10aoSoftness')

  @aoBias.GET
  def _getAoBias(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLayer::aoBias'.
    """
    #  reads the data member float QSSGRenderLayer::aoBias
    return self.uglySide.call('ritual_get_15QSSGRenderLayer6aoBias')

  @aoSamplerate.GET
  def _getAoSamplerate(self) -> int:
    """
    Reads Qt's data member 'qint32 QSSGRenderLayer::aoSamplerate'.
    """
    #  reads the data member qint32 QSSGRenderLayer::aoSamplerate
    return self.uglySide.call('ritual_get_15QSSGRenderLayer12aoSamplerate')

  @aoDither.GET
  def _getAoDither(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::aoDither'.
    """
    #  reads the data member bool QSSGRenderLayer::aoDither
    return self.uglySide.call('ritual_get_15QSSGRenderLayer8aoDither')

  @aoEnabled.GET
  def _getAoEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::aoEnabled'.
    """
    #  reads the data member bool QSSGRenderLayer::aoEnabled
    return self.uglySide.call('ritual_get_15QSSGRenderLayer9aoEnabled')

  @lightProbe.GET
  def _getLightProbe(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage * QSSGRenderLayer::lightProbe'.
    """
    #  reads the data member QSSGRenderImage * QSSGRenderLayer::lightProbe
    address = self.uglySide.call('ritual_get_15QSSGRenderLayer10lightProbe')
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @skyMaterial.GET
  def _getSkyMaterial(self) -> Optional[QSSGRenderSkyMaterial]:
    """
    Reads Qt's data member 'QSSGRenderSkyMaterial *
    QSSGRenderLayer::skyMaterial'.
    """
    #  reads the data member QSSGRenderSkyMaterial *
    #      QSSGRenderLayer::skyMaterial
    address = self.uglySide.call('ritual_get_15QSSGRenderLayer11skyMaterial')
    from . import QSSGRenderSkyMaterial
    return QSSGRenderSkyMaterial._cuteAt(address)

  @skyBoxCubeMap.GET
  def _getSkyBoxCubeMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderLayer::skyBoxCubeMap'.
    """
    #  reads the data member QSSGRenderImage * QSSGRenderLayer::skyBoxCubeMap
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderLayer13skyBoxCubeMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @temporalAAMode.GET
  def _getTemporalAAMode(self) -> TAAMode:
    """
    Reads Qt's data member 'QSSGRenderLayer::TAAMode
    QSSGRenderLayer::temporalAAMode'.
    """
    #  reads the data member TAAMode QSSGRenderLayer::temporalAAMode
    return QSSGRenderLayer.TAAMode(self.uglySide.call(
        'ritual_get_15QSSGRenderLayer14temporalAAMode',
    ))

  @temporalAAStrength.GET
  def _getTemporalAAStrength(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLayer::temporalAAStrength'.
    """
    #  reads the data member float QSSGRenderLayer::temporalAAStrength
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer18temporalAAStrength',
    )

  @ssaaMultiplier.GET
  def _getSsaaMultiplier(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLayer::ssaaMultiplier'.
    """
    #  reads the data member float QSSGRenderLayer::ssaaMultiplier
    return self.uglySide.call('ritual_get_15QSSGRenderLayer14ssaaMultiplier')

  @specularAAEnabled.GET
  def _getSpecularAAEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::specularAAEnabled'.
    """
    #  reads the data member bool QSSGRenderLayer::specularAAEnabled
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer17specularAAEnabled',
    )

  @oitMethod.GET
  def _getOitMethod(self) -> OITMethod:
    """
    Reads Qt's data member 'QSSGRenderLayer::OITMethod
    QSSGRenderLayer::oitMethod'.
    """
    #  reads the data member OITMethod QSSGRenderLayer::oitMethod
    return QSSGRenderLayer.OITMethod(self.uglySide.call(
        'ritual_get_15QSSGRenderLayer9oitMethod',
    ))

  @oitMethodDirty.GET
  def _getOitMethodDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::oitMethodDirty'.
    """
    #  reads the data member bool QSSGRenderLayer::oitMethodDirty
    return self.uglySide.call('ritual_get_15QSSGRenderLayer14oitMethodDirty')

  @oitNodeCount.GET
  def _getOitNodeCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderLayer::oitNodeCount'.
    """
    #  reads the data member int QSSGRenderLayer::oitNodeCount
    return self.uglySide.call('ritual_get_15QSSGRenderLayer12oitNodeCount')

  @temporalAAIsActive.GET
  def _getTemporalAAIsActive(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::temporalAAIsActive'.
    """
    #  reads the data member bool QSSGRenderLayer::temporalAAIsActive
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer18temporalAAIsActive',
    )

  @progressiveAAIsActive.GET
  def _getProgressiveAAIsActive(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::progressiveAAIsActive'.
    """
    #  reads the data member bool QSSGRenderLayer::progressiveAAIsActive
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer21progressiveAAIsActive',
    )

  @tempAAPassIndex.GET
  def _getTempAAPassIndex(self) -> int:
    """
    Reads Qt's data member 'uint QSSGRenderLayer::tempAAPassIndex'.
    """
    #  reads the data member uint QSSGRenderLayer::tempAAPassIndex
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer15tempAAPassIndex',
    )

  @progAAPassIndex.GET
  def _getProgAAPassIndex(self) -> int:
    """
    Reads Qt's data member 'uint QSSGRenderLayer::progAAPassIndex'.
    """
    #  reads the data member uint QSSGRenderLayer::progAAPassIndex
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer15progAAPassIndex',
    )

  @renderOverrides.GET
  def _getRenderOverrides(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderLayer::RenderOverridesT
    QSSGRenderLayer::renderOverrides'.
    """
    #  reads the data member RenderOverridesT
    #      QSSGRenderLayer::renderOverrides
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer15renderOverrides',
    )

  @tonemapMode.GET
  def _getTonemapMode(self) -> TonemapMode:
    """
    Reads Qt's data member 'QSSGRenderLayer::TonemapMode
    QSSGRenderLayer::tonemapMode'.
    """
    #  reads the data member TonemapMode QSSGRenderLayer::tonemapMode
    return QSSGRenderLayer.TonemapMode(self.uglySide.call(
        'ritual_get_15QSSGRenderLayer11tonemapMode',
    ))

  @layerFlags.GET
  def _getLayerFlags(self) -> LayerFlags:
    """
    Reads Qt's data member 'QSSGRenderLayer::LayerFlags
    QSSGRenderLayer::layerFlags'.
    """
    #  reads the data member LayerFlags QSSGRenderLayer::layerFlags
    return QSSGRenderLayer.LayerFlags(self.uglySide.call(
        'ritual_get_15QSSGRenderLayer10layerFlags',
    ))

  @skyBoxSrb.GET
  def _getSkyBoxSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QSSGRenderLayer::skyBoxSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QSSGRenderLayer::skyBoxSrb
    address = self.uglySide.call('ritual_get_15QSSGRenderLayer9skyBoxSrb')
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @skyBoxIsRgbe8.GET
  def _getSkyBoxIsRgbe8(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::skyBoxIsRgbe8'.
    """
    #  reads the data member bool QSSGRenderLayer::skyBoxIsRgbe8
    return self.uglySide.call('ritual_get_15QSSGRenderLayer13skyBoxIsRgbe8')

  @skyBoxIsSrgb.GET
  def _getSkyBoxIsSrgb(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::skyBoxIsSrgb'.
    """
    #  reads the data member bool QSSGRenderLayer::skyBoxIsSrgb
    return self.uglySide.call('ritual_get_15QSSGRenderLayer12skyBoxIsSrgb')

  @skyboxBlurAmount.GET
  def _getSkyboxBlurAmount(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLayer::skyboxBlurAmount'.
    """
    #  reads the data member float QSSGRenderLayer::skyboxBlurAmount
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer16skyboxBlurAmount',
    )

  @gridEnabled.GET
  def _getGridEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::gridEnabled'.
    """
    #  reads the data member bool QSSGRenderLayer::gridEnabled
    return self.uglySide.call('ritual_get_15QSSGRenderLayer11gridEnabled')

  @gridScale.GET
  def _getGridScale(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderLayer::gridScale'.
    """
    #  reads the data member float QSSGRenderLayer::gridScale
    return self.uglySide.call('ritual_get_15QSSGRenderLayer9gridScale')

  @gridFlags.GET
  def _getGridFlags(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderLayer::gridFlags'.
    """
    #  reads the data member quint32 QSSGRenderLayer::gridFlags
    return self.uglySide.call('ritual_get_15QSSGRenderLayer9gridFlags')

  @gridSrb.GET
  def _getGridSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QSSGRenderLayer::gridSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QSSGRenderLayer::gridSrb
    address = self.uglySide.call('ritual_get_15QSSGRenderLayer7gridSrb')
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @scissorRect.GET
  def _getScissorRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QSSGRenderLayer::scissorRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRenderLayer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QSSGRenderLayer::scissorRect
    address = self.uglySide.call('ritual_get_15QSSGRenderLayer11scissorRect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @resourceLoaders.GET
  def _getResourceLoaders(self) -> QList[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QVector<QSSGRenderGraphObject *>
    QSSGRenderLayer::resourceLoaders' in place: what it gives stands for the
    member itself, and a change made through it changes this QSSGRenderLayer.
    It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGRenderGraphObject *>
    #      QSSGRenderLayer::resourceLoaders
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderLayer15resourceLoaders',
    )
    return QList[QSSGRenderGraphObject]._cuteInside(address, self)

  @debugMode.GET
  def _getDebugMode(self) -> MaterialDebugMode:
    """
    Reads Qt's data member 'QSSGRenderLayer::MaterialDebugMode
    QSSGRenderLayer::debugMode'.
    """
    #  reads the data member MaterialDebugMode QSSGRenderLayer::debugMode
    return QSSGRenderLayer.MaterialDebugMode(self.uglySide.call(
        'ritual_get_15QSSGRenderLayer9debugMode',
    ))

  @wireframeMode.GET
  def _getWireframeMode(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::wireframeMode'.
    """
    #  reads the data member bool QSSGRenderLayer::wireframeMode
    return self.uglySide.call('ritual_get_15QSSGRenderLayer13wireframeMode')

  @drawDirectionalLightShadowBoxes.GET
  def _getDrawDirectionalLightShadowBoxes(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderLayer::drawDirectionalLightShadowBoxes'.
    """
    #  reads the data member bool
    #      QSSGRenderLayer::drawDirectionalLightShadowBoxes
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer31drawDirectionalLightShadowBoxes',
    )

  @drawPointLightShadowBoxes.GET
  def _getDrawPointLightShadowBoxes(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::drawPointLightShadowBoxes'.
    """
    #  reads the data member bool QSSGRenderLayer::drawPointLightShadowBoxes
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer25drawPointLightShadowBoxes',
    )

  @drawShadowCastingBounds.GET
  def _getDrawShadowCastingBounds(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::drawShadowCastingBounds'.
    """
    #  reads the data member bool QSSGRenderLayer::drawShadowCastingBounds
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer23drawShadowCastingBounds',
    )

  @drawShadowReceivingBounds.GET
  def _getDrawShadowReceivingBounds(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::drawShadowReceivingBounds'.
    """
    #  reads the data member bool QSSGRenderLayer::drawShadowReceivingBounds
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer25drawShadowReceivingBounds',
    )

  @drawCascades.GET
  def _getDrawCascades(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::drawCascades'.
    """
    #  reads the data member bool QSSGRenderLayer::drawCascades
    return self.uglySide.call('ritual_get_15QSSGRenderLayer12drawCascades')

  @drawSceneCascadeIntersection.GET
  def _getDrawSceneCascadeIntersection(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderLayer::drawSceneCascadeIntersection'.
    """
    #  reads the data member bool
    #      QSSGRenderLayer::drawSceneCascadeIntersection
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer28drawSceneCascadeIntersection',
    )

  @disableShadowCameraUpdate.GET
  def _getDisableShadowCameraUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::disableShadowCameraUpdate'.
    """
    #  reads the data member bool QSSGRenderLayer::disableShadowCameraUpdate
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer25disableShadowCameraUpdate',
    )

  @drawCulledObjects.GET
  def _getDrawCulledObjects(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderLayer::drawCulledObjects'.
    """
    #  reads the data member bool QSSGRenderLayer::drawCulledObjects
    return self.uglySide.call(
        'ritual_get_15QSSGRenderLayer17drawCulledObjects',
    )

  @lightmapSource.GET
  def _getLightmapSource(self) -> str:
    """
    Reads Qt's data member 'QString QSSGRenderLayer::lightmapSource'.
    """
    #  reads the data member QString QSSGRenderLayer::lightmapSource
    return self.uglySide.call('ritual_get_15QSSGRenderLayer14lightmapSource')

  @importSceneNode.GET
  def _getImportSceneNode(self) -> Optional[QSSGRenderNode]:
    """
    Reads Qt's data member 'QSSGRenderNode *
    QSSGRenderLayer::importSceneNode'.
    """
    #  reads the data member QSSGRenderNode *
    #      QSSGRenderLayer::importSceneNode
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderLayer15importSceneNode',
    )
    return QSSGRenderNode._cuteAt(address)

  @overload(DirtyFlag)
  def isDirty(self, dirtyFlag: DirtyFlag) -> bool:
    """
    Calls Qt's 'bool QSSGRenderLayer::isDirty(DirtyFlag dirtyFlag) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlayer.html#isDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  bool QSSGRenderLayer::isDirty(DirtyFlag dirtyFlag) const
    return self.uglySide.call(
        'ritual_ZNK15QSSGRenderLayer7isDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  def ssaoEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderLayer::ssaoEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlayer.html#ssaoEnabled
    """
    #  bool QSSGRenderLayer::ssaoEnabled() const
    return self.uglySide.call('ritual_ZNK15QSSGRenderLayer11ssaoEnabledEv')

  @overload(QSSGRenderEffect)
  @overload(NoneType)
  def hasEffect(self, inEffect: Optional[QSSGRenderEffect]) -> bool:
    """
    Calls Qt's 'bool QSSGRenderLayer::hasEffect(QSSGRenderEffect *inEffect)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlayer.html#hasEffect

    Parameters
    ----------

    inEffect : Optional[QSSGRenderEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSSGRenderLayer::hasEffect(QSSGRenderEffect *inEffect) const
    return self.uglySide.call(
        'ritual_ZNK15QSSGRenderLayer9hasEffectEP16QSSGRenderEffect',
        self._addressOf(inEffect),
    )

  def isMsaaEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderLayer::isMsaaEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlayer.html#isMsaaEnabled
    """
    #  bool QSSGRenderLayer::isMsaaEnabled() const
    return self.uglySide.call('ritual_ZNK15QSSGRenderLayer13isMsaaEnabledEv')

  def isSsaaEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderLayer::isSsaaEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlayer.html#isSsaaEnabled
    """
    #  bool QSSGRenderLayer::isSsaaEnabled() const
    return self.uglySide.call('ritual_ZNK15QSSGRenderLayer13isSsaaEnabledEv')

  def isProgressiveAAEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderLayer::isProgressiveAAEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderlayer.html#isProgressiveAAEnabled
    """
    #  bool QSSGRenderLayer::isProgressiveAAEnabled() const
    return self.uglySide.call(
        'ritual_ZNK15QSSGRenderLayer22isProgressiveAAEnabledEv',
    )

  def isTemporalAAEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderLayer::isTemporalAAEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderlayer.html#isTemporalAAEnabled
    """
    #  bool QSSGRenderLayer::isTemporalAAEnabled() const
    return self.uglySide.call(
        'ritual_ZNK15QSSGRenderLayer19isTemporalAAEnabledEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rootNode.SET
  def _setRootNode(self, value: QSSGRenderRoot) -> None:
    """
    Writes Qt's data member 'QSSGRenderRoot * QSSGRenderLayer::rootNode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderRoot
    if not isinstance(value, (QSSGRenderRoot, NoneType)):
      raise TypeException('rootNode', value, QSSGRenderRoot, NoneType)
    #  writes the data member QSSGRenderRoot * QSSGRenderLayer::rootNode
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer8rootNode', self._addressOf(value),
    )

  @firstEffect.SET
  def _setFirstEffect(self, value: QSSGRenderEffect) -> None:
    """
    Writes Qt's data member 'QSSGRenderEffect *
    QSSGRenderLayer::firstEffect'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderEffect
    if not isinstance(value, (QSSGRenderEffect, NoneType)):
      raise TypeException('firstEffect', value, QSSGRenderEffect, NoneType)
    #  writes the data member QSSGRenderEffect * QSSGRenderLayer::firstEffect
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer11firstEffect', self._addressOf(value),
    )

  @renderData.SET
  def _setRenderData(self, value: QSSGLayerRenderData) -> None:
    """
    Writes Qt's data member 'QSSGLayerRenderData *
    QSSGRenderLayer::renderData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGLayerRenderData
    if not isinstance(value, (QSSGLayerRenderData, NoneType)):
      raise TypeException('renderData', value, QSSGLayerRenderData, NoneType)
    #  writes the data member QSSGLayerRenderData *
    #      QSSGRenderLayer::renderData
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer10renderData', self._addressOf(value),
    )

  @antialiasingMode.SET
  def _setAntialiasingMode(self, value: AAMode) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::AAMode
    QSSGRenderLayer::antialiasingMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLayer.AAMode):
      raise TypeException('antialiasingMode', value, QSSGRenderLayer.AAMode)
    #  writes the data member QSSGRenderLayer::AAMode
    #      QSSGRenderLayer::antialiasingMode
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer16antialiasingMode', value.value,
    )

  @antialiasingQuality.SET
  def _setAntialiasingQuality(self, value: AAQuality) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::AAQuality
    QSSGRenderLayer::antialiasingQuality'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLayer.AAQuality):
      raise TypeException(
          'antialiasingQuality', value, QSSGRenderLayer.AAQuality)
    #  writes the data member QSSGRenderLayer::AAQuality
    #      QSSGRenderLayer::antialiasingQuality
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer19antialiasingQuality', value.value,
    )

  @currentAndLastJitter.SET
  def _setCurrentAndLastJitter(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D
    QSSGRenderLayer::currentAndLastJitter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('currentAndLastJitter', value, QVector4D)
    #  writes the data member QVector4D QSSGRenderLayer::currentAndLastJitter
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer20currentAndLastJitter',
        self._valueOf(value),
    )

  @background.SET
  def _setBackground(self, value: Background) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::Background
    QSSGRenderLayer::background'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLayer.Background):
      raise TypeException('background', value, QSSGRenderLayer.Background)
    #  writes the data member QSSGRenderLayer::Background
    #      QSSGRenderLayer::background
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer10background', value.value,
    )

  @clearColor.SET
  def _setClearColor(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderLayer::clearColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('clearColor', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderLayer::clearColor
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer10clearColor', self._valueOf(value),
    )

  @m_layerDirtyFlags.SET
  def _setM_layerDirtyFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::FlagT
    QSSGRenderLayer::m_layerDirtyFlags'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layerDirtyFlags', value, int)
    #  writes the data member FlagT QSSGRenderLayer::m_layerDirtyFlags
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer17m_layerDirtyFlags', value,
    )

  @viewCount.SET
  def _setViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QSSGRenderLayer::viewCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('viewCount', value, int)
    #  writes the data member quint8 QSSGRenderLayer::viewCount
    self.uglySide.call('ritual_set_15QSSGRenderLayer9viewCount', value)

  @aoStrength.SET
  def _setAoStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLayer::aoStrength'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('aoStrength', value, int, float)
    #  writes the data member float QSSGRenderLayer::aoStrength
    self.uglySide.call('ritual_set_15QSSGRenderLayer10aoStrength', value)

  @aoDistance.SET
  def _setAoDistance(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLayer::aoDistance'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('aoDistance', value, int, float)
    #  writes the data member float QSSGRenderLayer::aoDistance
    self.uglySide.call('ritual_set_15QSSGRenderLayer10aoDistance', value)

  @aoSoftness.SET
  def _setAoSoftness(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLayer::aoSoftness'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('aoSoftness', value, int, float)
    #  writes the data member float QSSGRenderLayer::aoSoftness
    self.uglySide.call('ritual_set_15QSSGRenderLayer10aoSoftness', value)

  @aoBias.SET
  def _setAoBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLayer::aoBias'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('aoBias', value, int, float)
    #  writes the data member float QSSGRenderLayer::aoBias
    self.uglySide.call('ritual_set_15QSSGRenderLayer6aoBias', value)

  @aoSamplerate.SET
  def _setAoSamplerate(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QSSGRenderLayer::aoSamplerate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('aoSamplerate', value, int)
    #  writes the data member qint32 QSSGRenderLayer::aoSamplerate
    self.uglySide.call('ritual_set_15QSSGRenderLayer12aoSamplerate', value)

  @aoDither.SET
  def _setAoDither(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::aoDither'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('aoDither', value, bool)
    #  writes the data member bool QSSGRenderLayer::aoDither
    self.uglySide.call('ritual_set_15QSSGRenderLayer8aoDither', value)

  @aoEnabled.SET
  def _setAoEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::aoEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('aoEnabled', value, bool)
    #  writes the data member bool QSSGRenderLayer::aoEnabled
    self.uglySide.call('ritual_set_15QSSGRenderLayer9aoEnabled', value)

  @lightProbe.SET
  def _setLightProbe(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage * QSSGRenderLayer::lightProbe'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('lightProbe', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage * QSSGRenderLayer::lightProbe
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer10lightProbe', self._addressOf(value),
    )

  @skyMaterial.SET
  def _setSkyMaterial(self, value: QSSGRenderSkyMaterial) -> None:
    """
    Writes Qt's data member 'QSSGRenderSkyMaterial *
    QSSGRenderLayer::skyMaterial'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderSkyMaterial
    if not isinstance(value, (QSSGRenderSkyMaterial, NoneType)):
      raise TypeException(
          'skyMaterial', value, QSSGRenderSkyMaterial, NoneType)
    #  writes the data member QSSGRenderSkyMaterial *
    #      QSSGRenderLayer::skyMaterial
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer11skyMaterial', self._addressOf(value),
    )

  @skyBoxCubeMap.SET
  def _setSkyBoxCubeMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderLayer::skyBoxCubeMap'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('skyBoxCubeMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderLayer::skyBoxCubeMap
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer13skyBoxCubeMap',
        self._addressOf(value),
    )

  @temporalAAMode.SET
  def _setTemporalAAMode(self, value: TAAMode) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::TAAMode
    QSSGRenderLayer::temporalAAMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLayer.TAAMode):
      raise TypeException('temporalAAMode', value, QSSGRenderLayer.TAAMode)
    #  writes the data member TAAMode QSSGRenderLayer::temporalAAMode
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer14temporalAAMode', value.value,
    )

  @temporalAAStrength.SET
  def _setTemporalAAStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLayer::temporalAAStrength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('temporalAAStrength', value, int, float)
    #  writes the data member float QSSGRenderLayer::temporalAAStrength
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer18temporalAAStrength', value,
    )

  @ssaaMultiplier.SET
  def _setSsaaMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLayer::ssaaMultiplier'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ssaaMultiplier', value, int, float)
    #  writes the data member float QSSGRenderLayer::ssaaMultiplier
    self.uglySide.call('ritual_set_15QSSGRenderLayer14ssaaMultiplier', value)

  @specularAAEnabled.SET
  def _setSpecularAAEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::specularAAEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('specularAAEnabled', value, bool)
    #  writes the data member bool QSSGRenderLayer::specularAAEnabled
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer17specularAAEnabled', value,
    )

  @oitMethod.SET
  def _setOitMethod(self, value: OITMethod) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::OITMethod
    QSSGRenderLayer::oitMethod'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLayer.OITMethod):
      raise TypeException('oitMethod', value, QSSGRenderLayer.OITMethod)
    #  writes the data member OITMethod QSSGRenderLayer::oitMethod
    self.uglySide.call('ritual_set_15QSSGRenderLayer9oitMethod', value.value)

  @oitMethodDirty.SET
  def _setOitMethodDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::oitMethodDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('oitMethodDirty', value, bool)
    #  writes the data member bool QSSGRenderLayer::oitMethodDirty
    self.uglySide.call('ritual_set_15QSSGRenderLayer14oitMethodDirty', value)

  @oitNodeCount.SET
  def _setOitNodeCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderLayer::oitNodeCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('oitNodeCount', value, int)
    #  writes the data member int QSSGRenderLayer::oitNodeCount
    self.uglySide.call('ritual_set_15QSSGRenderLayer12oitNodeCount', value)

  @temporalAAIsActive.SET
  def _setTemporalAAIsActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::temporalAAIsActive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('temporalAAIsActive', value, bool)
    #  writes the data member bool QSSGRenderLayer::temporalAAIsActive
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer18temporalAAIsActive', value,
    )

  @progressiveAAIsActive.SET
  def _setProgressiveAAIsActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::progressiveAAIsActive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('progressiveAAIsActive', value, bool)
    #  writes the data member bool QSSGRenderLayer::progressiveAAIsActive
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer21progressiveAAIsActive', value,
    )

  @tempAAPassIndex.SET
  def _setTempAAPassIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSSGRenderLayer::tempAAPassIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tempAAPassIndex', value, int)
    #  writes the data member uint QSSGRenderLayer::tempAAPassIndex
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer15tempAAPassIndex', value,
    )

  @progAAPassIndex.SET
  def _setProgAAPassIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSSGRenderLayer::progAAPassIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('progAAPassIndex', value, int)
    #  writes the data member uint QSSGRenderLayer::progAAPassIndex
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer15progAAPassIndex', value,
    )

  @renderOverrides.SET
  def _setRenderOverrides(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::RenderOverridesT
    QSSGRenderLayer::renderOverrides'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('renderOverrides', value, int)
    #  writes the data member RenderOverridesT
    #      QSSGRenderLayer::renderOverrides
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer15renderOverrides', value,
    )

  @tonemapMode.SET
  def _setTonemapMode(self, value: TonemapMode) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::TonemapMode
    QSSGRenderLayer::tonemapMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLayer.TonemapMode):
      raise TypeException('tonemapMode', value, QSSGRenderLayer.TonemapMode)
    #  writes the data member TonemapMode QSSGRenderLayer::tonemapMode
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer11tonemapMode', value.value,
    )

  @layerFlags.SET
  def _setLayerFlags(self, value: LayerFlags) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::LayerFlags
    QSSGRenderLayer::layerFlags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLayer.LayerFlags):
      raise TypeException('layerFlags', value, QSSGRenderLayer.LayerFlags)
    #  writes the data member LayerFlags QSSGRenderLayer::layerFlags
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer10layerFlags', value.value,
    )

  @skyBoxSrb.SET
  def _setSkyBoxSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QSSGRenderLayer::skyBoxSrb'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'skyBoxSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QSSGRenderLayer::skyBoxSrb
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer9skyBoxSrb', self._addressOf(value),
    )

  @skyBoxIsRgbe8.SET
  def _setSkyBoxIsRgbe8(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::skyBoxIsRgbe8'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('skyBoxIsRgbe8', value, bool)
    #  writes the data member bool QSSGRenderLayer::skyBoxIsRgbe8
    self.uglySide.call('ritual_set_15QSSGRenderLayer13skyBoxIsRgbe8', value)

  @skyBoxIsSrgb.SET
  def _setSkyBoxIsSrgb(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::skyBoxIsSrgb'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('skyBoxIsSrgb', value, bool)
    #  writes the data member bool QSSGRenderLayer::skyBoxIsSrgb
    self.uglySide.call('ritual_set_15QSSGRenderLayer12skyBoxIsSrgb', value)

  @skyboxBlurAmount.SET
  def _setSkyboxBlurAmount(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLayer::skyboxBlurAmount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('skyboxBlurAmount', value, int, float)
    #  writes the data member float QSSGRenderLayer::skyboxBlurAmount
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer16skyboxBlurAmount', value,
    )

  @gridEnabled.SET
  def _setGridEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::gridEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('gridEnabled', value, bool)
    #  writes the data member bool QSSGRenderLayer::gridEnabled
    self.uglySide.call('ritual_set_15QSSGRenderLayer11gridEnabled', value)

  @gridScale.SET
  def _setGridScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderLayer::gridScale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('gridScale', value, int, float)
    #  writes the data member float QSSGRenderLayer::gridScale
    self.uglySide.call('ritual_set_15QSSGRenderLayer9gridScale', value)

  @gridFlags.SET
  def _setGridFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderLayer::gridFlags'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gridFlags', value, int)
    #  writes the data member quint32 QSSGRenderLayer::gridFlags
    self.uglySide.call('ritual_set_15QSSGRenderLayer9gridFlags', value)

  @gridSrb.SET
  def _setGridSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QSSGRenderLayer::gridSrb'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'gridSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QSSGRenderLayer::gridSrb
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer7gridSrb', self._addressOf(value),
    )

  @scissorRect.SET
  def _setScissorRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QSSGRenderLayer::scissorRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('scissorRect', value, QRect)
    #  writes the data member QRect QSSGRenderLayer::scissorRect
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer11scissorRect', self._valueOf(value),
    )

  @resourceLoaders.SET
  def _setResourceLoaders(self, value: QList[QSSGRenderGraphObject]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderGraphObject *>
    QSSGRenderLayer::resourceLoaders'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderGraphObject](value)
    if not isinstance(value, QList[QSSGRenderGraphObject]):
      raise TypeException(
          'resourceLoaders', value, QList[QSSGRenderGraphObject])
    #  writes the data member QVector<QSSGRenderGraphObject *>
    #      QSSGRenderLayer::resourceLoaders
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer15resourceLoaders',
        self._valueOf(value),
    )

  @debugMode.SET
  def _setDebugMode(self, value: MaterialDebugMode) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::MaterialDebugMode
    QSSGRenderLayer::debugMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLayer.MaterialDebugMode):
      raise TypeException(
          'debugMode', value, QSSGRenderLayer.MaterialDebugMode)
    #  writes the data member MaterialDebugMode QSSGRenderLayer::debugMode
    self.uglySide.call('ritual_set_15QSSGRenderLayer9debugMode', value.value)

  @wireframeMode.SET
  def _setWireframeMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::wireframeMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wireframeMode', value, bool)
    #  writes the data member bool QSSGRenderLayer::wireframeMode
    self.uglySide.call('ritual_set_15QSSGRenderLayer13wireframeMode', value)

  @drawDirectionalLightShadowBoxes.SET
  def _setDrawDirectionalLightShadowBoxes(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderLayer::drawDirectionalLightShadowBoxes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawDirectionalLightShadowBoxes', value, bool)
    #  writes the data member bool
    #      QSSGRenderLayer::drawDirectionalLightShadowBoxes
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer31drawDirectionalLightShadowBoxes',
        value,
    )

  @drawPointLightShadowBoxes.SET
  def _setDrawPointLightShadowBoxes(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderLayer::drawPointLightShadowBoxes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawPointLightShadowBoxes', value, bool)
    #  writes the data member bool QSSGRenderLayer::drawPointLightShadowBoxes
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer25drawPointLightShadowBoxes', value,
    )

  @drawShadowCastingBounds.SET
  def _setDrawShadowCastingBounds(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::drawShadowCastingBounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawShadowCastingBounds', value, bool)
    #  writes the data member bool QSSGRenderLayer::drawShadowCastingBounds
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer23drawShadowCastingBounds', value,
    )

  @drawShadowReceivingBounds.SET
  def _setDrawShadowReceivingBounds(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderLayer::drawShadowReceivingBounds'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawShadowReceivingBounds', value, bool)
    #  writes the data member bool QSSGRenderLayer::drawShadowReceivingBounds
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer25drawShadowReceivingBounds', value,
    )

  @drawCascades.SET
  def _setDrawCascades(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::drawCascades'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawCascades', value, bool)
    #  writes the data member bool QSSGRenderLayer::drawCascades
    self.uglySide.call('ritual_set_15QSSGRenderLayer12drawCascades', value)

  @drawSceneCascadeIntersection.SET
  def _setDrawSceneCascadeIntersection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderLayer::drawSceneCascadeIntersection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawSceneCascadeIntersection', value, bool)
    #  writes the data member bool
    #      QSSGRenderLayer::drawSceneCascadeIntersection
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer28drawSceneCascadeIntersection', value,
    )

  @disableShadowCameraUpdate.SET
  def _setDisableShadowCameraUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderLayer::disableShadowCameraUpdate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('disableShadowCameraUpdate', value, bool)
    #  writes the data member bool QSSGRenderLayer::disableShadowCameraUpdate
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer25disableShadowCameraUpdate', value,
    )

  @drawCulledObjects.SET
  def _setDrawCulledObjects(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderLayer::drawCulledObjects'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawCulledObjects', value, bool)
    #  writes the data member bool QSSGRenderLayer::drawCulledObjects
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer17drawCulledObjects', value,
    )

  @lightmapSource.SET
  def _setLightmapSource(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGRenderLayer::lightmapSource'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('lightmapSource', value, str)
    #  writes the data member QString QSSGRenderLayer::lightmapSource
    self.uglySide.call('ritual_set_15QSSGRenderLayer14lightmapSource', value)

  @importSceneNode.SET
  def _setImportSceneNode(self, value: QSSGRenderNode) -> None:
    """
    Writes Qt's data member 'QSSGRenderNode *
    QSSGRenderLayer::importSceneNode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderNode, NoneType)):
      raise TypeException('importSceneNode', value, QSSGRenderNode, NoneType)
    #  writes the data member QSSGRenderNode *
    #      QSSGRenderLayer::importSceneNode
    self.uglySide.call(
        'ritual_set_15QSSGRenderLayer15importSceneNode',
        self._addressOf(value),
    )

  @overload(QVector3D)
  def setProbeOrientation(self, angles: QVector3D) -> None:
    """
    Calls Qt's 'void QSSGRenderLayer::setProbeOrientation(const QVector3D
    &angles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderlayer.html#setProbeOrientation

    Parameters
    ----------

    angles : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QSSGRenderLayer::setProbeOrientation(const QVector3D &angles)
    self.uglySide.call(
        'ritual_ZN15QSSGRenderLayer19setProbeOrientationERK9QVector3D',
        self._valueOf(angles),
    )

  @overload(QSSGRenderNode)
  def setImportScene(self, rootNode: QSSGRenderNode) -> None:
    """
    Calls Qt's 'void QSSGRenderLayer::setImportScene(QSSGRenderNode
    &rootNode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderlayer.html#setImportScene

    Parameters
    ----------

    rootNode : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderLayer::setImportScene(QSSGRenderNode &rootNode)
    self.uglySide.call(
        'ritual_ZN15QSSGRenderLayer14setImportSceneER14QSSGRenderNode',
        self._addressOf(rootNode),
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
    Notes what was given, for Qt's 'QSSGRenderLayer::QSSGRenderLayer()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderlayer.html#QSSGRenderLayer
    """
    #  QSSGRenderLayer::QSSGRenderLayer()
    self._noteCreation(QSSGRenderLayer, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN15QSSGRenderLayerC1Ev',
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
    Calls Qt's 'void QSSGRenderLayer::markDirty(DirtyFlag dirtyFlag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlayer.html#markDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderLayer::markDirty(DirtyFlag dirtyFlag)
    self.uglySide.call(
        'ritual_ZN15QSSGRenderLayer9markDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  @overload(DirtyFlag)
  def clearDirty(self, dirtyFlag: DirtyFlag) -> None:
    """
    Calls Qt's 'void QSSGRenderLayer::clearDirty(DirtyFlag dirtyFlag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlayer.html#clearDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderLayer::clearDirty(DirtyFlag dirtyFlag)
    self.uglySide.call(
        'ritual_ZN15QSSGRenderLayer10clearDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  @overload(QSSGRenderRoot)
  @overload(NoneType)
  def ref(self, inRootNode: Optional[QSSGRenderRoot]) -> None:
    """
    Calls Qt's 'void QSSGRenderLayer::ref(QSSGRenderRoot *inRootNode)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlayer.html#ref

    Parameters
    ----------

    inRootNode : Optional[QSSGRenderRoot]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRenderLayer::ref(QSSGRenderRoot *inRootNode)
    self.uglySide.call(
        'ritual_ZN15QSSGRenderLayer3refEP14QSSGRenderRoot',
        self._addressOf(inRootNode),
    )

  @overload(QSSGRenderEffect)
  def addEffect(self, inEffect: QSSGRenderEffect) -> None:
    """
    Calls Qt's 'void QSSGRenderLayer::addEffect(QSSGRenderEffect &inEffect)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderlayer.html#addEffect

    Parameters
    ----------

    inEffect : QSSGRenderEffect
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderLayer::addEffect(QSSGRenderEffect &inEffect)
    self.uglySide.call(
        'ritual_ZN15QSSGRenderLayer9addEffectER16QSSGRenderEffect',
        self._addressOf(inEffect),
    )

  @overload(QSSGRenderNode)
  def removeImportScene(self, importedNode: QSSGRenderNode) -> None:
    """
    Calls Qt's 'void QSSGRenderLayer::removeImportScene(QSSGRenderNode
    &importedNode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderlayer.html#removeImportScene

    Parameters
    ----------

    importedNode : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderLayer::removeImportScene(QSSGRenderNode &importedNode)
    self.uglySide.call(
        'ritual_ZN15QSSGRenderLayer17removeImportSceneER14QSSGRenderNode',
        self._addressOf(importedNode),
    )


#  Qt's 'QSet<QSSGRenderLayer *>': the set of QSSGRenderLayer, which
#  'QSet[QSSGRenderLayer]' gives. It is made here, so that there is one as
#  soon as there can be a QSSGRenderLayer.
QSet.createSpecialization(
    QSSGRenderLayer, 'address',
    make='ritual_qset_make_QSSGRenderLayer_ptr',
    add='ritual_qset_add_QSSGRenderLayer_ptr',
    size='ritual_qset_size_QSSGRenderLayer_ptr',
    at='ritual_qset_at_QSSGRenderLayer_ptr',
    drop='ritual_qset_drop_QSSGRenderLayer_ptr',
)


#  Qt's 'QList<QSSGRenderLayer *>': the list of QSSGRenderLayer, which
#  'QList[QSSGRenderLayer]' gives. It is made here, so that there is one as
#  soon as there can be a QSSGRenderLayer.
QList.createSpecialization(
    QSSGRenderLayer, 'address',
    make='ritual_list_make_QSSGRenderLayer_ptr',
    add='ritual_list_add_QSSGRenderLayer_ptr',
    size='ritual_list_size_QSSGRenderLayer_ptr',
    at='ritual_list_at_QSSGRenderLayer_ptr',
    drop='ritual_list_drop_QSSGRenderLayer_ptr',
)


#  Qt's 'QHash<QSSGRenderLayer *, uint32_t>', which 'QHash[QSSGRenderLayer,
#  'quint32']' gives. It is completed here, in the file of the class whose
#  rituals it has.
QHash.createSpecialization(
    QSSGRenderLayer, 'quint32', 'number',
    keyCrossing='address',
    make='ritual_map_make_QHash_QSSGRenderLayer_ptr_quint32',
    put='ritual_map_put_QHash_QSSGRenderLayer_ptr_quint32',
    size='ritual_map_size_QHash_QSSGRenderLayer_ptr_quint32',
    key='ritual_map_key_QHash_QSSGRenderLayer_ptr_quint32',
    value='ritual_map_value_QHash_QSSGRenderLayer_ptr_quint32',
    has='ritual_map_has_QHash_QSSGRenderLayer_ptr_quint32',
    get='ritual_map_get_QHash_QSSGRenderLayer_ptr_quint32',
    drop='ritual_map_drop_QHash_QSSGRenderLayer_ptr_quint32',
)
