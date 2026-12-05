"""
QSSGRenderDefaultMaterial binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderdefaultmaterial_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderDefaultMaterial to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteNum
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGCullFaceMode, QSSGDepthDrawMode
from . import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderDefaultMaterial(QSSGRenderGraphObject):
  """
  The cute side of Qt's QSSGRenderDefaultMaterial: a plain Python object
  standing in front of one C++ QSSGRenderDefaultMaterial.

  It is built on the cute 'QSSGRenderGraphObject', as Qt's
  QSSGRenderDefaultMaterial is built on Qt's QSSGRenderGraphObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderDefaultMaterial that has a ritual and that
  Python can call so far, 16 names in all: 'isSpecularEnabled',
  'isMetalnessEnabled', 'isFresnelScaleBiasEnabled',
  'isClearcoatFresnelScaleBiasEnabled', 'isFresnelEnabled',
  'isVertexColorsEnabled', 'isVertexColorsMaskEnabled',
  'isInvertOpacityMapValue', 'isBaseColorSingleChannelEnabled',
  'isSpecularAmountSingleChannelEnabled', 'isEmissiveSingleChannelEnabled',
  'hasLighting', 'isClearcoatEnabled', 'isTransmissionEnabled', 'isDirty',
  'clearDirty'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QSSGRenderDefaultMaterial that Python can read are
  attributes, 84 in all: 'colorMap', 'iblProbe', 'emissiveMap',
  'specularReflection', 'specularMap', 'roughnessMap', 'opacityMap',
  'bumpMap', 'normalMap', 'translucencyMap', 'metalnessMap', 'occlusionMap',
  'heightMap', 'clearcoatMap', 'clearcoatRoughnessMap', 'clearcoatNormalMap',
  'transmissionMap', 'thicknessMap', 'specularTint', 'ior', 'emissiveColor',
  'color', 'diffuseLightWrap', 'fresnelScaleBiasEnabled', 'fresnelScale',
  'fresnelBias', 'fresnelPower', 'clearcoatFresnelScaleBiasEnabled',
  'clearcoatFresnelScale', 'clearcoatFresnelBias', 'clearcoatFresnelPower',
  'specularAmount', 'specularRoughness', 'metalnessAmount', 'opacity',
  'invertOpacityMapValue', 'baseColorSingleChannelEnabled',
  'specularAmountSingleChannelEnabled', 'emissiveSingleChannelEnabled',
  'bumpAmount', 'translucentFalloff', 'occlusionAmount', 'alphaCutoff',
  'heightAmount', 'minHeightSamples', 'maxHeightSamples', 'clearcoatAmount',
  'clearcoatRoughnessAmount', 'clearcoatNormalStrength',
  'transmissionFactor', 'thicknessFactor', 'attenuationDistance',
  'attenuationColor', 'lighting', 'blendMode', 'specularModel',
  'diffuseModel', 'alphaMode', 'cullMode', 'depthDrawMode',
  'vertexColorsEnabled', 'vertexColorsMaskEnabled', 'dirty',
  'roughnessChannel', 'opacityChannel', 'translucencyChannel',
  'metalnessChannel', 'occlusionChannel', 'heightChannel',
  'clearcoatChannel', 'clearcoatRoughnessChannel', 'transmissionChannel',
  'thicknessChannel', 'baseColorChannel', 'specularAmountChannel',
  'emissiveChannel', 'pointSize', 'lineWidth', 'vertexColorRedMask',
  'vertexColorGreenMask', 'vertexColorBlueMask', 'vertexColorAlphaMask',
  'adapter', 'debugObjectName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderDefaultMaterial::~QSSGRenderDefaultMaterial()': the
    destructor: Python never removes a C++ QSSGRenderDefaultMaterial.

  What to expect
  --------------

  - The C++ QSSGRenderDefaultMaterial is created at the first use, not by
    'QSSGRenderDefaultMaterial(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderDefaultMaterial.
  """

  #  The enums Qt writes inside QSSGRenderDefaultMaterial, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class MaterialAlphaMode(CuteNum):
    """
    The enum 'QSSGRenderDefaultMaterial::MaterialAlphaMode' of Qt, with the 4
    names Qt gives in it.
    """

    Default = Kee[int](0)
    Mask = Kee[int](1)
    Blend = Kee[int](2)
    Opaque = Kee[int](3)

  class MaterialBlendMode(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderDefaultMaterial::MaterialBlendMode' of Qt, with the 3
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    SourceOver = Kee[int](0)
    Screen = Kee[int](1)
    Multiply = Kee[int](2)

  class MaterialDiffuseModel(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderDefaultMaterial::MaterialDiffuseModel' of Qt, with
    the 3 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    Burley = Kee[int](0)
    Lambert = Kee[int](1)
    LambertWrap = Kee[int](2)

  class MaterialLighting(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderDefaultMaterial::MaterialLighting' of Qt, with the 2
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    NoLighting = Kee[int](0)
    FragmentLighting = Kee[int](1)

  class MaterialSpecularModel(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderDefaultMaterial::MaterialSpecularModel' of Qt, with
    the 2 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    BlinnPhong = Kee[int](0)
    SchlickGGX = Kee[int](1)

  class TextureChannelMapping(CuteNum):
    """
    The enum 'QSSGRenderDefaultMaterial::TextureChannelMapping' of Qt, with
    the 4 names Qt gives in it.
    """

    R = Kee[int](0)
    G = Kee[int](1)
    B = Kee[int](2)
    A = Kee[int](3)

  class VertexColorMask(CuteFlags, number='unsigned short'):
    """
    The flags enum 'QSSGRenderDefaultMaterial::VertexColorMask' of Qt, with
    the 12 names Qt gives in it. Qt names the type of its combinations
    'QSSGRenderDefaultMaterial::VertexColorMaskFlags'.
    """

    NoMask = 0x0
    RoughnessMask = 0x1
    NormalStrengthMask = 0x2
    SpecularAmountMask = 0x4
    ClearcoatAmountMask = 0x8
    ClearcoatRoughnessAmountMask = 0x10
    ClearcoatNormalStrengthMask = 0x20
    HeightAmountMask = 0x40
    MetalnessMask = 0x80
    OcclusionAmountMask = 0x100
    ThicknessFactorMask = 0x200
    TransmissionFactorMask = 0x400

  VertexColorMaskFlags = VertexColorMask

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderDefaultMaterial'

  #  What C++ makes a QSSGRenderDefaultMaterial of, unasked, where a
  #  QSSGRenderDefaultMaterial is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QSSGRenderDefaultMaterial is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSSGRenderGraphObject.Type',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderDefaultMaterial, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  colorMap = Field()
  iblProbe = Field()
  emissiveMap = Field()
  specularReflection = Field()
  specularMap = Field()
  roughnessMap = Field()
  opacityMap = Field()
  bumpMap = Field()
  normalMap = Field()
  translucencyMap = Field()
  metalnessMap = Field()
  occlusionMap = Field()
  heightMap = Field()
  clearcoatMap = Field()
  clearcoatRoughnessMap = Field()
  clearcoatNormalMap = Field()
  transmissionMap = Field()
  thicknessMap = Field()
  specularTint = Field()
  ior = Field()
  emissiveColor = Field()
  color = Field()
  diffuseLightWrap = Field()
  fresnelScaleBiasEnabled = Field()
  fresnelScale = Field()
  fresnelBias = Field()
  fresnelPower = Field()
  clearcoatFresnelScaleBiasEnabled = Field()
  clearcoatFresnelScale = Field()
  clearcoatFresnelBias = Field()
  clearcoatFresnelPower = Field()
  specularAmount = Field()
  specularRoughness = Field()
  metalnessAmount = Field()
  opacity = Field()
  invertOpacityMapValue = Field()
  baseColorSingleChannelEnabled = Field()
  specularAmountSingleChannelEnabled = Field()
  emissiveSingleChannelEnabled = Field()
  bumpAmount = Field()
  translucentFalloff = Field()
  occlusionAmount = Field()
  alphaCutoff = Field()
  heightAmount = Field()
  minHeightSamples = Field()
  maxHeightSamples = Field()
  clearcoatAmount = Field()
  clearcoatRoughnessAmount = Field()
  clearcoatNormalStrength = Field()
  transmissionFactor = Field()
  thicknessFactor = Field()
  attenuationDistance = Field()
  attenuationColor = Field()
  lighting = Field()
  blendMode = Field()
  specularModel = Field()
  diffuseModel = Field()
  alphaMode = Field()
  cullMode = Field()
  depthDrawMode = Field()
  vertexColorsEnabled = Field()
  vertexColorsMaskEnabled = Field()
  dirty = Field()
  roughnessChannel = Field()
  opacityChannel = Field()
  translucencyChannel = Field()
  metalnessChannel = Field()
  occlusionChannel = Field()
  heightChannel = Field()
  clearcoatChannel = Field()
  clearcoatRoughnessChannel = Field()
  transmissionChannel = Field()
  thicknessChannel = Field()
  baseColorChannel = Field()
  specularAmountChannel = Field()
  emissiveChannel = Field()
  pointSize = Field()
  lineWidth = Field()
  vertexColorRedMask = Field()
  vertexColorGreenMask = Field()
  vertexColorBlueMask = Field()
  vertexColorAlphaMask = Field()
  adapter = Field()
  debugObjectName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @colorMap.GET
  def _getColorMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::colorMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::colorMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial8colorMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @iblProbe.GET
  def _getIblProbe(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::iblProbe'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::iblProbe
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial8iblProbe',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @emissiveMap.GET
  def _getEmissiveMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::emissiveMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::emissiveMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial11emissiveMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @specularReflection.GET
  def _getSpecularReflection(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::specularReflection'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::specularReflection
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial18specularReflection',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @specularMap.GET
  def _getSpecularMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::specularMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::specularMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial11specularMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @roughnessMap.GET
  def _getRoughnessMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::roughnessMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::roughnessMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial12roughnessMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @opacityMap.GET
  def _getOpacityMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::opacityMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::opacityMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial10opacityMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @bumpMap.GET
  def _getBumpMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::bumpMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::bumpMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial7bumpMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @normalMap.GET
  def _getNormalMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::normalMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::normalMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial9normalMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @translucencyMap.GET
  def _getTranslucencyMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::translucencyMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::translucencyMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial15translucencyMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @metalnessMap.GET
  def _getMetalnessMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::metalnessMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::metalnessMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial12metalnessMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @occlusionMap.GET
  def _getOcclusionMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::occlusionMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::occlusionMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial12occlusionMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @heightMap.GET
  def _getHeightMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::heightMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::heightMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial9heightMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @clearcoatMap.GET
  def _getClearcoatMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::clearcoatMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::clearcoatMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial12clearcoatMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @clearcoatRoughnessMap.GET
  def _getClearcoatRoughnessMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::clearcoatRoughnessMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::clearcoatRoughnessMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial21clearcoatRoughnessMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @clearcoatNormalMap.GET
  def _getClearcoatNormalMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::clearcoatNormalMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::clearcoatNormalMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial18clearcoatNormalMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @transmissionMap.GET
  def _getTransmissionMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::transmissionMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::transmissionMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial15transmissionMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @thicknessMap.GET
  def _getThicknessMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::thicknessMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::thicknessMap
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial12thicknessMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @specularTint.GET
  def _getSpecularTint(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QSSGRenderDefaultMaterial::specularTint' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRenderDefaultMaterial. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QSSGRenderDefaultMaterial::specularTint
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial12specularTint',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @ior.GET
  def _getIor(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderDefaultMaterial::ior'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::ior
    return self.uglySide.call('ritual_get_25QSSGRenderDefaultMaterial3ior')

  @emissiveColor.GET
  def _getEmissiveColor(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QSSGRenderDefaultMaterial::emissiveColor' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRenderDefaultMaterial. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QSSGRenderDefaultMaterial::emissiveColor
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial13emissiveColor',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @color.GET
  def _getColor(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D QSSGRenderDefaultMaterial::color' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderDefaultMaterial. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector4D QSSGRenderDefaultMaterial::color
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial5color',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @diffuseLightWrap.GET
  def _getDiffuseLightWrap(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::diffuseLightWrap'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::diffuseLightWrap
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial16diffuseLightWrap',
    )

  @fresnelScaleBiasEnabled.GET
  def _getFresnelScaleBiasEnabled(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::fresnelScaleBiasEnabled'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::fresnelScaleBiasEnabled
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial23fresnelScaleBiasEnabled',
    )

  @fresnelScale.GET
  def _getFresnelScale(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderDefaultMaterial::fresnelScale'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::fresnelScale
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial12fresnelScale',
    )

  @fresnelBias.GET
  def _getFresnelBias(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderDefaultMaterial::fresnelBias'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::fresnelBias
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial11fresnelBias',
    )

  @fresnelPower.GET
  def _getFresnelPower(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderDefaultMaterial::fresnelPower'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::fresnelPower
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial12fresnelPower',
    )

  @clearcoatFresnelScaleBiasEnabled.GET
  def _getClearcoatFresnelScaleBiasEnabled(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatFresnelScaleBiasEnabled'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::clearcoatFresnelScaleBiasEnabled
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial32clearcoatFresnelScaleBiasE'
        'nabled',
    )

  @clearcoatFresnelScale.GET
  def _getClearcoatFresnelScale(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatFresnelScale'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::clearcoatFresnelScale
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial21clearcoatFresnelScale',
    )

  @clearcoatFresnelBias.GET
  def _getClearcoatFresnelBias(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatFresnelBias'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::clearcoatFresnelBias
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial20clearcoatFresnelBias',
    )

  @clearcoatFresnelPower.GET
  def _getClearcoatFresnelPower(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatFresnelPower'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::clearcoatFresnelPower
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial21clearcoatFresnelPower',
    )

  @specularAmount.GET
  def _getSpecularAmount(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderDefaultMaterial::specularAmount'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::specularAmount
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial14specularAmount',
    )

  @specularRoughness.GET
  def _getSpecularRoughness(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::specularRoughness'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::specularRoughness
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial17specularRoughness',
    )

  @metalnessAmount.GET
  def _getMetalnessAmount(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::metalnessAmount'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::metalnessAmount
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial15metalnessAmount',
    )

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderDefaultMaterial::opacity'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::opacity
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial7opacity',
    )

  @invertOpacityMapValue.GET
  def _getInvertOpacityMapValue(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderDefaultMaterial::invertOpacityMapValue'.
    """
    #  reads the data member bool
    #      QSSGRenderDefaultMaterial::invertOpacityMapValue
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial21invertOpacityMapValue',
    )

  @baseColorSingleChannelEnabled.GET
  def _getBaseColorSingleChannelEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderDefaultMaterial::baseColorSingleChannelEnabled'.
    """
    #  reads the data member bool
    #      QSSGRenderDefaultMaterial::baseColorSingleChannelEnabled
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial29baseColorSingleChannelEnab'
        'led',
    )

  @specularAmountSingleChannelEnabled.GET
  def _getSpecularAmountSingleChannelEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderDefaultMaterial::specularAmountSingleChannelEnabled'.
    """
    #  reads the data member bool
    #      QSSGRenderDefaultMaterial::specularAmountSingleChannelEnabled
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial34specularAmountSingleChanne'
        'lEnabled',
    )

  @emissiveSingleChannelEnabled.GET
  def _getEmissiveSingleChannelEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderDefaultMaterial::emissiveSingleChannelEnabled'.
    """
    #  reads the data member bool
    #      QSSGRenderDefaultMaterial::emissiveSingleChannelEnabled
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial28emissiveSingleChannelEnabl'
        'ed',
    )

  @bumpAmount.GET
  def _getBumpAmount(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderDefaultMaterial::bumpAmount'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::bumpAmount
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial10bumpAmount',
    )

  @translucentFalloff.GET
  def _getTranslucentFalloff(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::translucentFalloff'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::translucentFalloff
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial18translucentFalloff',
    )

  @occlusionAmount.GET
  def _getOcclusionAmount(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::occlusionAmount'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::occlusionAmount
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial15occlusionAmount',
    )

  @alphaCutoff.GET
  def _getAlphaCutoff(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderDefaultMaterial::alphaCutoff'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::alphaCutoff
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial11alphaCutoff',
    )

  @heightAmount.GET
  def _getHeightAmount(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderDefaultMaterial::heightAmount'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::heightAmount
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial12heightAmount',
    )

  @minHeightSamples.GET
  def _getMinHeightSamples(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderDefaultMaterial::minHeightSamples'.
    """
    #  reads the data member int QSSGRenderDefaultMaterial::minHeightSamples
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial16minHeightSamples',
    )

  @maxHeightSamples.GET
  def _getMaxHeightSamples(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderDefaultMaterial::maxHeightSamples'.
    """
    #  reads the data member int QSSGRenderDefaultMaterial::maxHeightSamples
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial16maxHeightSamples',
    )

  @clearcoatAmount.GET
  def _getClearcoatAmount(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatAmount'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::clearcoatAmount
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial15clearcoatAmount',
    )

  @clearcoatRoughnessAmount.GET
  def _getClearcoatRoughnessAmount(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatRoughnessAmount'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::clearcoatRoughnessAmount
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial24clearcoatRoughnessAmount',
    )

  @clearcoatNormalStrength.GET
  def _getClearcoatNormalStrength(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatNormalStrength'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::clearcoatNormalStrength
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial23clearcoatNormalStrength',
    )

  @transmissionFactor.GET
  def _getTransmissionFactor(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::transmissionFactor'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::transmissionFactor
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial18transmissionFactor',
    )

  @thicknessFactor.GET
  def _getThicknessFactor(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::thicknessFactor'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::thicknessFactor
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial15thicknessFactor',
    )

  @attenuationDistance.GET
  def _getAttenuationDistance(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderDefaultMaterial::attenuationDistance'.
    """
    #  reads the data member float
    #      QSSGRenderDefaultMaterial::attenuationDistance
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial19attenuationDistance',
    )

  @attenuationColor.GET
  def _getAttenuationColor(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QSSGRenderDefaultMaterial::attenuationColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderDefaultMaterial. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QSSGRenderDefaultMaterial::attenuationColor
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial16attenuationColor',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @lighting.GET
  def _getLighting(self) -> MaterialLighting:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::MaterialLighting
    QSSGRenderDefaultMaterial::lighting'.
    """
    #  reads the data member MaterialLighting
    #      QSSGRenderDefaultMaterial::lighting
    return QSSGRenderDefaultMaterial.MaterialLighting(self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial8lighting',
    ))

  @blendMode.GET
  def _getBlendMode(self) -> MaterialBlendMode:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::MaterialBlendMode
    QSSGRenderDefaultMaterial::blendMode'.
    """
    #  reads the data member QSSGRenderDefaultMaterial::MaterialBlendMode
    #      QSSGRenderDefaultMaterial::blendMode
    return QSSGRenderDefaultMaterial.MaterialBlendMode(self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial9blendMode',
    ))

  @specularModel.GET
  def _getSpecularModel(self) -> MaterialSpecularModel:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::MaterialSpecularModel
    QSSGRenderDefaultMaterial::specularModel'.
    """
    #  reads the data member QSSGRenderDefaultMaterial::MaterialSpecularModel
    #      QSSGRenderDefaultMaterial::specularModel
    return QSSGRenderDefaultMaterial.MaterialSpecularModel(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial13specularModel',
        ))

  @diffuseModel.GET
  def _getDiffuseModel(self) -> MaterialDiffuseModel:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::MaterialDiffuseModel
    QSSGRenderDefaultMaterial::diffuseModel'.
    """
    #  reads the data member QSSGRenderDefaultMaterial::MaterialDiffuseModel
    #      QSSGRenderDefaultMaterial::diffuseModel
    return QSSGRenderDefaultMaterial.MaterialDiffuseModel(self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial12diffuseModel',
    ))

  @alphaMode.GET
  def _getAlphaMode(self) -> MaterialAlphaMode:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::MaterialAlphaMode
    QSSGRenderDefaultMaterial::alphaMode'.
    """
    #  reads the data member QSSGRenderDefaultMaterial::MaterialAlphaMode
    #      QSSGRenderDefaultMaterial::alphaMode
    return QSSGRenderDefaultMaterial.MaterialAlphaMode(self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial9alphaMode',
    ))

  @cullMode.GET
  def _getCullMode(self) -> QSSGCullFaceMode:
    """
    Reads Qt's data member 'QSSGCullFaceMode
    QSSGRenderDefaultMaterial::cullMode'.
    """
    #  reads the data member QSSGCullFaceMode
    #      QSSGRenderDefaultMaterial::cullMode
    return QSSGCullFaceMode(self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial8cullMode',
    ))

  @depthDrawMode.GET
  def _getDepthDrawMode(self) -> QSSGDepthDrawMode:
    """
    Reads Qt's data member 'QSSGDepthDrawMode
    QSSGRenderDefaultMaterial::depthDrawMode'.
    """
    #  reads the data member QSSGDepthDrawMode
    #      QSSGRenderDefaultMaterial::depthDrawMode
    return QSSGDepthDrawMode(self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial13depthDrawMode',
    ))

  @vertexColorsEnabled.GET
  def _getVertexColorsEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderDefaultMaterial::vertexColorsEnabled'.
    """
    #  reads the data member bool
    #      QSSGRenderDefaultMaterial::vertexColorsEnabled
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial19vertexColorsEnabled',
    )

  @vertexColorsMaskEnabled.GET
  def _getVertexColorsMaskEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderDefaultMaterial::vertexColorsMaskEnabled'.
    """
    #  reads the data member bool
    #      QSSGRenderDefaultMaterial::vertexColorsMaskEnabled
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial23vertexColorsMaskEnabled',
    )

  @dirty.GET
  def _getDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderDefaultMaterial::dirty'.
    """
    #  reads the data member bool QSSGRenderDefaultMaterial::dirty
    return self.uglySide.call('ritual_get_25QSSGRenderDefaultMaterial5dirty')

  @roughnessChannel.GET
  def _getRoughnessChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::roughnessChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::roughnessChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial16roughnessChannel',
        ))

  @opacityChannel.GET
  def _getOpacityChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::opacityChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::opacityChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial14opacityChannel',
        ))

  @translucencyChannel.GET
  def _getTranslucencyChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::translucencyChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::translucencyChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial19translucencyChannel',
        ))

  @metalnessChannel.GET
  def _getMetalnessChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::metalnessChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::metalnessChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial16metalnessChannel',
        ))

  @occlusionChannel.GET
  def _getOcclusionChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::occlusionChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::occlusionChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial16occlusionChannel',
        ))

  @heightChannel.GET
  def _getHeightChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::heightChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::heightChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial13heightChannel',
        ))

  @clearcoatChannel.GET
  def _getClearcoatChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::clearcoatChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::clearcoatChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial16clearcoatChannel',
        ))

  @clearcoatRoughnessChannel.GET
  def _getClearcoatRoughnessChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::clearcoatRoughnessChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::clearcoatRoughnessChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial25clearcoatRoughnessChan'
            'nel',
        ))

  @transmissionChannel.GET
  def _getTransmissionChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::transmissionChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::transmissionChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial19transmissionChannel',
        ))

  @thicknessChannel.GET
  def _getThicknessChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::thicknessChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::thicknessChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial16thicknessChannel',
        ))

  @baseColorChannel.GET
  def _getBaseColorChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::baseColorChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::baseColorChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial16baseColorChannel',
        ))

  @specularAmountChannel.GET
  def _getSpecularAmountChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::specularAmountChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::specularAmountChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial21specularAmountChannel',
        ))

  @emissiveChannel.GET
  def _getEmissiveChannel(self) -> TextureChannelMapping:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::emissiveChannel'.
    """
    #  reads the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::emissiveChannel
    return QSSGRenderDefaultMaterial.TextureChannelMapping(
        self.uglySide.call(
            'ritual_get_25QSSGRenderDefaultMaterial15emissiveChannel',
        ))

  @pointSize.GET
  def _getPointSize(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderDefaultMaterial::pointSize'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::pointSize
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial9pointSize',
    )

  @lineWidth.GET
  def _getLineWidth(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderDefaultMaterial::lineWidth'.
    """
    #  reads the data member float QSSGRenderDefaultMaterial::lineWidth
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial9lineWidth',
    )

  @vertexColorRedMask.GET
  def _getVertexColorRedMask(self) -> VertexColorMaskFlags:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGRenderDefaultMaterial::vertexColorRedMask'.
    """
    #  reads the data member VertexColorMaskFlags
    #      QSSGRenderDefaultMaterial::vertexColorRedMask
    return QSSGRenderDefaultMaterial.VertexColorMaskFlags(self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial18vertexColorRedMask',
    ))

  @vertexColorGreenMask.GET
  def _getVertexColorGreenMask(self) -> VertexColorMaskFlags:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGRenderDefaultMaterial::vertexColorGreenMask'.
    """
    #  reads the data member VertexColorMaskFlags
    #      QSSGRenderDefaultMaterial::vertexColorGreenMask
    return QSSGRenderDefaultMaterial.VertexColorMaskFlags(self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial20vertexColorGreenMask',
    ))

  @vertexColorBlueMask.GET
  def _getVertexColorBlueMask(self) -> VertexColorMaskFlags:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGRenderDefaultMaterial::vertexColorBlueMask'.
    """
    #  reads the data member VertexColorMaskFlags
    #      QSSGRenderDefaultMaterial::vertexColorBlueMask
    return QSSGRenderDefaultMaterial.VertexColorMaskFlags(self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial19vertexColorBlueMask',
    ))

  @vertexColorAlphaMask.GET
  def _getVertexColorAlphaMask(self) -> VertexColorMaskFlags:
    """
    Reads Qt's data member 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGRenderDefaultMaterial::vertexColorAlphaMask'.
    """
    #  reads the data member VertexColorMaskFlags
    #      QSSGRenderDefaultMaterial::vertexColorAlphaMask
    return QSSGRenderDefaultMaterial.VertexColorMaskFlags(self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial20vertexColorAlphaMask',
    ))

  @adapter.GET
  def _getAdapter(self) -> Optional[QSSGShaderMaterialAdapter]:
    """
    Reads Qt's data member 'QSSGShaderMaterialAdapter *
    QSSGRenderDefaultMaterial::adapter'.
    """
    #  reads the data member QSSGShaderMaterialAdapter *
    #      QSSGRenderDefaultMaterial::adapter
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial7adapter',
    )
    from . import QSSGShaderMaterialAdapter
    return QSSGShaderMaterialAdapter._cuteAt(address)

  @debugObjectName.GET
  def _getDebugObjectName(self) -> str:
    """
    Reads Qt's data member 'QString
    QSSGRenderDefaultMaterial::debugObjectName'.
    """
    #  reads the data member QString
    #      QSSGRenderDefaultMaterial::debugObjectName
    return self.uglySide.call(
        'ritual_get_25QSSGRenderDefaultMaterial15debugObjectName',
    )

  def isSpecularEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderDefaultMaterial::isSpecularEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html#isSpecularEnabled
    """
    #  bool QSSGRenderDefaultMaterial::isSpecularEnabled() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial17isSpecularEnabledEv',
    )

  def isMetalnessEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderDefaultMaterial::isMetalnessEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html#isMetalnessEnabled
    """
    #  bool QSSGRenderDefaultMaterial::isMetalnessEnabled() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial18isMetalnessEnabledEv',
    )

  def isFresnelScaleBiasEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderDefaultMaterial::isFresnelScaleBiasEnabled()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html
    """
    #  bool QSSGRenderDefaultMaterial::isFresnelScaleBiasEnabled() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial25isFresnelScaleBiasEnabledEv',
    )

  def isClearcoatFresnelScaleBiasEnabled(self) -> bool:
    """
    Calls Qt's 'bool
    QSSGRenderDefaultMaterial::isClearcoatFresnelScaleBiasEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html
    """
    #  bool QSSGRenderDefaultMaterial::isClearcoatFresnelScaleBiasEnabled()
    #      const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial34isClearcoatFresnelScaleBias'
        'EnabledEv',
    )

  def isFresnelEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderDefaultMaterial::isFresnelEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html#isFresnelEnabled
    """
    #  bool QSSGRenderDefaultMaterial::isFresnelEnabled() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial16isFresnelEnabledEv',
    )

  def isVertexColorsEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderDefaultMaterial::isVertexColorsEnabled()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html
    """
    #  bool QSSGRenderDefaultMaterial::isVertexColorsEnabled() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial21isVertexColorsEnabledEv',
    )

  def isVertexColorsMaskEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderDefaultMaterial::isVertexColorsMaskEnabled()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html
    """
    #  bool QSSGRenderDefaultMaterial::isVertexColorsMaskEnabled() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial25isVertexColorsMaskEnabledEv',
    )

  def isInvertOpacityMapValue(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderDefaultMaterial::isInvertOpacityMapValue()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html
    """
    #  bool QSSGRenderDefaultMaterial::isInvertOpacityMapValue() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial23isInvertOpacityMapValueEv',
    )

  def isBaseColorSingleChannelEnabled(self) -> bool:
    """
    Calls Qt's 'bool
    QSSGRenderDefaultMaterial::isBaseColorSingleChannelEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html
    """
    #  bool QSSGRenderDefaultMaterial::isBaseColorSingleChannelEnabled()
    #      const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial31isBaseColorSingleChannelEna'
        'bledEv',
    )

  def isSpecularAmountSingleChannelEnabled(self) -> bool:
    """
    Calls Qt's 'bool
    QSSGRenderDefaultMaterial::isSpecularAmountSingleChannelEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html
    """
    #  bool QSSGRenderDefaultMaterial::isSpecularAmountSingleChannelEnabled()
    #      const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial36isSpecularAmountSingleChann'
        'elEnabledEv',
    )

  def isEmissiveSingleChannelEnabled(self) -> bool:
    """
    Calls Qt's 'bool
    QSSGRenderDefaultMaterial::isEmissiveSingleChannelEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html
    """
    #  bool QSSGRenderDefaultMaterial::isEmissiveSingleChannelEnabled() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial30isEmissiveSingleChannelEnab'
        'ledEv',
    )

  def hasLighting(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderDefaultMaterial::hasLighting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html#hasLighting
    """
    #  bool QSSGRenderDefaultMaterial::hasLighting() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial11hasLightingEv',
    )

  def isClearcoatEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderDefaultMaterial::isClearcoatEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html#isClearcoatEnabled
    """
    #  bool QSSGRenderDefaultMaterial::isClearcoatEnabled() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial18isClearcoatEnabledEv',
    )

  def isTransmissionEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderDefaultMaterial::isTransmissionEnabled()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html
    """
    #  bool QSSGRenderDefaultMaterial::isTransmissionEnabled() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial21isTransmissionEnabledEv',
    )

  def isDirty(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderDefaultMaterial::isDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html#isDirty
    """
    #  bool QSSGRenderDefaultMaterial::isDirty() const
    return self.uglySide.call(
        'ritual_ZNK25QSSGRenderDefaultMaterial7isDirtyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @colorMap.SET
  def _setColorMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::colorMap'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('colorMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::colorMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial8colorMap',
        self._addressOf(value),
    )

  @iblProbe.SET
  def _setIblProbe(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::iblProbe'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('iblProbe', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::iblProbe
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial8iblProbe',
        self._addressOf(value),
    )

  @emissiveMap.SET
  def _setEmissiveMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::emissiveMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('emissiveMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::emissiveMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial11emissiveMap',
        self._addressOf(value),
    )

  @specularReflection.SET
  def _setSpecularReflection(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::specularReflection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException(
          'specularReflection', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::specularReflection
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial18specularReflection',
        self._addressOf(value),
    )

  @specularMap.SET
  def _setSpecularMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::specularMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('specularMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::specularMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial11specularMap',
        self._addressOf(value),
    )

  @roughnessMap.SET
  def _setRoughnessMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::roughnessMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('roughnessMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::roughnessMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial12roughnessMap',
        self._addressOf(value),
    )

  @opacityMap.SET
  def _setOpacityMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::opacityMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('opacityMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::opacityMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial10opacityMap',
        self._addressOf(value),
    )

  @bumpMap.SET
  def _setBumpMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::bumpMap'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('bumpMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::bumpMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial7bumpMap',
        self._addressOf(value),
    )

  @normalMap.SET
  def _setNormalMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::normalMap'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('normalMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::normalMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial9normalMap',
        self._addressOf(value),
    )

  @translucencyMap.SET
  def _setTranslucencyMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::translucencyMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException(
          'translucencyMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::translucencyMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial15translucencyMap',
        self._addressOf(value),
    )

  @metalnessMap.SET
  def _setMetalnessMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::metalnessMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('metalnessMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::metalnessMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial12metalnessMap',
        self._addressOf(value),
    )

  @occlusionMap.SET
  def _setOcclusionMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::occlusionMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('occlusionMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::occlusionMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial12occlusionMap',
        self._addressOf(value),
    )

  @heightMap.SET
  def _setHeightMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::heightMap'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('heightMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::heightMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial9heightMap',
        self._addressOf(value),
    )

  @clearcoatMap.SET
  def _setClearcoatMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::clearcoatMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('clearcoatMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::clearcoatMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial12clearcoatMap',
        self._addressOf(value),
    )

  @clearcoatRoughnessMap.SET
  def _setClearcoatRoughnessMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::clearcoatRoughnessMap'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException(
          'clearcoatRoughnessMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::clearcoatRoughnessMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial21clearcoatRoughnessMap',
        self._addressOf(value),
    )

  @clearcoatNormalMap.SET
  def _setClearcoatNormalMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::clearcoatNormalMap'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException(
          'clearcoatNormalMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::clearcoatNormalMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial18clearcoatNormalMap',
        self._addressOf(value),
    )

  @transmissionMap.SET
  def _setTransmissionMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::transmissionMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException(
          'transmissionMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::transmissionMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial15transmissionMap',
        self._addressOf(value),
    )

  @thicknessMap.SET
  def _setThicknessMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderDefaultMaterial::thicknessMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('thicknessMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderDefaultMaterial::thicknessMap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial12thicknessMap',
        self._addressOf(value),
    )

  @specularTint.SET
  def _setSpecularTint(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGRenderDefaultMaterial::specularTint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('specularTint', value, QVector3D)
    #  writes the data member QVector3D
    #      QSSGRenderDefaultMaterial::specularTint
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial12specularTint',
        self._valueOf(value),
    )

  @ior.SET
  def _setIor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderDefaultMaterial::ior'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ior', value, int, float)
    #  writes the data member float QSSGRenderDefaultMaterial::ior
    self.uglySide.call('ritual_set_25QSSGRenderDefaultMaterial3ior', value)

  @emissiveColor.SET
  def _setEmissiveColor(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGRenderDefaultMaterial::emissiveColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('emissiveColor', value, QVector3D)
    #  writes the data member QVector3D
    #      QSSGRenderDefaultMaterial::emissiveColor
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial13emissiveColor',
        self._valueOf(value),
    )

  @color.SET
  def _setColor(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D QSSGRenderDefaultMaterial::color'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('color', value, QVector4D)
    #  writes the data member QVector4D QSSGRenderDefaultMaterial::color
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial5color', self._valueOf(value),
    )

  @diffuseLightWrap.SET
  def _setDiffuseLightWrap(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::diffuseLightWrap'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('diffuseLightWrap', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::diffuseLightWrap
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial16diffuseLightWrap', value,
    )

  @fresnelScaleBiasEnabled.SET
  def _setFresnelScaleBiasEnabled(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::fresnelScaleBiasEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('fresnelScaleBiasEnabled', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::fresnelScaleBiasEnabled
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial23fresnelScaleBiasEnabled',
        value,
    )

  @fresnelScale.SET
  def _setFresnelScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderDefaultMaterial::fresnelScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('fresnelScale', value, int, float)
    #  writes the data member float QSSGRenderDefaultMaterial::fresnelScale
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial12fresnelScale', value,
    )

  @fresnelBias.SET
  def _setFresnelBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderDefaultMaterial::fresnelBias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('fresnelBias', value, int, float)
    #  writes the data member float QSSGRenderDefaultMaterial::fresnelBias
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial11fresnelBias', value,
    )

  @fresnelPower.SET
  def _setFresnelPower(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderDefaultMaterial::fresnelPower'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('fresnelPower', value, int, float)
    #  writes the data member float QSSGRenderDefaultMaterial::fresnelPower
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial12fresnelPower', value,
    )

  @clearcoatFresnelScaleBiasEnabled.SET
  def _setClearcoatFresnelScaleBiasEnabled(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatFresnelScaleBiasEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException(
          'clearcoatFresnelScaleBiasEnabled', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::clearcoatFresnelScaleBiasEnabled
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial32clearcoatFresnelScaleBiasE'
        'nabled',
        value,
    )

  @clearcoatFresnelScale.SET
  def _setClearcoatFresnelScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatFresnelScale'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('clearcoatFresnelScale', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::clearcoatFresnelScale
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial21clearcoatFresnelScale',
        value,
    )

  @clearcoatFresnelBias.SET
  def _setClearcoatFresnelBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatFresnelBias'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('clearcoatFresnelBias', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::clearcoatFresnelBias
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial20clearcoatFresnelBias',
        value,
    )

  @clearcoatFresnelPower.SET
  def _setClearcoatFresnelPower(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatFresnelPower'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('clearcoatFresnelPower', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::clearcoatFresnelPower
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial21clearcoatFresnelPower',
        value,
    )

  @specularAmount.SET
  def _setSpecularAmount(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::specularAmount'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('specularAmount', value, int, float)
    #  writes the data member float QSSGRenderDefaultMaterial::specularAmount
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial14specularAmount', value,
    )

  @specularRoughness.SET
  def _setSpecularRoughness(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::specularRoughness'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('specularRoughness', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::specularRoughness
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial17specularRoughness', value,
    )

  @metalnessAmount.SET
  def _setMetalnessAmount(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::metalnessAmount'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('metalnessAmount', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::metalnessAmount
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial15metalnessAmount', value,
    )

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderDefaultMaterial::opacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member float QSSGRenderDefaultMaterial::opacity
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial7opacity', value,
    )

  @invertOpacityMapValue.SET
  def _setInvertOpacityMapValue(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderDefaultMaterial::invertOpacityMapValue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('invertOpacityMapValue', value, bool)
    #  writes the data member bool
    #      QSSGRenderDefaultMaterial::invertOpacityMapValue
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial21invertOpacityMapValue',
        value,
    )

  @baseColorSingleChannelEnabled.SET
  def _setBaseColorSingleChannelEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderDefaultMaterial::baseColorSingleChannelEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('baseColorSingleChannelEnabled', value, bool)
    #  writes the data member bool
    #      QSSGRenderDefaultMaterial::baseColorSingleChannelEnabled
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial29baseColorSingleChannelEnab'
        'led',
        value,
    )

  @specularAmountSingleChannelEnabled.SET
  def _setSpecularAmountSingleChannelEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderDefaultMaterial::specularAmountSingleChannelEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('specularAmountSingleChannelEnabled', value, bool)
    #  writes the data member bool
    #      QSSGRenderDefaultMaterial::specularAmountSingleChannelEnabled
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial34specularAmountSingleChanne'
        'lEnabled',
        value,
    )

  @emissiveSingleChannelEnabled.SET
  def _setEmissiveSingleChannelEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderDefaultMaterial::emissiveSingleChannelEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('emissiveSingleChannelEnabled', value, bool)
    #  writes the data member bool
    #      QSSGRenderDefaultMaterial::emissiveSingleChannelEnabled
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial28emissiveSingleChannelEnabl'
        'ed',
        value,
    )

  @bumpAmount.SET
  def _setBumpAmount(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderDefaultMaterial::bumpAmount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('bumpAmount', value, int, float)
    #  writes the data member float QSSGRenderDefaultMaterial::bumpAmount
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial10bumpAmount', value,
    )

  @translucentFalloff.SET
  def _setTranslucentFalloff(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::translucentFalloff'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('translucentFalloff', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::translucentFalloff
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial18translucentFalloff', value,
    )

  @occlusionAmount.SET
  def _setOcclusionAmount(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::occlusionAmount'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('occlusionAmount', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::occlusionAmount
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial15occlusionAmount', value,
    )

  @alphaCutoff.SET
  def _setAlphaCutoff(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderDefaultMaterial::alphaCutoff'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('alphaCutoff', value, int, float)
    #  writes the data member float QSSGRenderDefaultMaterial::alphaCutoff
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial11alphaCutoff', value,
    )

  @heightAmount.SET
  def _setHeightAmount(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderDefaultMaterial::heightAmount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('heightAmount', value, int, float)
    #  writes the data member float QSSGRenderDefaultMaterial::heightAmount
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial12heightAmount', value,
    )

  @minHeightSamples.SET
  def _setMinHeightSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGRenderDefaultMaterial::minHeightSamples'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minHeightSamples', value, int)
    #  writes the data member int QSSGRenderDefaultMaterial::minHeightSamples
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial16minHeightSamples', value,
    )

  @maxHeightSamples.SET
  def _setMaxHeightSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGRenderDefaultMaterial::maxHeightSamples'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxHeightSamples', value, int)
    #  writes the data member int QSSGRenderDefaultMaterial::maxHeightSamples
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial16maxHeightSamples', value,
    )

  @clearcoatAmount.SET
  def _setClearcoatAmount(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatAmount'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('clearcoatAmount', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::clearcoatAmount
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial15clearcoatAmount', value,
    )

  @clearcoatRoughnessAmount.SET
  def _setClearcoatRoughnessAmount(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatRoughnessAmount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('clearcoatRoughnessAmount', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::clearcoatRoughnessAmount
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial24clearcoatRoughnessAmount',
        value,
    )

  @clearcoatNormalStrength.SET
  def _setClearcoatNormalStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::clearcoatNormalStrength'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('clearcoatNormalStrength', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::clearcoatNormalStrength
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial23clearcoatNormalStrength',
        value,
    )

  @transmissionFactor.SET
  def _setTransmissionFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::transmissionFactor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('transmissionFactor', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::transmissionFactor
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial18transmissionFactor', value,
    )

  @thicknessFactor.SET
  def _setThicknessFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::thicknessFactor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('thicknessFactor', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::thicknessFactor
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial15thicknessFactor', value,
    )

  @attenuationDistance.SET
  def _setAttenuationDistance(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderDefaultMaterial::attenuationDistance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('attenuationDistance', value, int, float)
    #  writes the data member float
    #      QSSGRenderDefaultMaterial::attenuationDistance
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial19attenuationDistance', value,
    )

  @attenuationColor.SET
  def _setAttenuationColor(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGRenderDefaultMaterial::attenuationColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('attenuationColor', value, QVector3D)
    #  writes the data member QVector3D
    #      QSSGRenderDefaultMaterial::attenuationColor
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial16attenuationColor',
        self._valueOf(value),
    )

  @lighting.SET
  def _setLighting(self, value: MaterialLighting) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::MaterialLighting
    QSSGRenderDefaultMaterial::lighting'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.MaterialLighting):
      raise TypeException(
          'lighting', value, QSSGRenderDefaultMaterial.MaterialLighting)
    #  writes the data member MaterialLighting
    #      QSSGRenderDefaultMaterial::lighting
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial8lighting', value.value,
    )

  @blendMode.SET
  def _setBlendMode(self, value: MaterialBlendMode) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::MaterialBlendMode
    QSSGRenderDefaultMaterial::blendMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.MaterialBlendMode):
      raise TypeException(
          'blendMode', value, QSSGRenderDefaultMaterial.MaterialBlendMode)
    #  writes the data member QSSGRenderDefaultMaterial::MaterialBlendMode
    #      QSSGRenderDefaultMaterial::blendMode
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial9blendMode', value.value,
    )

  @specularModel.SET
  def _setSpecularModel(self, value: MaterialSpecularModel) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::MaterialSpecularModel
    QSSGRenderDefaultMaterial::specularModel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.MaterialSpecularModel):
      raise TypeException(
          'specularModel', value, QSSGRenderDefaultMaterial.MaterialSpecularModel)
    #  writes the data member
    #      QSSGRenderDefaultMaterial::MaterialSpecularModel
    #      QSSGRenderDefaultMaterial::specularModel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial13specularModel', value.value,
    )

  @diffuseModel.SET
  def _setDiffuseModel(self, value: MaterialDiffuseModel) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::MaterialDiffuseModel
    QSSGRenderDefaultMaterial::diffuseModel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.MaterialDiffuseModel):
      raise TypeException(
          'diffuseModel', value, QSSGRenderDefaultMaterial.MaterialDiffuseModel)
    #  writes the data member QSSGRenderDefaultMaterial::MaterialDiffuseModel
    #      QSSGRenderDefaultMaterial::diffuseModel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial12diffuseModel', value.value,
    )

  @alphaMode.SET
  def _setAlphaMode(self, value: MaterialAlphaMode) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::MaterialAlphaMode
    QSSGRenderDefaultMaterial::alphaMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.MaterialAlphaMode):
      raise TypeException(
          'alphaMode', value, QSSGRenderDefaultMaterial.MaterialAlphaMode)
    #  writes the data member QSSGRenderDefaultMaterial::MaterialAlphaMode
    #      QSSGRenderDefaultMaterial::alphaMode
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial9alphaMode', value.value,
    )

  @cullMode.SET
  def _setCullMode(self, value: QSSGCullFaceMode) -> None:
    """
    Writes Qt's data member 'QSSGCullFaceMode
    QSSGRenderDefaultMaterial::cullMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGCullFaceMode):
      raise TypeException('cullMode', value, QSSGCullFaceMode)
    #  writes the data member QSSGCullFaceMode
    #      QSSGRenderDefaultMaterial::cullMode
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial8cullMode', value.value,
    )

  @depthDrawMode.SET
  def _setDepthDrawMode(self, value: QSSGDepthDrawMode) -> None:
    """
    Writes Qt's data member 'QSSGDepthDrawMode
    QSSGRenderDefaultMaterial::depthDrawMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGDepthDrawMode):
      raise TypeException('depthDrawMode', value, QSSGDepthDrawMode)
    #  writes the data member QSSGDepthDrawMode
    #      QSSGRenderDefaultMaterial::depthDrawMode
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial13depthDrawMode', value.value,
    )

  @vertexColorsEnabled.SET
  def _setVertexColorsEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderDefaultMaterial::vertexColorsEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('vertexColorsEnabled', value, bool)
    #  writes the data member bool
    #      QSSGRenderDefaultMaterial::vertexColorsEnabled
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial19vertexColorsEnabled', value,
    )

  @vertexColorsMaskEnabled.SET
  def _setVertexColorsMaskEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderDefaultMaterial::vertexColorsMaskEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('vertexColorsMaskEnabled', value, bool)
    #  writes the data member bool
    #      QSSGRenderDefaultMaterial::vertexColorsMaskEnabled
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial23vertexColorsMaskEnabled',
        value,
    )

  @dirty.SET
  def _setDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderDefaultMaterial::dirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dirty', value, bool)
    #  writes the data member bool QSSGRenderDefaultMaterial::dirty
    self.uglySide.call('ritual_set_25QSSGRenderDefaultMaterial5dirty', value)

  @roughnessChannel.SET
  def _setRoughnessChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::roughnessChannel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'roughnessChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::roughnessChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial16roughnessChannel',
        value.value,
    )

  @opacityChannel.SET
  def _setOpacityChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::opacityChannel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'opacityChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::opacityChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial14opacityChannel',
        value.value,
    )

  @translucencyChannel.SET
  def _setTranslucencyChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::translucencyChannel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'translucencyChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::translucencyChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial19translucencyChannel',
        value.value,
    )

  @metalnessChannel.SET
  def _setMetalnessChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::metalnessChannel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'metalnessChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::metalnessChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial16metalnessChannel',
        value.value,
    )

  @occlusionChannel.SET
  def _setOcclusionChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::occlusionChannel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'occlusionChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::occlusionChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial16occlusionChannel',
        value.value,
    )

  @heightChannel.SET
  def _setHeightChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::heightChannel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'heightChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::heightChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial13heightChannel', value.value,
    )

  @clearcoatChannel.SET
  def _setClearcoatChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::clearcoatChannel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'clearcoatChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::clearcoatChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial16clearcoatChannel',
        value.value,
    )

  @clearcoatRoughnessChannel.SET
  def _setClearcoatRoughnessChannel(
      self,
      value: TextureChannelMapping,
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::clearcoatRoughnessChannel'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'clearcoatRoughnessChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::clearcoatRoughnessChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial25clearcoatRoughnessChannel',
        value.value,
    )

  @transmissionChannel.SET
  def _setTransmissionChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::transmissionChannel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'transmissionChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::transmissionChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial19transmissionChannel',
        value.value,
    )

  @thicknessChannel.SET
  def _setThicknessChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::thicknessChannel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'thicknessChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::thicknessChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial16thicknessChannel',
        value.value,
    )

  @baseColorChannel.SET
  def _setBaseColorChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::baseColorChannel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'baseColorChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::baseColorChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial16baseColorChannel',
        value.value,
    )

  @specularAmountChannel.SET
  def _setSpecularAmountChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::specularAmountChannel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'specularAmountChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::specularAmountChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial21specularAmountChannel',
        value.value,
    )

  @emissiveChannel.SET
  def _setEmissiveChannel(self, value: TextureChannelMapping) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::TextureChannelMapping
    QSSGRenderDefaultMaterial::emissiveChannel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.TextureChannelMapping):
      raise TypeException(
          'emissiveChannel', value, QSSGRenderDefaultMaterial.TextureChannelMapping)
    #  writes the data member TextureChannelMapping
    #      QSSGRenderDefaultMaterial::emissiveChannel
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial15emissiveChannel',
        value.value,
    )

  @pointSize.SET
  def _setPointSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderDefaultMaterial::pointSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pointSize', value, int, float)
    #  writes the data member float QSSGRenderDefaultMaterial::pointSize
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial9pointSize', value,
    )

  @lineWidth.SET
  def _setLineWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderDefaultMaterial::lineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lineWidth', value, int, float)
    #  writes the data member float QSSGRenderDefaultMaterial::lineWidth
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial9lineWidth', value,
    )

  @vertexColorRedMask.SET
  def _setVertexColorRedMask(self, value: VertexColorMaskFlags) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGRenderDefaultMaterial::vertexColorRedMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.VertexColorMaskFlags):
      raise TypeException(
          'vertexColorRedMask', value, QSSGRenderDefaultMaterial.VertexColorMaskFlags)
    #  writes the data member VertexColorMaskFlags
    #      QSSGRenderDefaultMaterial::vertexColorRedMask
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial18vertexColorRedMask',
        value.value,
    )

  @vertexColorGreenMask.SET
  def _setVertexColorGreenMask(self, value: VertexColorMaskFlags) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGRenderDefaultMaterial::vertexColorGreenMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.VertexColorMaskFlags):
      raise TypeException(
          'vertexColorGreenMask', value, QSSGRenderDefaultMaterial.VertexColorMaskFlags)
    #  writes the data member VertexColorMaskFlags
    #      QSSGRenderDefaultMaterial::vertexColorGreenMask
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial20vertexColorGreenMask',
        value.value,
    )

  @vertexColorBlueMask.SET
  def _setVertexColorBlueMask(self, value: VertexColorMaskFlags) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGRenderDefaultMaterial::vertexColorBlueMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.VertexColorMaskFlags):
      raise TypeException(
          'vertexColorBlueMask', value, QSSGRenderDefaultMaterial.VertexColorMaskFlags)
    #  writes the data member VertexColorMaskFlags
    #      QSSGRenderDefaultMaterial::vertexColorBlueMask
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial19vertexColorBlueMask',
        value.value,
    )

  @vertexColorAlphaMask.SET
  def _setVertexColorAlphaMask(self, value: VertexColorMaskFlags) -> None:
    """
    Writes Qt's data member 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGRenderDefaultMaterial::vertexColorAlphaMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDefaultMaterial.VertexColorMaskFlags):
      raise TypeException(
          'vertexColorAlphaMask', value, QSSGRenderDefaultMaterial.VertexColorMaskFlags)
    #  writes the data member VertexColorMaskFlags
    #      QSSGRenderDefaultMaterial::vertexColorAlphaMask
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial20vertexColorAlphaMask',
        value.value,
    )

  @adapter.SET
  def _setAdapter(self, value: QSSGShaderMaterialAdapter) -> None:
    """
    Writes Qt's data member 'QSSGShaderMaterialAdapter *
    QSSGRenderDefaultMaterial::adapter'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGShaderMaterialAdapter
    if not isinstance(value, (QSSGShaderMaterialAdapter, NoneType)):
      raise TypeException(
          'adapter', value, QSSGShaderMaterialAdapter, NoneType)
    #  writes the data member QSSGShaderMaterialAdapter *
    #      QSSGRenderDefaultMaterial::adapter
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial7adapter',
        self._addressOf(value),
    )

  @debugObjectName.SET
  def _setDebugObjectName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QSSGRenderDefaultMaterial::debugObjectName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('debugObjectName', value, str)
    #  writes the data member QString
    #      QSSGRenderDefaultMaterial::debugObjectName
    self.uglySide.call(
        'ritual_set_25QSSGRenderDefaultMaterial15debugObjectName', value,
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
          QSSGRenderGraphObject.Type.DefaultMaterial),
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderDefaultMaterial::QSSGRenderDefaultMaterial(Type type)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html

    Parameters
    ----------

    type : QSSGRenderGraphObject.Type
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRenderGraphObject.Type.DefaultMaterial.
    """
    #  QSSGRenderDefaultMaterial::QSSGRenderDefaultMaterial(Type type)
    self._noteCreation(QSSGRenderDefaultMaterial, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGRenderDefaultMaterialC1EN21QSSGRenderGraphObject4Ty'
        'peE',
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

  def clearDirty(self) -> None:
    """
    Calls Qt's 'void QSSGRenderDefaultMaterial::clearDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderdefaultmaterial.html#clearDirty
    """
    #  void QSSGRenderDefaultMaterial::clearDirty()
    self.uglySide.call('ritual_ZN25QSSGRenderDefaultMaterial10clearDirtyEv')
