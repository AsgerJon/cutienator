"""
QSSGShaderMaterialAdapter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshadermaterialadapter_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderMaterialAdapter to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QSSGRenderDefaultMaterial, QSSGShaderCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from ..QtGui import QVector3D, QVector4D
  from . import QSSGRenderContextInterface, QSSGRenderGraphObject
  from . import QSSGRenderImage, QSSGRhiShaderPipeline
  from . import QSSGShaderLibraryManager
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QSSGRhiShaderPipeline = WAIT['QSSGRhiShaderPipeline']
  QSSGShaderLibraryManager = WAIT['QSSGShaderLibraryManager']


class QSSGShaderMaterialAdapter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderMaterialAdapter: a plain Python object
  standing in front of one C++ QSSGShaderMaterialAdapter.

  What exists
  -----------

  Every function of Qt's QSSGShaderMaterialAdapter that has a ritual and that
  Python can call so far, 61 names in all: 'create', 'isPrincipled',
  'isSpecularGlossy', 'isMetalnessEnabled', 'isSpecularEnabled',
  'isVertexColorsEnabled', 'isVertexColorsMaskEnabled',
  'isInvertOpacityMapValue', 'isBaseColorSingleChannelEnabled',
  'isSpecularAmountSingleChannelEnabled', 'isEmissiveSingleChannelEnabled',
  'isFresnelScaleBiasEnabled', 'isClearcoatFresnelScaleBiasEnabled',
  'isClearcoatEnabled', 'isTransmissionEnabled', 'hasLighting',
  'usesCustomSkinning', 'usesCustomMorphing', 'specularModel', 'alphaMode',
  'vertexColorRedMask', 'vertexColorGreenMask', 'vertexColorBlueMask',
  'vertexColorAlphaMask', 'iblProbe', 'emissiveColor', 'color',
  'specularTint', 'ior', 'fresnelScale', 'fresnelBias', 'fresnelPower',
  'clearcoatFresnelScale', 'clearcoatFresnelBias', 'clearcoatFresnelPower',
  'metalnessAmount', 'specularAmount', 'specularRoughness', 'bumpAmount',
  'translucentFallOff', 'diffuseLightWrap', 'occlusionAmount', 'alphaCutOff',
  'pointSize', 'lineWidth', 'heightAmount', 'minHeightSamples',
  'maxHeightSamples', 'clearcoatAmount', 'clearcoatRoughnessAmount',
  'clearcoatNormalStrength', 'transmissionFactor', 'thicknessFactor',
  'attenuationDistance', 'attenuationColor', 'isUnshaded',
  'hasCustomShaderSnippet', 'customShaderSnippet', 'hasCustomShaderFunction',
  'setCustomPropertyUniforms', 'usesSharedVariables'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderMaterialAdapter::~QSSGShaderMaterialAdapter()': the
    destructor: Python never removes a C++ QSSGShaderMaterialAdapter.

  What to expect
  --------------

  - The C++ QSSGShaderMaterialAdapter is created at the first use, not by
    'QSSGShaderMaterialAdapter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGShaderMaterialAdapter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGRenderGraphObject)
  def create(
      materialNode: QSSGRenderGraphObject,
  ) -> Optional[QSSGShaderMaterialAdapter]:
    """
    Calls Qt's 'QSSGShaderMaterialAdapter
    *QSSGShaderMaterialAdapter::create(const QSSGRenderGraphObject
    &materialNode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#create

    Parameters
    ----------

    materialNode : QSSGRenderGraphObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGShaderMaterialAdapter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGShaderMaterialAdapter *QSSGShaderMaterialAdapter::create(const
    #      QSSGRenderGraphObject &materialNode)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGShaderMaterialAdapter6createERK21QSSGRenderGraphObj'
        'ect',
        CuteMixin._addressOf(materialNode),
    )
    return QSSGShaderMaterialAdapter._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderMaterialAdapter'

  #  A C++ QSSGShaderMaterialAdapter Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSSGShaderMaterialAdapter'

  #  The functions Qt calls itself that QSSGShaderMaterialAdapter is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'setCustomPropertyUniforms': (
          'void QSSGShaderMaterialAdapter::setCustomPropertyUniforms(char '
          '*, QSSGRhiShaderPipeline &, const QSSGRenderContextInterface &)',
      ),
  }

  #  The functions Qt calls itself that QSSGShaderMaterialAdapter is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'isPrincipled': (
          ('_ZN25QSSGShaderMaterialAdapter12isPrincipledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isSpecularGlossy': (
          ('_ZN25QSSGShaderMaterialAdapter16isSpecularGlossyEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isMetalnessEnabled': (
          ('_ZN25QSSGShaderMaterialAdapter18isMetalnessEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isSpecularEnabled': (
          ('_ZN25QSSGShaderMaterialAdapter17isSpecularEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isVertexColorsEnabled': (
          ('_ZN25QSSGShaderMaterialAdapter21isVertexColorsEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isVertexColorsMaskEnabled': (
          ('_ZN25QSSGShaderMaterialAdapter25isVertexColorsMaskEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isInvertOpacityMapValue': (
          ('_ZN25QSSGShaderMaterialAdapter23isInvertOpacityMapValueEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isBaseColorSingleChannelEnabled': (
          ('_ZN25QSSGShaderMaterialAdapter31isBaseColorSingleChannelEnabled'
           'Ev',
           ('bool', 'number', ''),
           ()),
      ),
      'isSpecularAmountSingleChannelEnabled': (
          ('_ZN25QSSGShaderMaterialAdapter36isSpecularAmountSingleChannelEn'
           'abledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isEmissiveSingleChannelEnabled': (
          ('_ZN25QSSGShaderMaterialAdapter30isEmissiveSingleChannelEnabledE'
           'v',
           ('bool', 'number', ''),
           ()),
      ),
      'isFresnelScaleBiasEnabled': (
          ('_ZN25QSSGShaderMaterialAdapter25isFresnelScaleBiasEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isClearcoatFresnelScaleBiasEnabled': (
          ('_ZN25QSSGShaderMaterialAdapter34isClearcoatFresnelScaleBiasEnab'
           'ledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isClearcoatEnabled': (
          ('_ZN25QSSGShaderMaterialAdapter18isClearcoatEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isTransmissionEnabled': (
          ('_ZN25QSSGShaderMaterialAdapter21isTransmissionEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'hasLighting': (
          ('_ZN25QSSGShaderMaterialAdapter11hasLightingEv',
           ('bool', 'number', ''),
           ()),
      ),
      'usesCustomSkinning': (
          ('_ZN25QSSGShaderMaterialAdapter18usesCustomSkinningEv',
           ('bool', 'number', ''),
           ()),
      ),
      'usesCustomMorphing': (
          ('_ZN25QSSGShaderMaterialAdapter18usesCustomMorphingEv',
           ('bool', 'number', ''),
           ()),
      ),
      'specularModel': (
          ('_ZN25QSSGShaderMaterialAdapter13specularModelEv',
           ('int', 'enum',
            'QtQuick3DRuntimeRender:QSSGRenderDefaultMaterial.MaterialSpecularModel'),
           ()),
      ),
      'alphaMode': (
          ('_ZN25QSSGShaderMaterialAdapter9alphaModeEv',
           ('int', 'enum',
            'QtQuick3DRuntimeRender:QSSGRenderDefaultMaterial.MaterialAlphaMode'),
           ()),
      ),
      'vertexColorRedMask': (
          ('_ZN25QSSGShaderMaterialAdapter18vertexColorRedMaskEv',
           ('int', 'flags',
            'QtQuick3DRuntimeRender:QSSGRenderDefaultMaterial.VertexColorMask'),
           ()),
      ),
      'vertexColorGreenMask': (
          ('_ZN25QSSGShaderMaterialAdapter20vertexColorGreenMaskEv',
           ('int', 'flags',
            'QtQuick3DRuntimeRender:QSSGRenderDefaultMaterial.VertexColorMask'),
           ()),
      ),
      'vertexColorBlueMask': (
          ('_ZN25QSSGShaderMaterialAdapter19vertexColorBlueMaskEv',
           ('int', 'flags',
            'QtQuick3DRuntimeRender:QSSGRenderDefaultMaterial.VertexColorMask'),
           ()),
      ),
      'vertexColorAlphaMask': (
          ('_ZN25QSSGShaderMaterialAdapter20vertexColorAlphaMaskEv',
           ('int', 'flags',
            'QtQuick3DRuntimeRender:QSSGRenderDefaultMaterial.VertexColorMask'),
           ()),
      ),
      'iblProbe': (
          ('_ZN25QSSGShaderMaterialAdapter8iblProbeEv',
           ('address', 'address', 'QtQuick3DRuntimeRender:QSSGRenderImage'),
           ()),
      ),
      'emissiveColor': (
          ('_ZN25QSSGShaderMaterialAdapter13emissiveColorEv',
           ('address', 'value', 'QtGui:QVector3D'),
           ()),
      ),
      'color': (
          ('_ZN25QSSGShaderMaterialAdapter5colorEv',
           ('address', 'value', 'QtGui:QVector4D'),
           ()),
      ),
      'specularTint': (
          ('_ZN25QSSGShaderMaterialAdapter12specularTintEv',
           ('address', 'value', 'QtGui:QVector3D'),
           ()),
      ),
      'ior': (
          ('_ZN25QSSGShaderMaterialAdapter3iorEv',
           ('float', 'number', ''),
           ()),
      ),
      'fresnelScale': (
          ('_ZN25QSSGShaderMaterialAdapter12fresnelScaleEv',
           ('float', 'number', ''),
           ()),
      ),
      'fresnelBias': (
          ('_ZN25QSSGShaderMaterialAdapter11fresnelBiasEv',
           ('float', 'number', ''),
           ()),
      ),
      'fresnelPower': (
          ('_ZN25QSSGShaderMaterialAdapter12fresnelPowerEv',
           ('float', 'number', ''),
           ()),
      ),
      'clearcoatFresnelScale': (
          ('_ZN25QSSGShaderMaterialAdapter21clearcoatFresnelScaleEv',
           ('float', 'number', ''),
           ()),
      ),
      'clearcoatFresnelBias': (
          ('_ZN25QSSGShaderMaterialAdapter20clearcoatFresnelBiasEv',
           ('float', 'number', ''),
           ()),
      ),
      'clearcoatFresnelPower': (
          ('_ZN25QSSGShaderMaterialAdapter21clearcoatFresnelPowerEv',
           ('float', 'number', ''),
           ()),
      ),
      'metalnessAmount': (
          ('_ZN25QSSGShaderMaterialAdapter15metalnessAmountEv',
           ('float', 'number', ''),
           ()),
      ),
      'specularAmount': (
          ('_ZN25QSSGShaderMaterialAdapter14specularAmountEv',
           ('float', 'number', ''),
           ()),
      ),
      'specularRoughness': (
          ('_ZN25QSSGShaderMaterialAdapter17specularRoughnessEv',
           ('float', 'number', ''),
           ()),
      ),
      'bumpAmount': (
          ('_ZN25QSSGShaderMaterialAdapter10bumpAmountEv',
           ('float', 'number', ''),
           ()),
      ),
      'translucentFallOff': (
          ('_ZN25QSSGShaderMaterialAdapter18translucentFallOffEv',
           ('float', 'number', ''),
           ()),
      ),
      'diffuseLightWrap': (
          ('_ZN25QSSGShaderMaterialAdapter16diffuseLightWrapEv',
           ('float', 'number', ''),
           ()),
      ),
      'occlusionAmount': (
          ('_ZN25QSSGShaderMaterialAdapter15occlusionAmountEv',
           ('float', 'number', ''),
           ()),
      ),
      'alphaCutOff': (
          ('_ZN25QSSGShaderMaterialAdapter11alphaCutOffEv',
           ('float', 'number', ''),
           ()),
      ),
      'pointSize': (
          ('_ZN25QSSGShaderMaterialAdapter9pointSizeEv',
           ('float', 'number', ''),
           ()),
      ),
      'lineWidth': (
          ('_ZN25QSSGShaderMaterialAdapter9lineWidthEv',
           ('float', 'number', ''),
           ()),
      ),
      'heightAmount': (
          ('_ZN25QSSGShaderMaterialAdapter12heightAmountEv',
           ('float', 'number', ''),
           ()),
      ),
      'minHeightSamples': (
          ('_ZN25QSSGShaderMaterialAdapter16minHeightSamplesEv',
           ('float', 'number', ''),
           ()),
      ),
      'maxHeightSamples': (
          ('_ZN25QSSGShaderMaterialAdapter16maxHeightSamplesEv',
           ('float', 'number', ''),
           ()),
      ),
      'clearcoatAmount': (
          ('_ZN25QSSGShaderMaterialAdapter15clearcoatAmountEv',
           ('float', 'number', ''),
           ()),
      ),
      'clearcoatRoughnessAmount': (
          ('_ZN25QSSGShaderMaterialAdapter24clearcoatRoughnessAmountEv',
           ('float', 'number', ''),
           ()),
      ),
      'clearcoatNormalStrength': (
          ('_ZN25QSSGShaderMaterialAdapter23clearcoatNormalStrengthEv',
           ('float', 'number', ''),
           ()),
      ),
      'transmissionFactor': (
          ('_ZN25QSSGShaderMaterialAdapter18transmissionFactorEv',
           ('float', 'number', ''),
           ()),
      ),
      'thicknessFactor': (
          ('_ZN25QSSGShaderMaterialAdapter15thicknessFactorEv',
           ('float', 'number', ''),
           ()),
      ),
      'attenuationDistance': (
          ('_ZN25QSSGShaderMaterialAdapter19attenuationDistanceEv',
           ('float', 'number', ''),
           ()),
      ),
      'attenuationColor': (
          ('_ZN25QSSGShaderMaterialAdapter16attenuationColorEv',
           ('address', 'value', 'QtGui:QVector3D'),
           ()),
      ),
      'isUnshaded': (
          ('_ZN25QSSGShaderMaterialAdapter10isUnshadedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'hasCustomShaderSnippet': (
          ('_ZN25QSSGShaderMaterialAdapter22hasCustomShaderSnippetEN15QSSGS'
           'haderCache10ShaderTypeE',
           ('bool', 'number', ''),
           (
               ('int', 'enum',
                'QtQuick3DRuntimeRender:QSSGShaderCache.ShaderType'),
           )),
      ),
      'customShaderSnippet': (
          ('_ZN25QSSGShaderMaterialAdapter19customShaderSnippetEN15QSSGShad'
           'erCache10ShaderTypeER24QSSGShaderLibraryManagerb',
           ('address', 'value', 'QtCore:QByteArray'),
           (
               ('int', 'enum',
                'QtQuick3DRuntimeRender:QSSGShaderCache.ShaderType'),
               ('address', 'address',
                'QtQuick3DRuntimeRender:QSSGShaderLibraryManager'),
               ('bool', 'number', ''),
           )),
      ),
      'hasCustomShaderFunction': (
          ('_ZN25QSSGShaderMaterialAdapter23hasCustomShaderFunctionEN15QSSG'
           'ShaderCache10ShaderTypeERK10QByteArrayR24QSSGShaderLibraryManag'
           'er',
           ('bool', 'number', ''),
           (
               ('int', 'enum',
                'QtQuick3DRuntimeRender:QSSGShaderCache.ShaderType'),
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'address',
                'QtQuick3DRuntimeRender:QSSGShaderLibraryManager'),
           )),
      ),
      'usesSharedVariables': (
          ('_ZN25QSSGShaderMaterialAdapter19usesSharedVariablesEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(object, QSSGRhiShaderPipeline, QSSGRenderContextInterface)
  def setCustomPropertyUniforms(
      self,
      ubufData: object,
      shaderPipeline: QSSGRhiShaderPipeline,
      context: QSSGRenderContextInterface,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGShaderMaterialAdapter::setCustomPropertyUniforms(char *ubufData,
    QSSGRhiShaderPipeline &shaderPipeline, const QSSGRenderContextInterface
    &context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html

    Parameters
    ----------

    ubufData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    shaderPipeline : QSSGRhiShaderPipeline
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    context : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGShaderMaterialAdapter::setCustomPropertyUniforms(char
    #      *ubufData, QSSGRhiShaderPipeline &shaderPipeline, const
    #      QSSGRenderContextInterface &context)
    ubufData = self._memoryOf(ubufData, ctypes.c_char, True)
    ritual = (
        'ritual_ZN25QSSGShaderMaterialAdapter25setCustomPropertyUniformsEPc'
        'R21QSSGRhiShaderPipelineRK26QSSGRenderContextInterface')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSSGShaderMaterialAdapter25setCustomPropertyUnifo'
          'rmsEPcR21QSSGRhiShaderPipelineRK26QSSGRenderContextInterface')
    self.uglySide.call(
        ritual,
        ubufData[0], self._addressOf(shaderPipeline),
        self._addressOf(context),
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
    'QSSGShaderMaterialAdapter::QSSGShaderMaterialAdapter()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """
    #  QSSGShaderMaterialAdapter::QSSGShaderMaterialAdapter()
    self._noteCreation(QSSGShaderMaterialAdapter, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN25QSSGShaderMaterialAdapterC1Ev',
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

  @abstract
  def isPrincipled(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isPrincipled()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#isPrincipled
    """

  @abstract
  def isSpecularGlossy(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isSpecularGlossy()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#isSpecularGlossy
    """

  @abstract
  def isMetalnessEnabled(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isMetalnessEnabled()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#isMetalnessEnabled
    """

  @abstract
  def isSpecularEnabled(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isSpecularEnabled()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#isSpecularEnabled
    """

  @abstract
  def isVertexColorsEnabled(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isVertexColorsEnabled()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def isVertexColorsMaskEnabled(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isVertexColorsMaskEnabled()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def isInvertOpacityMapValue(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isInvertOpacityMapValue()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def isBaseColorSingleChannelEnabled(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isBaseColorSingleChannelEnabled()',
    an abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def isSpecularAmountSingleChannelEnabled(self) -> bool:
    """
    Qt's 'bool
    QSSGShaderMaterialAdapter::isSpecularAmountSingleChannelEnabled()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def isEmissiveSingleChannelEnabled(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isEmissiveSingleChannelEnabled()',
    an abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def isFresnelScaleBiasEnabled(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isFresnelScaleBiasEnabled()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def isClearcoatFresnelScaleBiasEnabled(self) -> bool:
    """
    Qt's 'bool
    QSSGShaderMaterialAdapter::isClearcoatFresnelScaleBiasEnabled()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def isClearcoatEnabled(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isClearcoatEnabled()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#isClearcoatEnabled
    """

  @abstract
  def isTransmissionEnabled(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::isTransmissionEnabled()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def hasLighting(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::hasLighting()', an abstract method:
    a class built on QSSGShaderMaterialAdapter writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#hasLighting
    """

  @abstract
  def usesCustomSkinning(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::usesCustomSkinning()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#usesCustomSkinning
    """

  @abstract
  def usesCustomMorphing(self) -> bool:
    """
    Qt's 'bool QSSGShaderMaterialAdapter::usesCustomMorphing()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#usesCustomMorphing
    """

  @abstract
  def specularModel(self) -> QSSGRenderDefaultMaterial.MaterialSpecularModel:
    """
    Qt's 'QSSGRenderDefaultMaterial::MaterialSpecularModel
    QSSGShaderMaterialAdapter::specularModel()', an abstract method: a class
    built on QSSGShaderMaterialAdapter writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#specularModel

    Returns
    -------

    QSSGRenderDefaultMaterial.MaterialSpecularModel
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderDefaultMaterial.MaterialSpecularModel(number)' gives.
    """

  @abstract
  def alphaMode(self) -> QSSGRenderDefaultMaterial.MaterialAlphaMode:
    """
    Qt's 'QSSGRenderDefaultMaterial::MaterialAlphaMode
    QSSGShaderMaterialAdapter::alphaMode()', an abstract method: a class
    built on QSSGShaderMaterialAdapter writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#alphaMode

    Returns
    -------

    QSSGRenderDefaultMaterial.MaterialAlphaMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderDefaultMaterial.MaterialAlphaMode(number)' gives.
    """

  @abstract
  def vertexColorRedMask(
      self,
  ) -> QSSGRenderDefaultMaterial.VertexColorMaskFlags:
    """
    Qt's 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGShaderMaterialAdapter::vertexColorRedMask()', an abstract method: a
    class built on QSSGShaderMaterialAdapter writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#vertexColorRedMask

    Returns
    -------

    QSSGRenderDefaultMaterial.VertexColorMaskFlags
      The value standing for the combination Qt gave back.
    """

  @abstract
  def vertexColorGreenMask(
      self,
  ) -> QSSGRenderDefaultMaterial.VertexColorMaskFlags:
    """
    Qt's 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGShaderMaterialAdapter::vertexColorGreenMask()', an abstract method: a
    class built on QSSGShaderMaterialAdapter writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html

    Returns
    -------

    QSSGRenderDefaultMaterial.VertexColorMaskFlags
      The value standing for the combination Qt gave back.
    """

  @abstract
  def vertexColorBlueMask(
      self,
  ) -> QSSGRenderDefaultMaterial.VertexColorMaskFlags:
    """
    Qt's 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGShaderMaterialAdapter::vertexColorBlueMask()', an abstract method: a
    class built on QSSGShaderMaterialAdapter writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#vertexColorBlueMask

    Returns
    -------

    QSSGRenderDefaultMaterial.VertexColorMaskFlags
      The value standing for the combination Qt gave back.
    """

  @abstract
  def vertexColorAlphaMask(
      self,
  ) -> QSSGRenderDefaultMaterial.VertexColorMaskFlags:
    """
    Qt's 'QSSGRenderDefaultMaterial::VertexColorMaskFlags
    QSSGShaderMaterialAdapter::vertexColorAlphaMask()', an abstract method: a
    class built on QSSGShaderMaterialAdapter writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html

    Returns
    -------

    QSSGRenderDefaultMaterial.VertexColorMaskFlags
      The value standing for the combination Qt gave back.
    """

  @abstract
  def iblProbe(self) -> Optional[QSSGRenderImage]:
    """
    Qt's 'QSSGRenderImage *QSSGShaderMaterialAdapter::iblProbe()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#iblProbe

    Returns
    -------

    Optional[QSSGRenderImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def emissiveColor(self) -> QVector3D:
    """
    Qt's 'QVector3D QSSGShaderMaterialAdapter::emissiveColor()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#emissiveColor

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """

  @abstract
  def color(self) -> QVector4D:
    """
    Qt's 'QVector4D QSSGShaderMaterialAdapter::color()', an abstract method:
    a class built on QSSGShaderMaterialAdapter writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#color

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """

  @abstract
  def specularTint(self) -> QVector3D:
    """
    Qt's 'QVector3D QSSGShaderMaterialAdapter::specularTint()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#specularTint

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """

  @abstract
  def ior(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::ior()', an abstract method: a
    class built on QSSGShaderMaterialAdapter writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#ior
    """

  @abstract
  def fresnelScale(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::fresnelScale()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#fresnelScale
    """

  @abstract
  def fresnelBias(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::fresnelBias()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#fresnelBias
    """

  @abstract
  def fresnelPower(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::fresnelPower()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#fresnelPower
    """

  @abstract
  def clearcoatFresnelScale(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::clearcoatFresnelScale()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def clearcoatFresnelBias(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::clearcoatFresnelBias()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def clearcoatFresnelPower(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::clearcoatFresnelPower()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def metalnessAmount(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::metalnessAmount()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#metalnessAmount
    """

  @abstract
  def specularAmount(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::specularAmount()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#specularAmount
    """

  @abstract
  def specularRoughness(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::specularRoughness()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#specularRoughness
    """

  @abstract
  def bumpAmount(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::bumpAmount()', an abstract method:
    a class built on QSSGShaderMaterialAdapter writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#bumpAmount
    """

  @abstract
  def translucentFallOff(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::translucentFallOff()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#translucentFallOff
    """

  @abstract
  def diffuseLightWrap(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::diffuseLightWrap()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#diffuseLightWrap
    """

  @abstract
  def occlusionAmount(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::occlusionAmount()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#occlusionAmount
    """

  @abstract
  def alphaCutOff(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::alphaCutOff()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#alphaCutOff
    """

  @abstract
  def pointSize(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::pointSize()', an abstract method:
    a class built on QSSGShaderMaterialAdapter writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#pointSize
    """

  @abstract
  def lineWidth(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::lineWidth()', an abstract method:
    a class built on QSSGShaderMaterialAdapter writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#lineWidth
    """

  @abstract
  def heightAmount(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::heightAmount()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#heightAmount
    """

  @abstract
  def minHeightSamples(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::minHeightSamples()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#minHeightSamples
    """

  @abstract
  def maxHeightSamples(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::maxHeightSamples()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#maxHeightSamples
    """

  @abstract
  def clearcoatAmount(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::clearcoatAmount()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#clearcoatAmount
    """

  @abstract
  def clearcoatRoughnessAmount(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::clearcoatRoughnessAmount()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def clearcoatNormalStrength(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::clearcoatNormalStrength()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html
    """

  @abstract
  def transmissionFactor(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::transmissionFactor()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#transmissionFactor
    """

  @abstract
  def thicknessFactor(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::thicknessFactor()', an abstract
    method: a class built on QSSGShaderMaterialAdapter writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#thicknessFactor
    """

  @abstract
  def attenuationDistance(self) -> float:
    """
    Qt's 'float QSSGShaderMaterialAdapter::attenuationDistance()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#attenuationDistance
    """

  @abstract
  def attenuationColor(self) -> QVector3D:
    """
    Qt's 'QVector3D QSSGShaderMaterialAdapter::attenuationColor()', an
    abstract method: a class built on QSSGShaderMaterialAdapter writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#attenuationColor

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """

  def isUnshaded(self) -> bool:
    """
    Calls Qt's 'bool QSSGShaderMaterialAdapter::isUnshaded()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#isUnshaded
    """
    #  bool QSSGShaderMaterialAdapter::isUnshaded()
    ritual = 'ritual_ZN25QSSGShaderMaterialAdapter10isUnshadedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QSSGShaderMaterialAdapter10isUnshadedEv'
    return self.uglySide.call(ritual)

  @overload(QSSGShaderCache.ShaderType)
  def hasCustomShaderSnippet(self, type: QSSGShaderCache.ShaderType) -> bool:
    """
    Calls Qt's 'bool
    QSSGShaderMaterialAdapter::hasCustomShaderSnippet(QSSGShaderCache::
    ShaderType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html

    Parameters
    ----------

    type : QSSGShaderCache.ShaderType
      Passed on as its number.
    """
    #  bool QSSGShaderMaterialAdapter::hasCustomShaderSnippet(
    #      QSSGShaderCache::ShaderType type)
    ritual = (
        'ritual_ZN25QSSGShaderMaterialAdapter22hasCustomShaderSnippetEN15QS'
        'SGShaderCache10ShaderTypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSSGShaderMaterialAdapter22hasCustomShaderSnippet'
          'EN15QSSGShaderCache10ShaderTypeE')
    return self.uglySide.call(ritual, type.value)

  @overload(QSSGShaderCache.ShaderType, QSSGShaderLibraryManager, bool)
  def customShaderSnippet(
      self,
      type: QSSGShaderCache.ShaderType,
      shaderLibraryManager: QSSGShaderLibraryManager,
      multiViewCompatible: bool,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QSSGShaderMaterialAdapter::customShaderSnippet(QSSGShaderCache::
    ShaderType type, QSSGShaderLibraryManager &shaderLibraryManager, bool
    multiViewCompatible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#customShaderSnippet

    Parameters
    ----------

    type : QSSGShaderCache.ShaderType
      Passed on as its number.

    shaderLibraryManager : QSSGShaderLibraryManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    multiViewCompatible : bool
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray
    #      QSSGShaderMaterialAdapter::customShaderSnippet(QSSGShaderCache::
    #      ShaderType type, QSSGShaderLibraryManager &shaderLibraryManager,
    #      bool multiViewCompatible)
    ritual = (
        'ritual_ZN25QSSGShaderMaterialAdapter19customShaderSnippetEN15QSSGS'
        'haderCache10ShaderTypeER24QSSGShaderLibraryManagerb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSSGShaderMaterialAdapter19customShaderSnippetEN1'
          '5QSSGShaderCache10ShaderTypeER24QSSGShaderLibraryManagerb')
    address = self.uglySide.call(
        ritual,
        type.value, self._addressOf(shaderLibraryManager),
        multiViewCompatible,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QSSGShaderCache.ShaderType, QByteArray, QSSGShaderLibraryManager)
  def hasCustomShaderFunction(
      self,
      shaderType: QSSGShaderCache.ShaderType,
      funcName: QByteArray,
      shaderLibraryManager: QSSGShaderLibraryManager,
  ) -> bool:
    """
    Calls Qt's 'bool
    QSSGShaderMaterialAdapter::hasCustomShaderFunction(QSSGShaderCache::
    ShaderType shaderType, const QByteArray &funcName,
    QSSGShaderLibraryManager &shaderLibraryManager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html

    Parameters
    ----------

    shaderType : QSSGShaderCache.ShaderType
      Passed on as its number.

    funcName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    shaderLibraryManager : QSSGShaderLibraryManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSSGShaderMaterialAdapter::hasCustomShaderFunction(
    #      QSSGShaderCache::ShaderType shaderType, const QByteArray
    #      &funcName, QSSGShaderLibraryManager &shaderLibraryManager)
    ritual = (
        'ritual_ZN25QSSGShaderMaterialAdapter23hasCustomShaderFunctionEN15Q'
        'SSGShaderCache10ShaderTypeERK10QByteArrayR24QSSGShaderLibraryManag'
        'er')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSSGShaderMaterialAdapter23hasCustomShaderFunctio'
          'nEN15QSSGShaderCache10ShaderTypeERK10QByteArrayR24QSSGShaderLibr'
          'aryManager')
    return self.uglySide.call(
        ritual,
        shaderType.value, self._valueOf(funcName),
        self._addressOf(shaderLibraryManager),
    )

  def usesSharedVariables(self) -> bool:
    """
    Calls Qt's 'bool QSSGShaderMaterialAdapter::usesSharedVariables()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadermaterialadapter.html#usesSharedVariables
    """
    #  bool QSSGShaderMaterialAdapter::usesSharedVariables()
    ritual = 'ritual_ZN25QSSGShaderMaterialAdapter19usesSharedVariablesEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSSGShaderMaterialAdapter19usesSharedVariablesEv')
    return self.uglySide.call(ritual)
