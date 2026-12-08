"""
QSSGCustomMaterialSystem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicustommaterialsystem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGCustomMaterialSystem to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGRenderShaderValue, QSSGRenderTextureCubeFace

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QVariant
  from ..QtGui import QMatrix4x4, QRhiRenderPassDescriptor
  from . import QSSGLayerRenderData, QSSGReflectionMapEntry, QSSGRenderCamera
  from . import QSSGRenderContextInterface, QSSGRenderCustomMaterial
  from . import QSSGRenderModel, QSSGRenderSubset, QSSGRhiContext
  from . import QSSGRhiGraphicsPipelineState, QSSGRhiShaderPipeline
  from . import QSSGShaderDefaultMaterialKeyProperties, QSSGShaderFeatures
  from . import QSSGSubsetRenderable, QSSGUserShaderAugmentation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QMatrix4x4 = WAIT['QMatrix4x4']
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QSSGLayerRenderData = WAIT['QSSGLayerRenderData']
  QSSGReflectionMapEntry = WAIT['QSSGReflectionMapEntry']
  QSSGRenderCamera = WAIT['QSSGRenderCamera']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderCustomMaterial = WAIT['QSSGRenderCustomMaterial']
  QSSGRenderModel = WAIT['QSSGRenderModel']
  QSSGRenderSubset = WAIT['QSSGRenderSubset']
  QSSGRhiContext = WAIT['QSSGRhiContext']
  QSSGRhiGraphicsPipelineState = WAIT['QSSGRhiGraphicsPipelineState']
  QSSGRhiShaderPipeline = WAIT['QSSGRhiShaderPipeline']
  QSSGShaderDefaultMaterialKeyProperties = WAIT['QSSGShaderDefaultMaterialKeyProperties']
  QSSGShaderFeatures = WAIT['QSSGShaderFeatures']
  QSSGSubsetRenderable = WAIT['QSSGSubsetRenderable']
  QSSGUserShaderAugmentation = WAIT['QSSGUserShaderAugmentation']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGCustomMaterialSystem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGCustomMaterialSystem: a plain Python object
  standing in front of one C++ QSSGCustomMaterialSystem.

  What exists
  -----------

  Every function of Qt's QSSGCustomMaterialSystem that has a ritual and that
  Python can call so far, 8 names in all: 'setShaderResources',
  'setRenderContextInterface', 'releaseCachedResources', 'prepareForRender',
  'shadersForCustomMaterial', 'rhiPrepareRenderable',
  'applyRhiShaderPropertyValues', 'rhiRenderRenderable'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGCustomMaterialSystem that Python can read are attributes, 1 in all:
  'context'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGCustomMaterialSystem::~QSSGCustomMaterialSystem()': the
    destructor: Python never removes a C++ QSSGCustomMaterialSystem.
  - Qt's 'void QSSGCustomMaterialSystem::updateUniformsForCustomMaterial(
    QSSGRhiShaderPipeline &shaderPipeline, QSSGRhiContext *rhiCtx, const
    QSSGLayerRenderData &inData, char *ubufData, QSSGRhiGraphicsPipelineState
    *ps, const QSSGRenderCustomMaterial &material, QSSGSubsetRenderable
    &renderable, const QSSGRenderCameraList &cameras, const QVector2D
    *depthAdjust, const QMatrix4x4 *alteredModelViewProjection)': names
    'QSSGRenderCameraList', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGCustomMaterialSystem is created at the first use, not by
    'QSSGCustomMaterialSystem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGCustomMaterialSystem.
  - Each name of Qt's QSSGCustomMaterialSystem that has no cute function yet,
    'updateUniformsForCustomMaterial', holds a function that raises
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
  __qt_class__ = 'QSSGCustomMaterialSystem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGCustomMaterialSystem, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  context = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.GET
  def _getContext(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'QSSGRenderContextInterface *
    QSSGCustomMaterialSystem::context'.
    """
    #  reads the data member QSSGRenderContextInterface *
    #      QSSGCustomMaterialSystem::context
    address = self.uglySide.call(
        'ritual_get_24QSSGCustomMaterialSystem7context',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.SET
  def _setContext(self, value: QSSGRenderContextInterface) -> None:
    """
    Writes Qt's data member 'QSSGRenderContextInterface *
    QSSGCustomMaterialSystem::context'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderContextInterface
    if not isinstance(value, (QSSGRenderContextInterface, NoneType)):
      raise TypeException(
          'context', value, QSSGRenderContextInterface, NoneType)
    #  writes the data member QSSGRenderContextInterface *
    #      QSSGCustomMaterialSystem::context
    self.uglySide.call(
        'ritual_set_24QSSGCustomMaterialSystem7context',
        self._addressOf(value),
    )

  @overload(
      object, QSSGRenderCustomMaterial, QByteArray, QVariant,
      QSSGRenderShaderValue.Type, QSSGRhiShaderPipeline,
  )
  def setShaderResources(
      self,
      ubufData: object,
      inMaterial: QSSGRenderCustomMaterial,
      inPropertyName: QByteArray,
      propertyValue: QVariant,
      inPropertyType: QSSGRenderShaderValue.Type,
      shaderPipeline: QSSGRhiShaderPipeline,
  ) -> None:
    """
    Calls Qt's 'void QSSGCustomMaterialSystem::setShaderResources(char
    *ubufData, const QSSGRenderCustomMaterial &inMaterial, const QByteArray
    &inPropertyName, const QVariant &propertyValue,
    QSSGRenderShaderValue::Type inPropertyType, QSSGRhiShaderPipeline
    &shaderPipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustommaterialsystem.html#setShaderResources

    Parameters
    ----------

    ubufData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    inMaterial : QSSGRenderCustomMaterial
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inPropertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    propertyValue : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    inPropertyType : QSSGRenderShaderValue.Type
      Passed on as its number.

    shaderPipeline : QSSGRhiShaderPipeline
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGCustomMaterialSystem::setShaderResources(char *ubufData,
    #      const QSSGRenderCustomMaterial &inMaterial, const QByteArray
    #      &inPropertyName, const QVariant &propertyValue,
    #      QSSGRenderShaderValue::Type inPropertyType, QSSGRhiShaderPipeline
    #      &shaderPipeline)
    ubufData = self._memoryOf(ubufData, ctypes.c_char, True)
    self.uglySide.call(
        'ritual_ZN24QSSGCustomMaterialSystem18setShaderResourcesEPcRK24QSSG'
        'RenderCustomMaterialRK10QByteArrayRK8QVariantN21QSSGRenderShaderVa'
        'lue4TypeER21QSSGRhiShaderPipeline',
        ubufData[0], self._addressOf(inMaterial),
        self._valueOf(inPropertyName), self._valueOf(propertyValue),
        inPropertyType.value, self._addressOf(shaderPipeline),
    )

  @overload(QSSGRenderContextInterface)
  @overload(NoneType)
  def setRenderContextInterface(
      self,
      inContext: Optional[QSSGRenderContextInterface],
  ) -> None:
    """
    Calls Qt's 'void QSSGCustomMaterialSystem::setRenderContextInterface(
    QSSGRenderContextInterface *inContext)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustommaterialsystem.html

    Parameters
    ----------

    inContext : Optional[QSSGRenderContextInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGCustomMaterialSystem::setRenderContextInterface(
    #      QSSGRenderContextInterface *inContext)
    self.uglySide.call(
        'ritual_ZN24QSSGCustomMaterialSystem25setRenderContextInterfaceEP26'
        'QSSGRenderContextInterface',
        self._addressOf(inContext),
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
    'QSSGCustomMaterialSystem::QSSGCustomMaterialSystem()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustommaterialsystem.html
    """
    #  QSSGCustomMaterialSystem::QSSGCustomMaterialSystem()
    self._noteCreation(QSSGCustomMaterialSystem, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN24QSSGCustomMaterialSystemC1Ev',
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

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSSGCustomMaterialSystem::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustommaterialsystem.html
    """
    #  void QSSGCustomMaterialSystem::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN24QSSGCustomMaterialSystem22releaseCachedResourcesEv',
    )

  @overload(QSSGRenderModel, QSSGRenderSubset, QSSGRenderCustomMaterial)
  def prepareForRender(
      self,
      inModel: QSSGRenderModel,
      inSubset: QSSGRenderSubset,
      inMaterial: QSSGRenderCustomMaterial,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGCustomMaterialSystem::prepareForRender(const
    QSSGRenderModel &inModel, const QSSGRenderSubset &inSubset,
    QSSGRenderCustomMaterial &inMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustommaterialsystem.html#prepareForRender

    Parameters
    ----------

    inModel : QSSGRenderModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inSubset : QSSGRenderSubset
      Passed on as a value: Qt reads the C++ QSSGRenderSubset, which stays
      Python's own.

    inMaterial : QSSGRenderCustomMaterial
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSSGCustomMaterialSystem::prepareForRender(const QSSGRenderModel
    #      &inModel, const QSSGRenderSubset &inSubset,
    #      QSSGRenderCustomMaterial &inMaterial)
    return self.uglySide.call(
        'ritual_ZN24QSSGCustomMaterialSystem16prepareForRenderERK15QSSGRend'
        'erModelRK16QSSGRenderSubsetR24QSSGRenderCustomMaterial',
        self._addressOf(inModel), self._valueOf(inSubset),
        self._addressOf(inMaterial),
    )

  @overload(
      QSSGRhiGraphicsPipelineState, QSSGRenderCustomMaterial,
      QSSGSubsetRenderable, QSSGShaderDefaultMaterialKeyProperties,
      QSSGShaderFeatures, QSSGUserShaderAugmentation,
  )
  @overload(
      NoneType, QSSGRenderCustomMaterial, QSSGSubsetRenderable,
      QSSGShaderDefaultMaterialKeyProperties, QSSGShaderFeatures,
      QSSGUserShaderAugmentation,
  )
  def shadersForCustomMaterial(
      self,
      ps: Optional[QSSGRhiGraphicsPipelineState],
      material: QSSGRenderCustomMaterial,
      renderable: QSSGSubsetRenderable,
      defaultMaterialShaderKeyProperties: QSSGShaderDefaultMaterialKeyProperties,
      featureSet: QSSGShaderFeatures,
      shaderAugmentation: QSSGUserShaderAugmentation,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGCustomMaterialSystem::shadersForCustomMaterial(
    QSSGRhiGraphicsPipelineState *ps, const QSSGRenderCustomMaterial
    &material, QSSGSubsetRenderable &renderable, const
    QSSGShaderDefaultMaterialKeyProperties
    &defaultMaterialShaderKeyProperties, const QSSGShaderFeatures
    &featureSet, const QSSGUserShaderAugmentation &shaderAugmentation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustommaterialsystem.html

    Parameters
    ----------

    ps : Optional[QSSGRhiGraphicsPipelineState]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    material : QSSGRenderCustomMaterial
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    renderable : QSSGSubsetRenderable
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    defaultMaterialShaderKeyProperties : QSSGShaderDefaultMaterialKeyProperties
      Passed on as a value: Qt reads the C++
      QSSGShaderDefaultMaterialKeyProperties, which stays Python's own.

    featureSet : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    shaderAugmentation : QSSGUserShaderAugmentation
      Passed on as a value: Qt reads the C++ QSSGUserShaderAugmentation,
      which stays Python's own.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGCustomMaterialSystem::shadersForCustomMaterial(
    #      QSSGRhiGraphicsPipelineState *ps, const QSSGRenderCustomMaterial
    #      &material, QSSGSubsetRenderable &renderable, const
    #      QSSGShaderDefaultMaterialKeyProperties
    #      &defaultMaterialShaderKeyProperties, const QSSGShaderFeatures
    #      &featureSet, const QSSGUserShaderAugmentation &shaderAugmentation)
    address = self.uglySide.call(
        'ritual_ZN24QSSGCustomMaterialSystem24shadersForCustomMaterialEP28Q'
        'SSGRhiGraphicsPipelineStateRK24QSSGRenderCustomMaterialR20QSSGSubs'
        'etRenderableRK38QSSGShaderDefaultMaterialKeyPropertiesRK18QSSGShad'
        'erFeaturesRK26QSSGUserShaderAugmentation',
        self._addressOf(ps), self._addressOf(material),
        self._addressOf(renderable),
        self._valueOf(defaultMaterialShaderKeyProperties),
        self._valueOf(featureSet), self._valueOf(shaderAugmentation),
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGCustomMaterialSystem__ssp_QSSGRhiShaderPipeline')

  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, NoneType, QSSGRenderTextureCubeFace,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, NoneType, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QMatrix4x4,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, QMatrix4x4,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      QMatrix4x4,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, NoneType, QSSGRenderTextureCubeFace,
      QMatrix4x4,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, NoneType, QSSGRenderTextureCubeFace,
      NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QMatrix4x4,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, QMatrix4x4,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, QSSGRenderCamera, QSSGRenderTextureCubeFace, QMatrix4x4,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, NoneType, QSSGRenderTextureCubeFace, QMatrix4x4,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, NoneType, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QMatrix4x4, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QMatrix4x4, NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType, NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, QMatrix4x4, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, QMatrix4x4, NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, NoneType, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, NoneType, NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      QMatrix4x4, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      QMatrix4x4, NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      NoneType, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      NoneType, NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, NoneType, QSSGRenderTextureCubeFace,
      QMatrix4x4, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, NoneType, QSSGRenderTextureCubeFace,
      QMatrix4x4, NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, NoneType, QSSGRenderTextureCubeFace,
      NoneType, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, NoneType, QSSGRenderTextureCubeFace,
      NoneType, NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QMatrix4x4, QSSGReflectionMapEntry,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QMatrix4x4, NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType, QSSGReflectionMapEntry,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType, NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, QMatrix4x4, QSSGReflectionMapEntry,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, QMatrix4x4, NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, NoneType, QSSGReflectionMapEntry,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, NoneType, NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, QSSGRenderCamera, QSSGRenderTextureCubeFace, QMatrix4x4,
      QSSGReflectionMapEntry,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, QSSGRenderCamera, QSSGRenderTextureCubeFace, QMatrix4x4,
      NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType,
      QSSGReflectionMapEntry,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType, NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, NoneType, QSSGRenderTextureCubeFace, QMatrix4x4,
      QSSGReflectionMapEntry,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, NoneType, QSSGRenderTextureCubeFace, QMatrix4x4, NoneType,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, NoneType, QSSGRenderTextureCubeFace, NoneType,
      QSSGReflectionMapEntry,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, NoneType, QSSGRenderTextureCubeFace, NoneType, NoneType,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QMatrix4x4, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QMatrix4x4, NoneType, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType, NoneType, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, QMatrix4x4, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, QMatrix4x4, NoneType, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, NoneType, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, NoneType, NoneType, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      QMatrix4x4, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      QMatrix4x4, NoneType, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      NoneType, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      NoneType, NoneType, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, NoneType, QSSGRenderTextureCubeFace,
      QMatrix4x4, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, NoneType, QSSGRenderTextureCubeFace,
      QMatrix4x4, NoneType, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, NoneType, QSSGRenderTextureCubeFace,
      NoneType, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiGraphicsPipelineState, object, QSSGSubsetRenderable,
      QSSGShaderFeatures, QSSGRenderCustomMaterial, QSSGLayerRenderData,
      NoneType, int, int, bool, NoneType, QSSGRenderTextureCubeFace,
      NoneType, NoneType, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QMatrix4x4, QSSGReflectionMapEntry, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QMatrix4x4, NoneType, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType, QSSGReflectionMapEntry, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType, NoneType, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, QMatrix4x4, QSSGReflectionMapEntry, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, QMatrix4x4, NoneType, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, NoneType, QSSGReflectionMapEntry, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData,
      QRhiRenderPassDescriptor, int, int, bool, NoneType,
      QSSGRenderTextureCubeFace, NoneType, NoneType, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, QSSGRenderCamera, QSSGRenderTextureCubeFace, QMatrix4x4,
      QSSGReflectionMapEntry, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, QSSGRenderCamera, QSSGRenderTextureCubeFace, QMatrix4x4,
      NoneType, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType,
      QSSGReflectionMapEntry, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType, NoneType,
      bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, NoneType, QSSGRenderTextureCubeFace, QMatrix4x4,
      QSSGReflectionMapEntry, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, NoneType, QSSGRenderTextureCubeFace, QMatrix4x4, NoneType, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, NoneType, QSSGRenderTextureCubeFace, NoneType,
      QSSGReflectionMapEntry, bool,
  )
  @overload(
      NoneType, object, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGRenderCustomMaterial, QSSGLayerRenderData, NoneType, int, int,
      bool, NoneType, QSSGRenderTextureCubeFace, NoneType, NoneType, bool,
  )
  def rhiPrepareRenderable(
      self,
      ps: Optional[QSSGRhiGraphicsPipelineState],
      passKey: object,
      renderable: QSSGSubsetRenderable,
      featureSet: QSSGShaderFeatures,
      material: QSSGRenderCustomMaterial,
      layerData: QSSGLayerRenderData,
      renderPassDescriptor: Optional[QRhiRenderPassDescriptor],
      samples: int,
      viewCount: int,
      screenMapPass: bool,
      camera: Optional[QSSGRenderCamera],
      cubeFace: QSSGRenderTextureCubeFace,
      modelViewProjection: Optional[QMatrix4x4] = None,
      entry: Optional[QSSGReflectionMapEntry] = None,
      oit: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSSGCustomMaterialSystem::rhiPrepareRenderable(
    QSSGRhiGraphicsPipelineState *ps, QSSGPassKey passKey,
    QSSGSubsetRenderable &renderable, const QSSGShaderFeatures &featureSet,
    const QSSGRenderCustomMaterial &material, const QSSGLayerRenderData
    &layerData, QRhiRenderPassDescriptor *renderPassDescriptor, int samples,
    int viewCount, bool screenMapPass, QSSGRenderCamera *camera,
    QSSGRenderTextureCubeFace cubeFace, QMatrix4x4 *modelViewProjection,
    QSSGReflectionMapEntry *entry, bool oit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustommaterialsystem.html#rhiPrepareRenderable

    Parameters
    ----------

    ps : Optional[QSSGRhiGraphicsPipelineState]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    passKey : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    renderable : QSSGSubsetRenderable
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    featureSet : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    material : QSSGRenderCustomMaterial
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    layerData : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    renderPassDescriptor : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    samples : int
      Passed on as it is.

    viewCount : int
      Passed on as it is.

    screenMapPass : bool
      Passed on as it is.

    camera : Optional[QSSGRenderCamera]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cubeFace : QSSGRenderTextureCubeFace
      Passed on as its number.

    modelViewProjection : Optional[QMatrix4x4]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    entry : Optional[QSSGReflectionMapEntry]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    oit : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSSGCustomMaterialSystem::rhiPrepareRenderable(
    #      QSSGRhiGraphicsPipelineState *ps, QSSGPassKey passKey,
    #      QSSGSubsetRenderable &renderable, const QSSGShaderFeatures
    #      &featureSet, const QSSGRenderCustomMaterial &material, const
    #      QSSGLayerRenderData &layerData, QRhiRenderPassDescriptor
    #      *renderPassDescriptor, int samples, int viewCount, bool
    #      screenMapPass, QSSGRenderCamera *camera, QSSGRenderTextureCubeFace
    #      cubeFace, QMatrix4x4 *modelViewProjection, QSSGReflectionMapEntry
    #      *entry, bool oit)
    passKey = self._memoryOf(passKey, None, True)
    self.uglySide.call(
        'ritual_ZN24QSSGCustomMaterialSystem20rhiPrepareRenderableEP28QSSGR'
        'hiGraphicsPipelineStatePvR20QSSGSubsetRenderableRK18QSSGShaderFeat'
        'uresRK24QSSGRenderCustomMaterialRK19QSSGLayerRenderDataP24QRhiRend'
        'erPassDescriptoriibP16QSSGRenderCamera25QSSGRenderTextureCubeFaceP'
        '10QMatrix4x4P22QSSGReflectionMapEntryb',
        self._addressOf(ps), passKey[0], self._addressOf(renderable),
        self._valueOf(featureSet), self._addressOf(material),
        self._addressOf(layerData), self._addressOf(renderPassDescriptor),
        samples, viewCount, screenMapPass, self._addressOf(camera),
        cubeFace.value, self._addressOf(modelViewProjection),
        self._addressOf(entry), oit,
    )

  @overload(object, QSSGRenderCustomMaterial, QSSGRhiShaderPipeline)
  def applyRhiShaderPropertyValues(
      self,
      ubufData: object,
      inMaterial: QSSGRenderCustomMaterial,
      shaderPipeline: QSSGRhiShaderPipeline,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGCustomMaterialSystem::applyRhiShaderPropertyValues(char *ubufData,
    const QSSGRenderCustomMaterial &inMaterial, QSSGRhiShaderPipeline
    &shaderPipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustommaterialsystem.html

    Parameters
    ----------

    ubufData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    inMaterial : QSSGRenderCustomMaterial
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    shaderPipeline : QSSGRhiShaderPipeline
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGCustomMaterialSystem::applyRhiShaderPropertyValues(char
    #      *ubufData, const QSSGRenderCustomMaterial &inMaterial,
    #      QSSGRhiShaderPipeline &shaderPipeline)
    ubufData = self._memoryOf(ubufData, ctypes.c_char, True)
    self.uglySide.call(
        'ritual_ZN24QSSGCustomMaterialSystem28applyRhiShaderPropertyValuesE'
        'PcRK24QSSGRenderCustomMaterialR21QSSGRhiShaderPipeline',
        ubufData[0], self._addressOf(inMaterial),
        self._addressOf(shaderPipeline),
    )

  @overload(
      QSSGRhiContext, QSSGSubsetRenderable, QSSGRenderTextureCubeFace,
      QSSGRhiGraphicsPipelineState,
  )
  @overload(
      NoneType, QSSGSubsetRenderable, QSSGRenderTextureCubeFace,
      QSSGRhiGraphicsPipelineState,
  )
  @overload(
      QSSGRhiContext, QSSGSubsetRenderable, QSSGRenderTextureCubeFace,
      QSSGRhiGraphicsPipelineState, int,
  )
  @overload(
      NoneType, QSSGSubsetRenderable, QSSGRenderTextureCubeFace,
      QSSGRhiGraphicsPipelineState, int,
  )
  def rhiRenderRenderable(
      self,
      rhiCtx: Optional[QSSGRhiContext],
      renderable: QSSGSubsetRenderable,
      cubeFace: QSSGRenderTextureCubeFace,
      state: QSSGRhiGraphicsPipelineState,
      userPassIndex: int = -1,
  ) -> bool:
    """
    Calls Qt's 'void
    QSSGCustomMaterialSystem::rhiRenderRenderable(QSSGRhiContext *rhiCtx,
    QSSGSubsetRenderable &renderable, bool *needsSetViewport,
    QSSGRenderTextureCubeFace cubeFace, const QSSGRhiGraphicsPipelineState
    &state, qsizetype userPassIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustommaterialsystem.html#rhiRenderRenderable

    Parameters
    ----------

    rhiCtx : Optional[QSSGRhiContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderable : QSSGSubsetRenderable
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    cubeFace : QSSGRenderTextureCubeFace
      Passed on as its number.

    state : QSSGRhiGraphicsPipelineState
      Passed on as a value: Qt reads the C++ QSSGRhiGraphicsPipelineState,
      which stays Python's own.

    userPassIndex : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    bool
      What Qt left in 'needsSetViewport', in that order.
    """
    #  void QSSGCustomMaterialSystem::rhiRenderRenderable(QSSGRhiContext
    #      *rhiCtx, QSSGSubsetRenderable &renderable, bool *needsSetViewport,
    #      QSSGRenderTextureCubeFace cubeFace, const
    #      QSSGRhiGraphicsPipelineState &state, qsizetype userPassIndex)
    needsSetViewport = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN24QSSGCustomMaterialSystem19rhiRenderRenderableEP14QSSGRh'
        'iContextR20QSSGSubsetRenderablePb25QSSGRenderTextureCubeFaceRK28QS'
        'SGRhiGraphicsPipelineStatex',
        self._addressOf(rhiCtx), self._addressOf(renderable),
        ctypes.addressof(needsSetViewport), cubeFace.value,
        self._valueOf(state), userPassIndex,
    )
    return needsSetViewport.value

  @staticmethod
  def updateUniformsForCustomMaterial(*__, **_) -> Never:
    """
    Qt's 'void QSSGCustomMaterialSystem::updateUniformsForCustomMaterial(
    QSSGRhiShaderPipeline &shaderPipeline, QSSGRhiContext *rhiCtx, const
    QSSGLayerRenderData &inData, char *ubufData, QSSGRhiGraphicsPipelineState
    *ps, const QSSGRenderCustomMaterial &material, QSSGSubsetRenderable
    &renderable, const QSSGRenderCameraList &cameras, const QVector2D
    *depthAdjust, const QMatrix4x4 *alteredModelViewProjection)': names
    'QSSGRenderCameraList', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGCustomMaterialSystem.updateUniformsForCustomMaterial' has no "
        "cute function yet. Qt's 'void "
        "QSSGCustomMaterialSystem::updateUniformsForCustomMaterial(QSSGRhiSh"
        "aderPipeline &shaderPipeline, QSSGRhiContext *rhiCtx, const "
        "QSSGLayerRenderData &inData, char *ubufData, "
        "QSSGRhiGraphicsPipelineState *ps, const QSSGRenderCustomMaterial "
        "&material, QSSGSubsetRenderable &renderable, const "
        "QSSGRenderCameraList &cameras, const QVector2D *depthAdjust, const "
        "QMatrix4x4 *alteredModelViewProjection)': names "
        "'QSSGRenderCameraList', which has no cute class yet.")
