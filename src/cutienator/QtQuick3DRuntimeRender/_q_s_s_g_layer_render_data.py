"""
QSSGLayerRenderData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGLayerRenderData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderResult, QSSGGlobalRenderNodeData, QSSGLightmapBaker
from . import QSSGRenderLayer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QMatrix4x4, QRhiTexture, QVector3D
  from . import QSSGDefaultMaterialPreparationResult, QSSGFrameData
  from . import QSSGLayerRenderPreparationResultFlags, QSSGModelContext
  from . import QSSGOITRenderContext, QSSGRenderCamera, QSSGRenderCameraData
  from . import QSSGRenderContextInterface, QSSGRenderCustomMaterial
  from . import QSSGRenderDefaultMaterial, QSSGRenderItem2D, QSSGRenderNode
  from . import QSSGRenderableNodeEntry, QSSGRenderableObjectFlags
  from . import QSSGRenderableObjectHandle, QSSGRenderer, QSSGRhiContext
  from . import QSSGRhiGraphicsPipelineState, QSSGRhiRenderableTexture
  from . import QSSGShaderDefaultMaterialKeyProperties, QSSGShaderFeatures
  from . import QSSGShaderParticleMaterialKeyProperties, QSSGSubsetRenderable
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiTexture = WAIT['QRhiTexture']
  QSSGFrameData = WAIT['QSSGFrameData']
  QSSGLayerRenderPreparationResultFlags = WAIT['QSSGLayerRenderPreparationResultFlags']
  QSSGModelContext = WAIT['QSSGModelContext']
  QSSGRenderCamera = WAIT['QSSGRenderCamera']
  QSSGRenderCameraData = WAIT['QSSGRenderCameraData']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderCustomMaterial = WAIT['QSSGRenderCustomMaterial']
  QSSGRenderDefaultMaterial = WAIT['QSSGRenderDefaultMaterial']
  QSSGRenderNode = WAIT['QSSGRenderNode']
  QSSGRenderableNodeEntry = WAIT['QSSGRenderableNodeEntry']
  QSSGRenderableObjectFlags = WAIT['QSSGRenderableObjectFlags']
  QSSGRenderer = WAIT['QSSGRenderer']
  QSSGRhiContext = WAIT['QSSGRhiContext']
  QSSGShaderFeatures = WAIT['QSSGShaderFeatures']
  QSSGSubsetRenderable = WAIT['QSSGSubsetRenderable']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGLayerRenderData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLayerRenderData: a plain Python object standing
  in front of one C++ QSSGLayerRenderData.

  What exists
  -----------

  Every function of Qt's QSSGLayerRenderData that has a ritual and that
  Python can call so far, 46 names in all: 'prepareParticlesForRender',
  'prepareResourceLoaders', 'prepareForRender',
  'prepareReflectionProbesForRender', 'getSortedOpaqueRenderableObjects',
  'getSortedTransparentRenderableObjects',
  'getSortedScreenTextureRenderableObjects', 'getRenderableItem2Ds',
  'getSortedRenderedDepthWriteObjects',
  'getSortedrenderedOpaqueDepthPrepassObjects', 'resetForFrame',
  'getFrameData', 'getShaderFeatures', 'getPipelineState',
  'initializeLightmapBaking', 'maybeProcessLightmapBaking', 'activeCamera',
  'getCameraRenderData', 'setLightmapTexture', 'getLightmapTexture',
  'setBonemapTexture', 'getBonemapTexture', 'contextInterface',
  'isZPrePassActive', 'setZPrePassPrepResult',
  'getDefaultMaterialPropertyTable', 'getParticleMaterialPropertyTable',
  'globalRenderProperties', 'getOitRenderContext',
  'getOitRenderContextConst', 'prepareInstancing', 'getRenderResult',
  'resolveLayerIblTexture', 'getCurrent', 'saveRenderState',
  'restoreRenderState', 'setTonemapFeatures', 'getGlobalTransform',
  'getInstanceTransforms', 'getGlobalOpacity', 'getCameraDataImpl',
  'prepareDefaultMaterialForRender', 'prepareCustomMaterialForRender',
  'updateFilteredLayerNodes', 'ensureCachedCameraDatas',
  'updateSortedDepthObjectsListImp'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QSSGLayerRenderData that Python
  can read are attributes, 52 in all: 'reflectionMapPass', 'zPrePassPass',
  'ssaoMapPass', 'depthMapPass', 'depthMapPassMS', 'skyMaterialPass',
  'screenMapPass', 'reflectionPass', 'item2DPass', 'skyboxPass',
  'skyMaterialBackgroundPass', 'skyboxCubeMapPass', 'userRenderPasses',
  'opaquePass', 'transparentPass', 'oitRenderPass', 'oitCompositePass',
  'infiniteGridPass', 'debugDrawPass', 'normalPass', 'motionVectorMapPass',
  'layer', 'renderer', 'renderableModels', 'renderableParticles',
  'bakedLightingModels', 'renderedBakedLightingModels', 'renderedItem2Ds',
  'layerPrepResult', 'modelContexts',
  'nonExplicitCameraWithLayerMaskWarningShown', 'tooManyLightsWarningShown',
  'tooManyDirectionalLightsWarningShown', 'oitWarningUnsupportedShown',
  'oitWarningInvalidBlendModeShown', 'orderIndependentTransparencyEnabled',
  'disableMainPasses', 'skyMaterialTexture', 'generatedShaderString',
  'defaultMaterialShaderKeyProperties',
  'particleMaterialShaderKeyProperties', 'frameData', 'ps', 'features',
  'version', 'stateGeneration', 'particlesEnabled', 'hasDepthWriteObjects',
  'zPrePassActive', 'renderablesModifiedByExtension',
  'depthPrepassObjectsState', 'oitRenderContext'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGLayerRenderData::~QSSGLayerRenderData()': the destructor:
    Python never removes a C++ QSSGLayerRenderData.
  - Qt's 'void QSSGLayerRenderData::setVertexInputPresence(const
    QSSGRenderableObjectFlags &renderableFlags, QSSGShaderDefaultMaterialKey
    &key)': names 'QSSGShaderDefaultMaterialKey', which has no cute class
    yet.
  - Qt's 'bool
    QSSGLayerRenderData::prepareModelsForRender(QSSGRenderContextInterface
    &ctx, const RenderableNodeEntries &renderableModels,
    QSSGLayerRenderPreparationResultFlags &ioFlags, const
    QSSGRenderCameraList &allCameras, const QSSGRenderCameraDataList
    &allCameraData, TModelContextPtrList &modelContexts,
    QSSGRenderableObjectList &opaqueObjects, QSSGRenderableObjectList
    &transparentObjects, QSSGRenderableObjectList &screenTextureObjects,
    float lodThreshold)': names 'QSSGRenderCameraList', which has no cute
    class yet.
  - Qt's 'qsizetype QSSGLayerRenderData::frustumCullingInline(const
    QSSGClippingFrustum &clipFrustum, QSSGRenderableObjectList
    &renderables)': names 'QSSGRenderableObjectList', which has no cute class
    yet.
  - Qt's 'qsizetype QSSGLayerRenderData::filterLayerMaskInline(quint32
    layerMask, QSSGRenderableObjectList &renderables)': names
    'QSSGRenderableObjectList', which has no cute class yet.
  - Qt's 'const QVector<QSSGBakedLightingModel>
    &QSSGLayerRenderData::getSortedBakedLightingModels()': gives
    'QVector<QSSGBakedLightingModel>', which has no cute class yet.
  - Qt's 'void QSSGLayerRenderData::getShadowCastingObjects(const
    QSSGRenderCamera &camera, QSSGRenderableObjectList &outObjects,
    QSSGBounds3 &outBoundsCasting, QSSGBounds3 &outBoundsReceiving)': names
    'QSSGRenderableObjectList', which has no cute class yet.
  - Qt's 'QSSGRenderGraphObject *QSSGLayerRenderData::getCamera(QSSGCameraId
    id) const': names the enum 'QSSGCameraId', whose class cannot be named
    here.
  - Qt's 'QSSGRenderCameraData QSSGLayerRenderData::getCameraRenderData(const
    QSSGRenderCamera *camera) const': takes in Python what
    'QSSGRenderCameraData QSSGLayerRenderData::getCameraRenderData(const
    QSSGRenderCamera *camera)' takes.
  - Qt's 'const QSSGRenderShadowMapPtr
    &QSSGLayerRenderData::requestShadowMapManager()': gives
    'std::shared_ptr<QSSGRenderShadowMap>', which has no cute class yet.
  - Qt's 'const QSSGRenderReflectionMapPtr
    &QSSGLayerRenderData::requestReflectionMapManager()': gives
    'std::shared_ptr<QSSGRenderReflectionMap>', which has no cute class yet.
  - Qt's 'const QSSGRenderSkyMaterialManagerPtr
    &QSSGLayerRenderData::requestSkyMaterialManager()': gives
    'std::shared_ptr<QSSGRenderSkyMaterialManager>', which has no cute class
    yet.
  - Qt's 'const QSSGUserRenderPassManagerPtr
    &QSSGLayerRenderData::requestUserRenderPassManager()': gives
    'std::shared_ptr<QSSGUserRenderPassManager>', which has no cute class
    yet.
  - Qt's 'const QSSGRenderMotionVectorMapPtr
    &QSSGLayerRenderData::requestMotionVectorMapManager()': gives
    'std::shared_ptr<QSSGRenderMotionVectorMap>', which has no cute class
    yet.
  - Qt's 'const QSSGRenderShadowMapPtr
    &QSSGLayerRenderData::getShadowMapManager() const': gives
    'std::shared_ptr<QSSGRenderShadowMap>', which has no cute class yet.
  - Qt's 'const QSSGRenderReflectionMapPtr
    &QSSGLayerRenderData::getReflectionMapManager() const': gives
    'std::shared_ptr<QSSGRenderReflectionMap>', which has no cute class yet.
  - Qt's 'const QSSGRenderSkyMaterialManagerPtr
    &QSSGLayerRenderData::getSkyMaterialManager() const': gives
    'std::shared_ptr<QSSGRenderSkyMaterialManager>', which has no cute class
    yet.
  - Qt's 'const QSSGUserRenderPassManagerPtr
    &QSSGLayerRenderData::getUserRenderPassManager() const': gives
    'std::shared_ptr<QSSGUserRenderPassManager>', which has no cute class
    yet.
  - Qt's 'const QSSGRenderMotionVectorMapPtr
    &QSSGLayerRenderData::getMotionvectorMapManager() const': gives
    'std::shared_ptr<QSSGRenderMotionVectorMap>', which has no cute class
    yet.
  - Qt's 'const QSSGRhiRenderableTexture
    *QSSGLayerRenderData::getRenderResult(QSSGRenderResult::Key id) const':
    takes in Python what 'QSSGRhiRenderableTexture
    *QSSGLayerRenderData::getRenderResult(QSSGRenderResult::Key id)' takes.
  - Qt's 'const std::unique_ptr<QSSGPerFrameAllocator>
    &QSSGLayerRenderData::perFrameAllocator(QSSGRenderContextInterface
    &ctx)': gives 'std::unique_ptr<QSSGPerFrameAllocator>', which has no cute
    class yet.
  - Qt's 'QSSGPrepContextId
    QSSGLayerRenderData::getOrCreateExtensionContext(const
    QSSGRenderExtension &ext, QSSGRenderCamera *camera, quint32 slot)': gives
    the enum 'QSSGPrepContextId', whose class cannot be named here.
  - Qt's 'QSSGRenderablesId
    QSSGLayerRenderData::createRenderables(QSSGPrepContextId prepId, const
    QSSGNodeIdList &nodes, QSSGRenderHelpers::CreateFlags createFlags)':
    names the enum 'QSSGPrepContextId', whose class cannot be named here.
  - Qt's 'void QSSGLayerRenderData::setGlobalTransform(QSSGRenderablesId
    renderablesId, const QSSGRenderModel &model, const QMatrix4x4 &mvp)':
    names the enum 'QSSGRenderablesId', whose class cannot be named here.
  - Qt's 'QMatrix4x4
    QSSGLayerRenderData::getGlobalTransform(QSSGPrepContextId prepId, const
    QSSGRenderModel &model)': names the enum 'QSSGPrepContextId', whose class
    cannot be named here.
  - Qt's 'void QSSGLayerRenderData::setGlobalOpacity(QSSGRenderablesId
    renderablesId, const QSSGRenderModel &model, float opacity)': names the
    enum 'QSSGRenderablesId', whose class cannot be named here.
  - Qt's 'float QSSGLayerRenderData::getGlobalOpacity(QSSGPrepContextId
    prepId, const QSSGRenderModel &model)': names the enum
    'QSSGPrepContextId', whose class cannot be named here.
  - Qt's 'void QSSGLayerRenderData::setModelMaterials(QSSGRenderablesId
    renderablesId, const QSSGRenderModel &model, const QList<QSSGResourceId>
    &materials)': names the enum 'QSSGRenderablesId', whose class cannot be
    named here.
  - Qt's 'void QSSGLayerRenderData::setModelMaterials(const QSSGRenderablesId
    renderablesId, const QList<QSSGResourceId> &materials)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QSSGPrepResultId
    QSSGLayerRenderData::prepareModelsForRender(QSSGRenderContextInterface
    &contextInterface, QSSGPrepContextId prepId, QSSGRenderablesId
    renderablesId, float lodThreshold)': names the enum 'QSSGPrepContextId',
    whose class cannot be named here.
  - Qt's 'QMatrix4x4
    QSSGLayerRenderData::getGlobalTransform(QSSGRenderNodeHandle h, const
    QMatrix4x4 &defaultValue) const': takes a type Python has no way to hand
    over yet.
  - Qt's 'QMatrix4x4
    QSSGLayerRenderData::getGlobalTransform(QSSGRenderNodeHandle h) const':
    takes a type Python has no way to hand over yet.
  - Qt's 'QMatrix3x3
    QSSGLayerRenderData::getNormalMatrix(QSSGRenderNodeHandle h) const':
    takes a type Python has no way to hand over yet.
  - Qt's 'QMatrix3x3 QSSGLayerRenderData::getNormalMatrix(const
    QSSGRenderModel &model) const': gives a type Python has no way to take
    yet.
  - Qt's 'InstanceTransforms
    QSSGLayerRenderData::getInstanceTransforms(QSSGRenderNodeHandle h)
    const': takes a type Python has no way to hand over yet.
  - Qt's 'float QSSGLayerRenderData::getGlobalOpacity(QSSGRenderNodeHandle h,
    float defaultValue) const': takes a type Python has no way to hand over
    yet.
  - Qt's 'QSSGRenderItem2DData::Item2DRenderer
    QSSGLayerRenderData::getItem2DRenderer(const QSSGRenderItem2D &item)
    const': gives a type Python has no way to take yet.
  - Qt's 'void
    QSSGLayerRenderData::prepareRenderables(QSSGRenderContextInterface &ctx,
    QSSGPrepResultId prepId, QRhiRenderPassDescriptor *renderPassDescriptor,
    const QSSGRhiGraphicsPipelineState &ps, QSSGRenderablesFilters filter)':
    names the enum 'QSSGPrepResultId', whose class cannot be named here.
  - Qt's 'void
    QSSGLayerRenderData::renderRenderables(QSSGRenderContextInterface &ctx,
    QSSGPrepResultId prepId)': names the enum 'QSSGPrepResultId', whose class
    cannot be named here.
  - Qt's 'QSSGNodeIdList QSSGLayerRenderData::filter(const
    QSSGGlobalRenderNodeData::LayerNodeView &layerNodes, quint32 layerMask,
    quint32 typeMask)': names 'QSSGGlobalRenderNodeData::LayerNodeView',
    which has no cute class yet.
  - Qt's 'void QSSGLayerRenderData::categorizeAndFilterNodes(const
    QSSGGlobalRenderNodeData::LayerNodeView &layerNodes,
    QSSGLayerRenderData::NodeCollection &nodeCollection, quint32 layerMask)':
    names 'QSSGGlobalRenderNodeData::LayerNodeView', which has no cute class
    yet.
  - Qt's 'const QSSGRenderCameraDataList
    &QSSGLayerRenderData::getCachedCameraDatas()': gives
    'QVarLengthArray<QSSGRenderCameraData, 2>', which has no cute class yet.
  - Qt's 'reads the data member QSSGModelsView &
    QSSGLayerRenderData::modelsView': gives 'QSSGDataView<QSSGRenderModel
    *>', which has no cute class yet.
  - Qt's 'reads the data member QSSGParticlesView &
    QSSGLayerRenderData::particlesView': gives
    'QSSGDataView<QSSGRenderParticles *>', which has no cute class yet.
  - Qt's 'reads the data member QSSGItem2DsView &
    QSSGLayerRenderData::item2DsView': gives 'QSSGDataView<QSSGRenderItem2D
    *>', which has no cute class yet.
  - Qt's 'reads the data member QSSGCamerasView &
    QSSGLayerRenderData::camerasView': gives 'QSSGDataView<QSSGRenderCamera
    *>', which has no cute class yet.
  - Qt's 'reads the data member QSSGLightsView &
    QSSGLayerRenderData::lightsView': gives 'QSSGDataView<QSSGRenderLight
    *>', which has no cute class yet.
  - Qt's 'reads the data member QSSGReflectionProbesView &
    QSSGLayerRenderData::reflectionProbesView': gives
    'QSSGDataView<QSSGRenderReflectionProbe *>', which has no cute class yet.
  - Qt's 'reads the data member QSSGNonCategorizedView &
    QSSGLayerRenderData::nonCategorizedView': gives
    'QSSGDataView<QSSGRenderNode *>', which has no cute class yet.

  What has no ritual
  ------------------

  10 of the 100 functions Qt declares: 3 cannot be called and cannot be
  called through the meta-object and cannot be copied; 2 not a gap; 2 leans
  on 'QSSGRenderModelData; 2 leans on 'QSSGRenderItem2DData; 1 takes or gives
  a type that cannot be passed yet.

  What to expect
  --------------

  - The C++ QSSGLayerRenderData is created at the first use, not by
    'QSSGLayerRenderData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGLayerRenderData.
  - Each name of Qt's QSSGLayerRenderData that has no cute function yet,
    'calculateGlobalVariables', 'categorizeAndFilterNodes',
    'createRenderables', 'filter', 'filterLayerMaskInline',
    'frustumCullingInline', 'getCachedCameraDatas', 'getCamera',
    'getItem2DMvps', 'getItem2DRenderer', 'getModelMvps',
    'getMotionvectorMapManager', 'getNormalMatrix',
    'getOrCreateExtensionContext', 'getReflectionMapManager',
    'getShadowCastingObjects', 'getShadowMapManager',
    'getSkyMaterialManager', 'getSortedBakedLightingModels',
    'getUserRenderPassManager', 'perFrameAllocator', 'prepareImageForRender',
    'prepareModelBoneTextures', 'prepareModelsForRender',
    'prepareRenderables', 'renderRenderables',
    'requestMotionVectorMapManager', 'requestReflectionMapManager',
    'requestShadowMapManager', 'requestSkyMaterialManager',
    'requestUserRenderPassManager', 'setGlobalOpacity', 'setGlobalTransform',
    'setModelMaterials', 'setVertexInputPresence', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGLayerRenderData, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Enum(CuteNum):
    """
    The enum 'QSSGLayerRenderData::Enum' of Qt, with the 2 names Qt gives in
    it.
    """

    MAX_AA_LEVELS = Kee[int](8)
    MAX_TEMPORAL_AA_LEVELS = Kee[int](2)

  #  The classes Qt writes inside QSSGLayerRenderData, each a class in here
  #  as in C++.

  class GlobalRenderProperties(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGLayerRenderData::GlobalRenderProperties: a
    plain Python object standing in front of one C++
    QSSGLayerRenderData::GlobalRenderProperties.

    C++ hands a QSSGLayerRenderData::GlobalRenderProperties around as a copy,
    so every C++ QSSGLayerRenderData::GlobalRenderProperties behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGLayerRenderData::GlobalRenderProperties yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSSGLayerRenderData::GlobalRenderProperties that Python can read are
    attributes, 3 in all: 'isYUpInFramebuffer', 'isYUpInNDC',
    'isClipDepthZeroToOne'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSSGLayerRenderData::GlobalRenderProperties::~GlobalRenderProperties(
      )': the destructor: Python removes its C++
      QSSGLayerRenderData::GlobalRenderProperties by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGLayerRenderData::GlobalRenderProperties is created at the
      first use, not by 'QSSGLayerRenderData::GlobalRenderProperties(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGLayerRenderData::GlobalRenderProperties back
      gives a copy the ritual made for Python, in a new cute
      QSSGLayerRenderData::GlobalRenderProperties.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGLayerRenderData::GlobalRenderProperties'

    #  Qt's '~QSSGLayerRenderData::GlobalRenderProperties()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGLayerRenderData::GlobalRenderProperties behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QSSGLayerRenderData22GlobalRenderPropertiesD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGLayerRenderData::GlobalRenderProperties,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    isYUpInFramebuffer = Field()
    isYUpInNDC = Field()
    isClipDepthZeroToOne = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @isYUpInFramebuffer.GET
    def _getIsYUpInFramebuffer(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGLayerRenderData::GlobalRenderProperties::isYUpInFramebuffer'.
      """
      #  reads the data member bool
      #      QSSGLayerRenderData::GlobalRenderProperties::isYUpInFramebuffer
      return self.uglySide.call(
          'ritual_get_19QSSGLayerRenderData22GlobalRenderProperties18isYUpI'
          'nFramebuffer',
      )

    @isYUpInNDC.GET
    def _getIsYUpInNDC(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGLayerRenderData::GlobalRenderProperties::isYUpInNDC'.
      """
      #  reads the data member bool
      #      QSSGLayerRenderData::GlobalRenderProperties::isYUpInNDC
      return self.uglySide.call(
          'ritual_get_19QSSGLayerRenderData22GlobalRenderProperties10isYUpI'
          'nNDC',
      )

    @isClipDepthZeroToOne.GET
    def _getIsClipDepthZeroToOne(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGLayerRenderData::GlobalRenderProperties::isClipDepthZeroToOne'.
      """
      #  reads the data member bool
      #      QSSGLayerRenderData::GlobalRenderProperties::
      #      isClipDepthZeroToOne
      return self.uglySide.call(
          'ritual_get_19QSSGLayerRenderData22GlobalRenderProperties20isClip'
          'DepthZeroToOne',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @isYUpInFramebuffer.SET
    def _setIsYUpInFramebuffer(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGLayerRenderData::GlobalRenderProperties::isYUpInFramebuffer'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isYUpInFramebuffer', value, bool)
      #  writes the data member bool
      #      QSSGLayerRenderData::GlobalRenderProperties::isYUpInFramebuffer
      self.uglySide.call(
          'ritual_set_19QSSGLayerRenderData22GlobalRenderProperties18isYUpI'
          'nFramebuffer',
          value,
      )

    @isYUpInNDC.SET
    def _setIsYUpInNDC(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGLayerRenderData::GlobalRenderProperties::isYUpInNDC'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isYUpInNDC', value, bool)
      #  writes the data member bool
      #      QSSGLayerRenderData::GlobalRenderProperties::isYUpInNDC
      self.uglySide.call(
          'ritual_set_19QSSGLayerRenderData22GlobalRenderProperties10isYUpI'
          'nNDC',
          value,
      )

    @isClipDepthZeroToOne.SET
    def _setIsClipDepthZeroToOne(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGLayerRenderData::GlobalRenderProperties::isClipDepthZeroToOne'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isClipDepthZeroToOne', value, bool)
      #  writes the data member bool
      #      QSSGLayerRenderData::GlobalRenderProperties::
      #      isClipDepthZeroToOne
      self.uglySide.call(
          'ritual_set_19QSSGLayerRenderData22GlobalRenderProperties20isClip'
          'DepthZeroToOne',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlobalRenderProperties:
      """
      Gives a new QSSGLayerRenderData::GlobalRenderProperties made by Qt's
      copy constructor: a C++ QSSGLayerRenderData::GlobalRenderProperties of
      its own, which Python owns, holding what this one holds.
      """
      return QSSGLayerRenderData.GlobalRenderProperties(self)

    def __deepcopy__(self, memo: dict) -> GlobalRenderProperties:
      """As '__copy__': C++ copies a QSSGLayerRenderData::GlobalRenderProperties whole."""
      return QSSGLayerRenderData.GlobalRenderProperties(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::GlobalRenderProperties::GlobalRenderProperties(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-globalrenderproperties.html
      """
      #  QSSGLayerRenderData::GlobalRenderProperties::
      #      GlobalRenderProperties()
      self._noteCreation(
          QSSGLayerRenderData.GlobalRenderProperties, lambda: Rituals.call(
              'ritual_ZN19QSSGLayerRenderData22GlobalRenderPropertiesC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGLayerRenderData.GlobalRenderProperties,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::GlobalRenderProperties::GlobalRenderProperties(
      const QSSGLayerRenderData::GlobalRenderProperties &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-globalrenderproperties.html

      Parameters
      ----------

      other : QSSGLayerRenderData.GlobalRenderProperties
        Passed on as a value: Qt reads the C++
        QSSGLayerRenderData::GlobalRenderProperties, which stays Python's
        own.
      """
      #  QSSGLayerRenderData::GlobalRenderProperties::
      #      GlobalRenderProperties(const
      #      QSSGLayerRenderData::GlobalRenderProperties &other)
      self._noteCreation(
          QSSGLayerRenderData.GlobalRenderProperties, lambda: Rituals.call(
              'ritual_ZN19QSSGLayerRenderData22GlobalRenderPropertiesC1ERKS'
              '0_',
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

  class NodeCollection(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGLayerRenderData::NodeCollection: a plain Python
    object standing in front of one C++ QSSGLayerRenderData::NodeCollection.

    What exists
    -----------

    No function of Qt's QSSGLayerRenderData::NodeCollection yet. It can be
    made from Python, in 1 way; see '__init__'.

    What has no ritual
    ------------------

    2 of the 3 functions Qt declares: 2 forbidden.

    What to expect
    --------------

    - The C++ QSSGLayerRenderData::NodeCollection is created at the first
      use, not by 'QSSGLayerRenderData::NodeCollection(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QSSGLayerRenderData::NodeCollection.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGLayerRenderData::NodeCollection'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::NodeCollection::NodeCollection()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-nodecollection.html
      """
      #  QSSGLayerRenderData::NodeCollection::NodeCollection()
      self._noteCreation(
          QSSGLayerRenderData.NodeCollection, lambda: Rituals.call(
              'ritual_ZN19QSSGLayerRenderData14NodeCollectionC1Ev',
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
  @overload(QSSGRenderContextInterface)
  def globalRenderProperties(
      ctx: QSSGRenderContextInterface,
  ) -> GlobalRenderProperties:
    """
    Calls Qt's 'GlobalRenderProperties
    QSSGLayerRenderData::globalRenderProperties(const
    QSSGRenderContextInterface &ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#globalRenderProperties

    Parameters
    ----------

    ctx : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    GlobalRenderProperties
      A new cute QSSGLayerRenderData::GlobalRenderProperties around the copy
      Qt gave back. Python owns it.
    """
    #  GlobalRenderProperties
    #      QSSGLayerRenderData::globalRenderProperties(const
    #      QSSGRenderContextInterface &ctx)
    address = Rituals.call(
        'ritual_ZN19QSSGLayerRenderData22globalRenderPropertiesERK26QSSGRen'
        'derContextInterface',
        CuteMixin._addressOf(ctx),
    )
    return QSSGLayerRenderData.GlobalRenderProperties._cuteOwning(address)

  @staticmethod
  @overload(
      QSSGRhiContext, QSSGSubsetRenderable, QVector3D, QVector3D, float,
      float,
  )
  @overload(QSSGRhiContext, NoneType, QVector3D, QVector3D, float, float)
  @overload(
      NoneType, QSSGSubsetRenderable, QVector3D, QVector3D, float, float,
  )
  @overload(NoneType, NoneType, QVector3D, QVector3D, float, float)
  def prepareInstancing(
      rhiCtx: Optional[QSSGRhiContext],
      renderable: Optional[QSSGSubsetRenderable],
      cameraDirection: QVector3D,
      cameraPosition: QVector3D,
      minThreshold: float,
      maxThreshold: float,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGLayerRenderData::prepareInstancing(QSSGRhiContext
    *rhiCtx, QSSGSubsetRenderable *renderable, const QVector3D
    &cameraDirection, const QVector3D &cameraPosition, float minThreshold,
    float maxThreshold)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#prepareInstancing

    Parameters
    ----------

    rhiCtx : Optional[QSSGRhiContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderable : Optional[QSSGSubsetRenderable]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cameraDirection : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    cameraPosition : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    minThreshold : float
      Passed on as it is.

    maxThreshold : float
      Passed on as it is.
    """
    #  bool QSSGLayerRenderData::prepareInstancing(QSSGRhiContext *rhiCtx,
    #      QSSGSubsetRenderable *renderable, const QVector3D
    #      &cameraDirection, const QVector3D &cameraPosition, float
    #      minThreshold, float maxThreshold)
    return Rituals.call(
        'ritual_ZN19QSSGLayerRenderData17prepareInstancingEP14QSSGRhiContex'
        'tP20QSSGSubsetRenderableRK9QVector3DS6_ff',
        CuteMixin._addressOf(rhiCtx), CuteMixin._addressOf(renderable),
        CuteMixin._valueOf(cameraDirection),
        CuteMixin._valueOf(cameraPosition), minThreshold, maxThreshold,
    )

  @staticmethod
  @overload(QSSGRenderer)
  def getCurrent(renderer: QSSGRenderer) -> Optional[QSSGLayerRenderData]:
    """
    Calls Qt's 'QSSGLayerRenderData *QSSGLayerRenderData::getCurrent(const
    QSSGRenderer &renderer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getCurrent

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGLayerRenderData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGLayerRenderData *QSSGLayerRenderData::getCurrent(const
    #      QSSGRenderer &renderer)
    address = Rituals.call(
        'ritual_ZN19QSSGLayerRenderData10getCurrentERK12QSSGRenderer',
        CuteMixin._addressOf(renderer),
    )
    return QSSGLayerRenderData._cuteAt(address)

  @staticmethod
  @overload(QSSGFrameData)
  def getCurrent(data: QSSGFrameData) -> Optional[QSSGLayerRenderData]:
    """
    Calls Qt's 'QSSGLayerRenderData *QSSGLayerRenderData::getCurrent(const
    QSSGFrameData &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getCurrent

    Parameters
    ----------

    data : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    Returns
    -------

    Optional[QSSGLayerRenderData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGLayerRenderData *QSSGLayerRenderData::getCurrent(const
    #      QSSGFrameData &data)
    address = Rituals.call(
        'ritual_ZN19QSSGLayerRenderData10getCurrentERK13QSSGFrameData',
        CuteMixin._valueOf(data),
    )
    return QSSGLayerRenderData._cuteAt(address)

  @staticmethod
  @overload(QSSGShaderFeatures, QSSGRenderLayer.TonemapMode)
  def setTonemapFeatures(
      features: QSSGShaderFeatures,
      tonemapMode: QSSGRenderLayer.TonemapMode,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGLayerRenderData::setTonemapFeatures(QSSGShaderFeatures &features,
    QSSGRenderLayer::TonemapMode tonemapMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#setTonemapFeatures

    Parameters
    ----------

    features : QSSGShaderFeatures
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tonemapMode : QSSGRenderLayer.TonemapMode
      Passed on as its number.
    """
    #  void QSSGLayerRenderData::setTonemapFeatures(QSSGShaderFeatures
    #      &features, QSSGRenderLayer::TonemapMode tonemapMode)
    Rituals.call(
        'ritual_ZN19QSSGLayerRenderData18setTonemapFeaturesER18QSSGShaderFe'
        'aturesN15QSSGRenderLayer11TonemapModeE',
        CuteMixin._addressOf(features), tonemapMode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGLayerRenderData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGLayerRenderData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  reflectionMapPass = Field()
  zPrePassPass = Field()
  ssaoMapPass = Field()
  depthMapPass = Field()
  depthMapPassMS = Field()
  skyMaterialPass = Field()
  screenMapPass = Field()
  reflectionPass = Field()
  item2DPass = Field()
  skyboxPass = Field()
  skyMaterialBackgroundPass = Field()
  skyboxCubeMapPass = Field()
  userRenderPasses = Field()
  opaquePass = Field()
  transparentPass = Field()
  oitRenderPass = Field()
  oitCompositePass = Field()
  infiniteGridPass = Field()
  debugDrawPass = Field()
  normalPass = Field()
  motionVectorMapPass = Field()
  layer = Field()
  renderer = Field()
  renderableModels = Field()
  renderableParticles = Field()
  bakedLightingModels = Field()
  renderedBakedLightingModels = Field()
  renderedItem2Ds = Field()
  layerPrepResult = Field()
  modelContexts = Field()
  nonExplicitCameraWithLayerMaskWarningShown = Field()
  tooManyLightsWarningShown = Field()
  tooManyDirectionalLightsWarningShown = Field()
  oitWarningUnsupportedShown = Field()
  oitWarningInvalidBlendModeShown = Field()
  orderIndependentTransparencyEnabled = Field()
  disableMainPasses = Field()
  skyMaterialTexture = Field()
  generatedShaderString = Field()
  defaultMaterialShaderKeyProperties = Field()
  particleMaterialShaderKeyProperties = Field()
  frameData = Field()
  ps = Field()
  features = Field()
  version = Field()
  stateGeneration = Field()
  particlesEnabled = Field()
  hasDepthWriteObjects = Field()
  zPrePassActive = Field()
  renderablesModifiedByExtension = Field()
  depthPrepassObjectsState = Field()
  oitRenderContext = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reflectionMapPass.GET
  def _getReflectionMapPass(self) -> ReflectionMapPass:
    """
    Reads Qt's data member 'ReflectionMapPass
    QSSGLayerRenderData::reflectionMapPass' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member ReflectionMapPass
    #      QSSGLayerRenderData::reflectionMapPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData17reflectionMapPass',
    )
    from . import ReflectionMapPass
    return ReflectionMapPass._cuteInside(address, self)

  @zPrePassPass.GET
  def _getZPrePassPass(self) -> ZPrePassPass:
    """
    Reads Qt's data member 'ZPrePassPass QSSGLayerRenderData::zPrePassPass'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member ZPrePassPass QSSGLayerRenderData::zPrePassPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData12zPrePassPass',
    )
    from . import ZPrePassPass
    return ZPrePassPass._cuteInside(address, self)

  @ssaoMapPass.GET
  def _getSsaoMapPass(self) -> SSAOMapPass:
    """
    Reads Qt's data member 'SSAOMapPass QSSGLayerRenderData::ssaoMapPass' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member SSAOMapPass QSSGLayerRenderData::ssaoMapPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData11ssaoMapPass',
    )
    from . import SSAOMapPass
    return SSAOMapPass._cuteInside(address, self)

  @depthMapPass.GET
  def _getDepthMapPass(self) -> DepthMapPass:
    """
    Reads Qt's data member 'DepthMapPass QSSGLayerRenderData::depthMapPass'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member DepthMapPass QSSGLayerRenderData::depthMapPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData12depthMapPass',
    )
    from . import DepthMapPass
    return DepthMapPass._cuteInside(address, self)

  @depthMapPassMS.GET
  def _getDepthMapPassMS(self) -> DepthMapPass:
    """
    Reads Qt's data member 'DepthMapPass QSSGLayerRenderData::depthMapPassMS'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member DepthMapPass QSSGLayerRenderData::depthMapPassMS
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData14depthMapPassMS',
    )
    from . import DepthMapPass
    return DepthMapPass._cuteInside(address, self)

  @skyMaterialPass.GET
  def _getSkyMaterialPass(self) -> SkyMaterialPass:
    """
    Reads Qt's data member 'SkyMaterialPass
    QSSGLayerRenderData::skyMaterialPass' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member SkyMaterialPass
    #      QSSGLayerRenderData::skyMaterialPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData15skyMaterialPass',
    )
    from . import SkyMaterialPass
    return SkyMaterialPass._cuteInside(address, self)

  @screenMapPass.GET
  def _getScreenMapPass(self) -> ScreenMapPass:
    """
    Reads Qt's data member 'ScreenMapPass QSSGLayerRenderData::screenMapPass'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member ScreenMapPass QSSGLayerRenderData::screenMapPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData13screenMapPass',
    )
    from . import ScreenMapPass
    return ScreenMapPass._cuteInside(address, self)

  @reflectionPass.GET
  def _getReflectionPass(self) -> ScreenReflectionPass:
    """
    Reads Qt's data member 'ScreenReflectionPass
    QSSGLayerRenderData::reflectionPass' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member ScreenReflectionPass
    #      QSSGLayerRenderData::reflectionPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData14reflectionPass',
    )
    from . import ScreenReflectionPass
    return ScreenReflectionPass._cuteInside(address, self)

  @item2DPass.GET
  def _getItem2DPass(self) -> Item2DPass:
    """
    Reads Qt's data member 'Item2DPass QSSGLayerRenderData::item2DPass' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member Item2DPass QSSGLayerRenderData::item2DPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData10item2DPass',
    )
    from . import Item2DPass
    return Item2DPass._cuteInside(address, self)

  @skyboxPass.GET
  def _getSkyboxPass(self) -> SkyboxPass:
    """
    Reads Qt's data member 'SkyboxPass QSSGLayerRenderData::skyboxPass' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member SkyboxPass QSSGLayerRenderData::skyboxPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData10skyboxPass',
    )
    from . import SkyboxPass
    return SkyboxPass._cuteInside(address, self)

  @skyMaterialBackgroundPass.GET
  def _getSkyMaterialBackgroundPass(self) -> SkyMaterialBackgroundPass:
    """
    Reads Qt's data member 'SkyMaterialBackgroundPass
    QSSGLayerRenderData::skyMaterialBackgroundPass' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member SkyMaterialBackgroundPass
    #      QSSGLayerRenderData::skyMaterialBackgroundPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData25skyMaterialBackgroundPass',
    )
    from . import SkyMaterialBackgroundPass
    return SkyMaterialBackgroundPass._cuteInside(address, self)

  @skyboxCubeMapPass.GET
  def _getSkyboxCubeMapPass(self) -> SkyboxCubeMapPass:
    """
    Reads Qt's data member 'SkyboxCubeMapPass
    QSSGLayerRenderData::skyboxCubeMapPass' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member SkyboxCubeMapPass
    #      QSSGLayerRenderData::skyboxCubeMapPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData17skyboxCubeMapPass',
    )
    from . import SkyboxCubeMapPass
    return SkyboxCubeMapPass._cuteInside(address, self)

  @userRenderPasses.GET
  def _getUserRenderPasses(self) -> UserRenderPass:
    """
    Reads Qt's data member 'UserRenderPass
    QSSGLayerRenderData::userRenderPasses' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member UserRenderPass
    #      QSSGLayerRenderData::userRenderPasses
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData16userRenderPasses',
    )
    from . import UserRenderPass
    return UserRenderPass._cuteInside(address, self)

  @opaquePass.GET
  def _getOpaquePass(self) -> OpaquePass:
    """
    Reads Qt's data member 'OpaquePass QSSGLayerRenderData::opaquePass' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member OpaquePass QSSGLayerRenderData::opaquePass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData10opaquePass',
    )
    from . import OpaquePass
    return OpaquePass._cuteInside(address, self)

  @transparentPass.GET
  def _getTransparentPass(self) -> TransparentPass:
    """
    Reads Qt's data member 'TransparentPass
    QSSGLayerRenderData::transparentPass' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member TransparentPass
    #      QSSGLayerRenderData::transparentPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData15transparentPass',
    )
    from . import TransparentPass
    return TransparentPass._cuteInside(address, self)

  @oitRenderPass.GET
  def _getOitRenderPass(self) -> OITRenderPass:
    """
    Reads Qt's data member 'OITRenderPass QSSGLayerRenderData::oitRenderPass'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member OITRenderPass QSSGLayerRenderData::oitRenderPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData13oitRenderPass',
    )
    from . import OITRenderPass
    return OITRenderPass._cuteInside(address, self)

  @oitCompositePass.GET
  def _getOitCompositePass(self) -> OITCompositePass:
    """
    Reads Qt's data member 'OITCompositePass
    QSSGLayerRenderData::oitCompositePass' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member OITCompositePass
    #      QSSGLayerRenderData::oitCompositePass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData16oitCompositePass',
    )
    from . import OITCompositePass
    return OITCompositePass._cuteInside(address, self)

  @infiniteGridPass.GET
  def _getInfiniteGridPass(self) -> InfiniteGridPass:
    """
    Reads Qt's data member 'InfiniteGridPass
    QSSGLayerRenderData::infiniteGridPass' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member InfiniteGridPass
    #      QSSGLayerRenderData::infiniteGridPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData16infiniteGridPass',
    )
    from . import InfiniteGridPass
    return InfiniteGridPass._cuteInside(address, self)

  @debugDrawPass.GET
  def _getDebugDrawPass(self) -> DebugDrawPass:
    """
    Reads Qt's data member 'DebugDrawPass QSSGLayerRenderData::debugDrawPass'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member DebugDrawPass QSSGLayerRenderData::debugDrawPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData13debugDrawPass',
    )
    from . import DebugDrawPass
    return DebugDrawPass._cuteInside(address, self)

  @normalPass.GET
  def _getNormalPass(self) -> NormalPass:
    """
    Reads Qt's data member 'NormalPass QSSGLayerRenderData::normalPass' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member NormalPass QSSGLayerRenderData::normalPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData10normalPass',
    )
    from . import NormalPass
    return NormalPass._cuteInside(address, self)

  @motionVectorMapPass.GET
  def _getMotionVectorMapPass(self) -> MotionVectorMapPass:
    """
    Reads Qt's data member 'MotionVectorMapPass
    QSSGLayerRenderData::motionVectorMapPass' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member MotionVectorMapPass
    #      QSSGLayerRenderData::motionVectorMapPass
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData19motionVectorMapPass',
    )
    from . import MotionVectorMapPass
    return MotionVectorMapPass._cuteInside(address, self)

  @layer.GET
  def _getLayer(self) -> Optional[QSSGRenderLayer]:
    """
    Reads Qt's data member 'QSSGRenderLayer & QSSGLayerRenderData::layer'.
    """
    #  reads the data member QSSGRenderLayer & QSSGLayerRenderData::layer
    address = self.uglySide.call('ritual_get_19QSSGLayerRenderData5layer')
    return QSSGRenderLayer._cuteAt(address)

  @renderer.GET
  def _getRenderer(self) -> Optional[QSSGRenderer]:
    """
    Reads Qt's data member 'QSSGRenderer * QSSGLayerRenderData::renderer'.
    """
    #  reads the data member QSSGRenderer * QSSGLayerRenderData::renderer
    address = self.uglySide.call('ritual_get_19QSSGLayerRenderData8renderer')
    from . import QSSGRenderer
    return QSSGRenderer._cuteAt(address)

  @renderableModels.GET
  def _getRenderableModels(self) -> QList[QSSGRenderableNodeEntry]:
    """
    Reads Qt's data member 'QSSGLayerRenderData::RenderableNodeEntries
    QSSGLayerRenderData::renderableModels' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member RenderableNodeEntries
    #      QSSGLayerRenderData::renderableModels
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData16renderableModels',
    )
    from . import QSSGRenderableNodeEntry
    return QList[QSSGRenderableNodeEntry]._cuteInside(address, self)

  @renderableParticles.GET
  def _getRenderableParticles(self) -> QList[QSSGRenderableNodeEntry]:
    """
    Reads Qt's data member 'QSSGLayerRenderData::RenderableNodeEntries
    QSSGLayerRenderData::renderableParticles' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member RenderableNodeEntries
    #      QSSGLayerRenderData::renderableParticles
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData19renderableParticles',
    )
    from . import QSSGRenderableNodeEntry
    return QList[QSSGRenderableNodeEntry]._cuteInside(address, self)

  @bakedLightingModels.GET
  def _getBakedLightingModels(self) -> QList[QSSGBakedLightingModel]:
    """
    Reads Qt's data member 'QVector<QSSGBakedLightingModel>
    QSSGLayerRenderData::bakedLightingModels' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGBakedLightingModel>
    #      QSSGLayerRenderData::bakedLightingModels
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData19bakedLightingModels',
    )
    from . import QSSGBakedLightingModel
    return QList[QSSGBakedLightingModel]._cuteInside(address, self)

  @renderedBakedLightingModels.GET
  def _getRenderedBakedLightingModels(self) -> QList[QSSGBakedLightingModel]:
    """
    Reads Qt's data member 'QVector<QSSGBakedLightingModel>
    QSSGLayerRenderData::renderedBakedLightingModels' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGBakedLightingModel>
    #      QSSGLayerRenderData::renderedBakedLightingModels
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData27renderedBakedLightingModels',
    )
    from . import QSSGBakedLightingModel
    return QList[QSSGBakedLightingModel]._cuteInside(address, self)

  @renderedItem2Ds.GET
  def _getRenderedItem2Ds(self) -> QList[QSSGRenderItem2D]:
    """
    Reads Qt's data member 'QSSGLayerRenderData::RenderableItem2DEntries
    QSSGLayerRenderData::renderedItem2Ds' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member RenderableItem2DEntries
    #      QSSGLayerRenderData::renderedItem2Ds
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData15renderedItem2Ds',
    )
    from . import QSSGRenderItem2D
    return QList[QSSGRenderItem2D]._cuteInside(address, self)

  @layerPrepResult.GET
  def _getLayerPrepResult(self) -> QSSGLayerRenderPreparationResult:
    """
    Reads Qt's data member 'QSSGLayerRenderPreparationResult
    QSSGLayerRenderData::layerPrepResult' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGLayerRenderPreparationResult
    #      QSSGLayerRenderData::layerPrepResult
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData15layerPrepResult',
    )
    from . import QSSGLayerRenderPreparationResult
    return QSSGLayerRenderPreparationResult._cuteInside(address, self)

  @modelContexts.GET
  def _getModelContexts(self) -> QList[QSSGModelContext]:
    """
    Reads Qt's data member 'QSSGLayerRenderData::TModelContextPtrList
    QSSGLayerRenderData::modelContexts' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member TModelContextPtrList
    #      QSSGLayerRenderData::modelContexts
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData13modelContexts',
    )
    from . import QSSGModelContext
    return QList[QSSGModelContext]._cuteInside(address, self)

  @nonExplicitCameraWithLayerMaskWarningShown.GET
  def _getNonExplicitCameraWithLayerMaskWarningShown(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGLayerRenderData::nonExplicitCameraWithLayerMaskWarningShown'.
    """
    #  reads the data member bool
    #      QSSGLayerRenderData::nonExplicitCameraWithLayerMaskWarningShown
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData42nonExplicitCameraWithLayerMaskWa'
        'rningShown',
    )

  @tooManyLightsWarningShown.GET
  def _getTooManyLightsWarningShown(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGLayerRenderData::tooManyLightsWarningShown'.
    """
    #  reads the data member bool
    #      QSSGLayerRenderData::tooManyLightsWarningShown
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData25tooManyLightsWarningShown',
    )

  @tooManyDirectionalLightsWarningShown.GET
  def _getTooManyDirectionalLightsWarningShown(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGLayerRenderData::tooManyDirectionalLightsWarningShown'.
    """
    #  reads the data member bool
    #      QSSGLayerRenderData::tooManyDirectionalLightsWarningShown
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData36tooManyDirectionalLightsWarningS'
        'hown',
    )

  @oitWarningUnsupportedShown.GET
  def _getOitWarningUnsupportedShown(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGLayerRenderData::oitWarningUnsupportedShown'.
    """
    #  reads the data member bool
    #      QSSGLayerRenderData::oitWarningUnsupportedShown
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData26oitWarningUnsupportedShown',
    )

  @oitWarningInvalidBlendModeShown.GET
  def _getOitWarningInvalidBlendModeShown(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGLayerRenderData::oitWarningInvalidBlendModeShown'.
    """
    #  reads the data member bool
    #      QSSGLayerRenderData::oitWarningInvalidBlendModeShown
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData31oitWarningInvalidBlendModeShown',
    )

  @orderIndependentTransparencyEnabled.GET
  def _getOrderIndependentTransparencyEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGLayerRenderData::orderIndependentTransparencyEnabled'.
    """
    #  reads the data member bool
    #      QSSGLayerRenderData::orderIndependentTransparencyEnabled
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData35orderIndependentTransparencyEnab'
        'led',
    )

  @disableMainPasses.GET
  def _getDisableMainPasses(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGLayerRenderData::disableMainPasses'.
    """
    #  reads the data member bool QSSGLayerRenderData::disableMainPasses
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData17disableMainPasses',
    )

  @skyMaterialTexture.GET
  def _getSkyMaterialTexture(self) -> QSSGRenderImageTexture:
    """
    Reads Qt's data member 'QSSGRenderImageTexture
    QSSGLayerRenderData::skyMaterialTexture' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderImageTexture
    #      QSSGLayerRenderData::skyMaterialTexture
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData18skyMaterialTexture',
    )
    from . import QSSGRenderImageTexture
    return QSSGRenderImageTexture._cuteInside(address, self)

  @generatedShaderString.GET
  def _getGeneratedShaderString(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGLayerRenderData::generatedShaderString' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSSGLayerRenderData::generatedShaderString
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData21generatedShaderString',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @defaultMaterialShaderKeyProperties.GET
  def _getDefaultMaterialShaderKeyProperties(
      self,
  ) -> QSSGShaderDefaultMaterialKeyProperties:
    """
    Reads Qt's data member 'QSSGShaderDefaultMaterialKeyProperties
    QSSGLayerRenderData::defaultMaterialShaderKeyProperties' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGLayerRenderData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSSGShaderDefaultMaterialKeyProperties
    #      QSSGLayerRenderData::defaultMaterialShaderKeyProperties
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData34defaultMaterialShaderKeyProperti'
        'es',
    )
    from . import QSSGShaderDefaultMaterialKeyProperties
    return QSSGShaderDefaultMaterialKeyProperties._cuteInside(address, self)

  @particleMaterialShaderKeyProperties.GET
  def _getParticleMaterialShaderKeyProperties(
      self,
  ) -> QSSGShaderParticleMaterialKeyProperties:
    """
    Reads Qt's data member 'QSSGShaderParticleMaterialKeyProperties
    QSSGLayerRenderData::particleMaterialShaderKeyProperties' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGLayerRenderData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSSGShaderParticleMaterialKeyProperties
    #      QSSGLayerRenderData::particleMaterialShaderKeyProperties
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData35particleMaterialShaderKeyPropert'
        'ies',
    )
    from . import QSSGShaderParticleMaterialKeyProperties
    return QSSGShaderParticleMaterialKeyProperties._cuteInside(address, self)

  @frameData.GET
  def _getFrameData(self) -> QSSGFrameData:
    """
    Reads Qt's data member 'QSSGFrameData QSSGLayerRenderData::frameData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGFrameData QSSGLayerRenderData::frameData
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData9frameData',
    )
    from . import QSSGFrameData
    return QSSGFrameData._cuteInside(address, self)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState
    QSSGLayerRenderData::ps' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGLayerRenderData. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState
    #      QSSGLayerRenderData::ps
    address = self.uglySide.call('ritual_get_19QSSGLayerRenderData2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @features.GET
  def _getFeatures(self) -> QSSGShaderFeatures:
    """
    Reads Qt's data member 'QSSGShaderFeatures QSSGLayerRenderData::features'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGLayerRenderData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderFeatures QSSGLayerRenderData::features
    address = self.uglySide.call('ritual_get_19QSSGLayerRenderData8features')
    from . import QSSGShaderFeatures
    return QSSGShaderFeatures._cuteInside(address, self)

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderNodeVersionType
    QSSGLayerRenderData::version'.
    """
    #  reads the data member QSSGRenderNodeVersionType
    #      QSSGLayerRenderData::version
    return self.uglySide.call('ritual_get_19QSSGLayerRenderData7version')

  @stateGeneration.GET
  def _getStateGeneration(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderNodeVersionType
    QSSGLayerRenderData::stateGeneration'.
    """
    #  reads the data member QSSGRenderNodeVersionType
    #      QSSGLayerRenderData::stateGeneration
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData15stateGeneration',
    )

  @particlesEnabled.GET
  def _getParticlesEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGLayerRenderData::particlesEnabled'.
    """
    #  reads the data member bool QSSGLayerRenderData::particlesEnabled
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData16particlesEnabled',
    )

  @hasDepthWriteObjects.GET
  def _getHasDepthWriteObjects(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGLayerRenderData::hasDepthWriteObjects'.
    """
    #  reads the data member bool QSSGLayerRenderData::hasDepthWriteObjects
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData20hasDepthWriteObjects',
    )

  @zPrePassActive.GET
  def _getZPrePassActive(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGLayerRenderData::zPrePassActive'.
    """
    #  reads the data member bool QSSGLayerRenderData::zPrePassActive
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData14zPrePassActive',
    )

  @renderablesModifiedByExtension.GET
  def _getRenderablesModifiedByExtension(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGLayerRenderData::renderablesModifiedByExtension'.
    """
    #  reads the data member bool
    #      QSSGLayerRenderData::renderablesModifiedByExtension
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData30renderablesModifiedByExtension',
    )

  @depthPrepassObjectsState.GET
  def _getDepthPrepassObjectsState(self) -> int:
    """
    Reads Qt's data member 'QSSGLayerRenderData::DepthPrepassObjectStateT
    QSSGLayerRenderData::depthPrepassObjectsState'.
    """
    #  reads the data member DepthPrepassObjectStateT
    #      QSSGLayerRenderData::depthPrepassObjectsState
    return self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData24depthPrepassObjectsState',
    )

  @oitRenderContext.GET
  def _getOitRenderContext(self) -> QSSGOITRenderContext:
    """
    Reads Qt's data member 'QSSGOITRenderContext
    QSSGLayerRenderData::oitRenderContext' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGOITRenderContext
    #      QSSGLayerRenderData::oitRenderContext
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData16oitRenderContext',
    )
    from . import QSSGOITRenderContext
    return QSSGOITRenderContext._cuteInside(address, self)

  def getShaderFeatures(self) -> QSSGShaderFeatures:
    """
    Calls Qt's 'QSSGShaderFeatures QSSGLayerRenderData::getShaderFeatures()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getShaderFeatures

    Returns
    -------

    QSSGShaderFeatures
      A new cute QSSGShaderFeatures around the copy Qt gave back. Python owns
      it.
    """
    #  QSSGShaderFeatures QSSGLayerRenderData::getShaderFeatures() const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData17getShaderFeaturesEv',
    )
    from . import QSSGShaderFeatures
    return QSSGShaderFeatures._cuteOwning(address)

  def getPipelineState(self) -> QSSGRhiGraphicsPipelineState:
    """
    Calls Qt's 'QSSGRhiGraphicsPipelineState
    QSSGLayerRenderData::getPipelineState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getPipelineState

    Returns
    -------

    QSSGRhiGraphicsPipelineState
      A new cute QSSGRhiGraphicsPipelineState around the copy Qt gave back.
      Python owns it.
    """
    #  QSSGRhiGraphicsPipelineState QSSGLayerRenderData::getPipelineState()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData16getPipelineStateEv',
    )
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteOwning(address)

  def activeCamera(self) -> Optional[QSSGRenderCamera]:
    """
    Calls Qt's 'QSSGRenderCamera *QSSGLayerRenderData::activeCamera() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#activeCamera

    Returns
    -------

    Optional[QSSGRenderCamera]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderCamera *QSSGLayerRenderData::activeCamera() const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData12activeCameraEv',
    )
    from . import QSSGRenderCamera
    return QSSGRenderCamera._cuteAt(address)

  @overload(QSSGModelContext)
  def getLightmapTexture(
      self,
      modelContext: QSSGModelContext,
  ) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGLayerRenderData::getLightmapTexture(const
    QSSGModelContext &modelContext) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getLightmapTexture

    Parameters
    ----------

    modelContext : QSSGModelContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGLayerRenderData::getLightmapTexture(const
    #      QSSGModelContext &modelContext) const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData18getLightmapTextureERK16QSSGModelC'
        'ontext',
        self._addressOf(modelContext),
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @overload(QSSGModelContext)
  def getBonemapTexture(
      self,
      modelContext: QSSGModelContext,
  ) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGLayerRenderData::getBonemapTexture(const
    QSSGModelContext &modelContext) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getBonemapTexture

    Parameters
    ----------

    modelContext : QSSGModelContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGLayerRenderData::getBonemapTexture(const
    #      QSSGModelContext &modelContext) const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData17getBonemapTextureERK16QSSGModelCo'
        'ntext',
        self._addressOf(modelContext),
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def contextInterface(self) -> Optional[QSSGRenderContextInterface]:
    """
    Calls Qt's 'QSSGRenderContextInterface
    *QSSGLayerRenderData::contextInterface() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#contextInterface

    Returns
    -------

    Optional[QSSGRenderContextInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderContextInterface *QSSGLayerRenderData::contextInterface()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData16contextInterfaceEv',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  def isZPrePassActive(self) -> bool:
    """
    Calls Qt's 'bool QSSGLayerRenderData::isZPrePassActive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#isZPrePassActive
    """
    #  bool QSSGLayerRenderData::isZPrePassActive() const
    return self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData16isZPrePassActiveEv',
    )

  def getDefaultMaterialPropertyTable(
      self,
  ) -> QSSGShaderDefaultMaterialKeyProperties:
    """
    Calls Qt's 'const QSSGShaderDefaultMaterialKeyProperties
    &QSSGLayerRenderData::getDefaultMaterialPropertyTable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Returns
    -------

    QSSGShaderDefaultMaterialKeyProperties
      A new cute QSSGShaderDefaultMaterialKeyProperties around the copy Qt
      gave back. Python owns it.
    """
    #  const QSSGShaderDefaultMaterialKeyProperties
    #      &QSSGLayerRenderData::getDefaultMaterialPropertyTable() const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData31getDefaultMaterialPropertyTableEv',
    )
    from . import QSSGShaderDefaultMaterialKeyProperties
    return QSSGShaderDefaultMaterialKeyProperties._cuteOwning(address)

  def getParticleMaterialPropertyTable(
      self,
  ) -> QSSGShaderParticleMaterialKeyProperties:
    """
    Calls Qt's 'const QSSGShaderParticleMaterialKeyProperties
    &QSSGLayerRenderData::getParticleMaterialPropertyTable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Returns
    -------

    QSSGShaderParticleMaterialKeyProperties
      A new cute QSSGShaderParticleMaterialKeyProperties around the copy Qt
      gave back. Python owns it.
    """
    #  const QSSGShaderParticleMaterialKeyProperties
    #      &QSSGLayerRenderData::getParticleMaterialPropertyTable() const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData32getParticleMaterialPropertyTableE'
        'v',
    )
    from . import QSSGShaderParticleMaterialKeyProperties
    return QSSGShaderParticleMaterialKeyProperties._cuteOwning(address)

  def getOitRenderContextConst(self) -> QSSGOITRenderContext:
    """
    Calls Qt's 'const QSSGOITRenderContext
    &QSSGLayerRenderData::getOitRenderContextConst() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getOitRenderContextConst

    Returns
    -------

    QSSGOITRenderContext
      A new cute QSSGOITRenderContext around the copy Qt gave back. Python
      owns it.
    """
    #  const QSSGOITRenderContext
    #      &QSSGLayerRenderData::getOitRenderContextConst() const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData24getOitRenderContextConstEv',
    )
    from . import QSSGOITRenderContext
    return QSSGOITRenderContext._cuteOwning(address)

  @overload(QSSGRenderNode)
  def getGlobalTransform(self, node: QSSGRenderNode) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSSGLayerRenderData::getGlobalTransform(const
    QSSGRenderNode &node) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getGlobalTransform

    Parameters
    ----------

    node : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QSSGLayerRenderData::getGlobalTransform(const
    #      QSSGRenderNode &node) const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData18getGlobalTransformERK14QSSGRender'
        'Node',
        self._addressOf(node),
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @overload(QSSGRenderNode)
  def getInstanceTransforms(
      self,
      node: QSSGRenderNode,
  ) -> QSSGGlobalRenderNodeData.InstanceTransforms:
    """
    Calls Qt's 'InstanceTransforms
    QSSGLayerRenderData::getInstanceTransforms(const QSSGRenderNode &node)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getInstanceTransforms

    Parameters
    ----------

    node : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSSGGlobalRenderNodeData.InstanceTransforms
      A new cute QSSGGlobalRenderNodeData::InstanceTransforms around the copy
      Qt gave back. Python owns it.
    """
    #  InstanceTransforms QSSGLayerRenderData::getInstanceTransforms(const
    #      QSSGRenderNode &node) const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData21getInstanceTransformsERK14QSSGRen'
        'derNode',
        self._addressOf(node),
    )
    return QSSGGlobalRenderNodeData.InstanceTransforms._cuteOwning(address)

  @overload(QSSGRenderNode)
  def getGlobalOpacity(self, node: QSSGRenderNode) -> float:
    """
    Calls Qt's 'float QSSGLayerRenderData::getGlobalOpacity(const
    QSSGRenderNode &node) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getGlobalOpacity

    Parameters
    ----------

    node : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  float QSSGLayerRenderData::getGlobalOpacity(const QSSGRenderNode
    #      &node) const
    return self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData16getGlobalOpacityERK14QSSGRenderNo'
        'de',
        self._addressOf(node),
    )

  @overload(QSSGRenderCamera)
  @overload(NoneType)
  def getCameraDataImpl(
      self,
      camera: Optional[QSSGRenderCamera],
  ) -> QSSGRenderCameraData:
    """
    Calls Qt's 'QSSGRenderCameraData
    QSSGLayerRenderData::getCameraDataImpl(const QSSGRenderCamera *camera)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getCameraDataImpl

    Parameters
    ----------

    camera : Optional[QSSGRenderCamera]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGRenderCameraData
      A new cute QSSGRenderCameraData around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGRenderCameraData QSSGLayerRenderData::getCameraDataImpl(const
    #      QSSGRenderCamera *camera) const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData17getCameraDataImplEPK16QSSGRenderC'
        'amera',
        self._addressOf(camera),
    )
    from . import QSSGRenderCameraData
    return QSSGRenderCameraData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reflectionMapPass.SET
  def _setReflectionMapPass(self, value: ReflectionMapPass) -> None:
    """
    Writes Qt's data member 'ReflectionMapPass
    QSSGLayerRenderData::reflectionMapPass'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import ReflectionMapPass
    if not isinstance(value, ReflectionMapPass):
      raise TypeException('reflectionMapPass', value, ReflectionMapPass)
    #  writes the data member ReflectionMapPass
    #      QSSGLayerRenderData::reflectionMapPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData17reflectionMapPass',
        self._valueOf(value),
    )

  @zPrePassPass.SET
  def _setZPrePassPass(self, value: ZPrePassPass) -> None:
    """
    Writes Qt's data member 'ZPrePassPass QSSGLayerRenderData::zPrePassPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ZPrePassPass
    if not isinstance(value, ZPrePassPass):
      raise TypeException('zPrePassPass', value, ZPrePassPass)
    #  writes the data member ZPrePassPass QSSGLayerRenderData::zPrePassPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData12zPrePassPass',
        self._valueOf(value),
    )

  @ssaoMapPass.SET
  def _setSsaoMapPass(self, value: SSAOMapPass) -> None:
    """
    Writes Qt's data member 'SSAOMapPass QSSGLayerRenderData::ssaoMapPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import SSAOMapPass
    if not isinstance(value, SSAOMapPass):
      raise TypeException('ssaoMapPass', value, SSAOMapPass)
    #  writes the data member SSAOMapPass QSSGLayerRenderData::ssaoMapPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData11ssaoMapPass',
        self._valueOf(value),
    )

  @depthMapPass.SET
  def _setDepthMapPass(self, value: DepthMapPass) -> None:
    """
    Writes Qt's data member 'DepthMapPass QSSGLayerRenderData::depthMapPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DepthMapPass
    if not isinstance(value, DepthMapPass):
      raise TypeException('depthMapPass', value, DepthMapPass)
    #  writes the data member DepthMapPass QSSGLayerRenderData::depthMapPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData12depthMapPass',
        self._valueOf(value),
    )

  @depthMapPassMS.SET
  def _setDepthMapPassMS(self, value: DepthMapPass) -> None:
    """
    Writes Qt's data member 'DepthMapPass
    QSSGLayerRenderData::depthMapPassMS'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import DepthMapPass
    if not isinstance(value, DepthMapPass):
      raise TypeException('depthMapPassMS', value, DepthMapPass)
    #  writes the data member DepthMapPass
    #      QSSGLayerRenderData::depthMapPassMS
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData14depthMapPassMS',
        self._valueOf(value),
    )

  @skyMaterialPass.SET
  def _setSkyMaterialPass(self, value: SkyMaterialPass) -> None:
    """
    Writes Qt's data member 'SkyMaterialPass
    QSSGLayerRenderData::skyMaterialPass'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import SkyMaterialPass
    if not isinstance(value, SkyMaterialPass):
      raise TypeException('skyMaterialPass', value, SkyMaterialPass)
    #  writes the data member SkyMaterialPass
    #      QSSGLayerRenderData::skyMaterialPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData15skyMaterialPass',
        self._valueOf(value),
    )

  @reflectionPass.SET
  def _setReflectionPass(self, value: ScreenReflectionPass) -> None:
    """
    Writes Qt's data member 'ScreenReflectionPass
    QSSGLayerRenderData::reflectionPass'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import ScreenReflectionPass
    if not isinstance(value, ScreenReflectionPass):
      raise TypeException('reflectionPass', value, ScreenReflectionPass)
    #  writes the data member ScreenReflectionPass
    #      QSSGLayerRenderData::reflectionPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData14reflectionPass',
        self._valueOf(value),
    )

  @item2DPass.SET
  def _setItem2DPass(self, value: Item2DPass) -> None:
    """
    Writes Qt's data member 'Item2DPass QSSGLayerRenderData::item2DPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import Item2DPass
    if not isinstance(value, Item2DPass):
      raise TypeException('item2DPass', value, Item2DPass)
    #  writes the data member Item2DPass QSSGLayerRenderData::item2DPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData10item2DPass', self._valueOf(value),
    )

  @skyboxPass.SET
  def _setSkyboxPass(self, value: SkyboxPass) -> None:
    """
    Writes Qt's data member 'SkyboxPass QSSGLayerRenderData::skyboxPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import SkyboxPass
    if not isinstance(value, SkyboxPass):
      raise TypeException('skyboxPass', value, SkyboxPass)
    #  writes the data member SkyboxPass QSSGLayerRenderData::skyboxPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData10skyboxPass', self._valueOf(value),
    )

  @skyMaterialBackgroundPass.SET
  def _setSkyMaterialBackgroundPass(
      self,
      value: SkyMaterialBackgroundPass,
  ) -> None:
    """
    Writes Qt's data member 'SkyMaterialBackgroundPass
    QSSGLayerRenderData::skyMaterialBackgroundPass'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import SkyMaterialBackgroundPass
    if not isinstance(value, SkyMaterialBackgroundPass):
      raise TypeException(
          'skyMaterialBackgroundPass', value, SkyMaterialBackgroundPass)
    #  writes the data member SkyMaterialBackgroundPass
    #      QSSGLayerRenderData::skyMaterialBackgroundPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData25skyMaterialBackgroundPass',
        self._valueOf(value),
    )

  @skyboxCubeMapPass.SET
  def _setSkyboxCubeMapPass(self, value: SkyboxCubeMapPass) -> None:
    """
    Writes Qt's data member 'SkyboxCubeMapPass
    QSSGLayerRenderData::skyboxCubeMapPass'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import SkyboxCubeMapPass
    if not isinstance(value, SkyboxCubeMapPass):
      raise TypeException('skyboxCubeMapPass', value, SkyboxCubeMapPass)
    #  writes the data member SkyboxCubeMapPass
    #      QSSGLayerRenderData::skyboxCubeMapPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData17skyboxCubeMapPass',
        self._valueOf(value),
    )

  @opaquePass.SET
  def _setOpaquePass(self, value: OpaquePass) -> None:
    """
    Writes Qt's data member 'OpaquePass QSSGLayerRenderData::opaquePass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import OpaquePass
    if not isinstance(value, OpaquePass):
      raise TypeException('opaquePass', value, OpaquePass)
    #  writes the data member OpaquePass QSSGLayerRenderData::opaquePass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData10opaquePass', self._valueOf(value),
    )

  @transparentPass.SET
  def _setTransparentPass(self, value: TransparentPass) -> None:
    """
    Writes Qt's data member 'TransparentPass
    QSSGLayerRenderData::transparentPass'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import TransparentPass
    if not isinstance(value, TransparentPass):
      raise TypeException('transparentPass', value, TransparentPass)
    #  writes the data member TransparentPass
    #      QSSGLayerRenderData::transparentPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData15transparentPass',
        self._valueOf(value),
    )

  @oitRenderPass.SET
  def _setOitRenderPass(self, value: OITRenderPass) -> None:
    """
    Writes Qt's data member 'OITRenderPass
    QSSGLayerRenderData::oitRenderPass'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import OITRenderPass
    if not isinstance(value, OITRenderPass):
      raise TypeException('oitRenderPass', value, OITRenderPass)
    #  writes the data member OITRenderPass
    #      QSSGLayerRenderData::oitRenderPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData13oitRenderPass',
        self._valueOf(value),
    )

  @oitCompositePass.SET
  def _setOitCompositePass(self, value: OITCompositePass) -> None:
    """
    Writes Qt's data member 'OITCompositePass
    QSSGLayerRenderData::oitCompositePass'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import OITCompositePass
    if not isinstance(value, OITCompositePass):
      raise TypeException('oitCompositePass', value, OITCompositePass)
    #  writes the data member OITCompositePass
    #      QSSGLayerRenderData::oitCompositePass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData16oitCompositePass',
        self._valueOf(value),
    )

  @infiniteGridPass.SET
  def _setInfiniteGridPass(self, value: InfiniteGridPass) -> None:
    """
    Writes Qt's data member 'InfiniteGridPass
    QSSGLayerRenderData::infiniteGridPass'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import InfiniteGridPass
    if not isinstance(value, InfiniteGridPass):
      raise TypeException('infiniteGridPass', value, InfiniteGridPass)
    #  writes the data member InfiniteGridPass
    #      QSSGLayerRenderData::infiniteGridPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData16infiniteGridPass',
        self._valueOf(value),
    )

  @debugDrawPass.SET
  def _setDebugDrawPass(self, value: DebugDrawPass) -> None:
    """
    Writes Qt's data member 'DebugDrawPass
    QSSGLayerRenderData::debugDrawPass'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import DebugDrawPass
    if not isinstance(value, DebugDrawPass):
      raise TypeException('debugDrawPass', value, DebugDrawPass)
    #  writes the data member DebugDrawPass
    #      QSSGLayerRenderData::debugDrawPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData13debugDrawPass',
        self._valueOf(value),
    )

  @normalPass.SET
  def _setNormalPass(self, value: NormalPass) -> None:
    """
    Writes Qt's data member 'NormalPass QSSGLayerRenderData::normalPass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import NormalPass
    if not isinstance(value, NormalPass):
      raise TypeException('normalPass', value, NormalPass)
    #  writes the data member NormalPass QSSGLayerRenderData::normalPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData10normalPass', self._valueOf(value),
    )

  @motionVectorMapPass.SET
  def _setMotionVectorMapPass(self, value: MotionVectorMapPass) -> None:
    """
    Writes Qt's data member 'MotionVectorMapPass
    QSSGLayerRenderData::motionVectorMapPass'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import MotionVectorMapPass
    if not isinstance(value, MotionVectorMapPass):
      raise TypeException('motionVectorMapPass', value, MotionVectorMapPass)
    #  writes the data member MotionVectorMapPass
    #      QSSGLayerRenderData::motionVectorMapPass
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData19motionVectorMapPass',
        self._valueOf(value),
    )

  @renderer.SET
  def _setRenderer(self, value: QSSGRenderer) -> None:
    """
    Writes Qt's data member 'QSSGRenderer * QSSGLayerRenderData::renderer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderer
    if not isinstance(value, (QSSGRenderer, NoneType)):
      raise TypeException('renderer', value, QSSGRenderer, NoneType)
    #  writes the data member QSSGRenderer * QSSGLayerRenderData::renderer
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData8renderer', self._addressOf(value),
    )

  @renderableModels.SET
  def _setRenderableModels(
      self,
      value: QList[QSSGRenderableNodeEntry],
  ) -> None:
    """
    Writes Qt's data member 'QSSGLayerRenderData::RenderableNodeEntries
    QSSGLayerRenderData::renderableModels'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderableNodeEntry
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableNodeEntry](value)
    if not isinstance(value, QList[QSSGRenderableNodeEntry]):
      raise TypeException(
          'renderableModels', value, QList[QSSGRenderableNodeEntry])
    #  writes the data member RenderableNodeEntries
    #      QSSGLayerRenderData::renderableModels
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData16renderableModels',
        self._valueOf(value),
    )

  @renderableParticles.SET
  def _setRenderableParticles(
      self,
      value: QList[QSSGRenderableNodeEntry],
  ) -> None:
    """
    Writes Qt's data member 'QSSGLayerRenderData::RenderableNodeEntries
    QSSGLayerRenderData::renderableParticles'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderableNodeEntry
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableNodeEntry](value)
    if not isinstance(value, QList[QSSGRenderableNodeEntry]):
      raise TypeException(
          'renderableParticles', value, QList[QSSGRenderableNodeEntry])
    #  writes the data member RenderableNodeEntries
    #      QSSGLayerRenderData::renderableParticles
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData19renderableParticles',
        self._valueOf(value),
    )

  @bakedLightingModels.SET
  def _setBakedLightingModels(
      self,
      value: QList[QSSGBakedLightingModel],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QSSGBakedLightingModel>
    QSSGLayerRenderData::bakedLightingModels'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGBakedLightingModel
    if isinstance(value, (list, tuple)):
      value = QList[QSSGBakedLightingModel](value)
    if not isinstance(value, QList[QSSGBakedLightingModel]):
      raise TypeException(
          'bakedLightingModels', value, QList[QSSGBakedLightingModel])
    #  writes the data member QVector<QSSGBakedLightingModel>
    #      QSSGLayerRenderData::bakedLightingModels
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData19bakedLightingModels',
        self._valueOf(value),
    )

  @renderedBakedLightingModels.SET
  def _setRenderedBakedLightingModels(
      self,
      value: QList[QSSGBakedLightingModel],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QSSGBakedLightingModel>
    QSSGLayerRenderData::renderedBakedLightingModels'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGBakedLightingModel
    if isinstance(value, (list, tuple)):
      value = QList[QSSGBakedLightingModel](value)
    if not isinstance(value, QList[QSSGBakedLightingModel]):
      raise TypeException(
          'renderedBakedLightingModels', value, QList[QSSGBakedLightingModel])
    #  writes the data member QVector<QSSGBakedLightingModel>
    #      QSSGLayerRenderData::renderedBakedLightingModels
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData27renderedBakedLightingModels',
        self._valueOf(value),
    )

  @renderedItem2Ds.SET
  def _setRenderedItem2Ds(self, value: QList[QSSGRenderItem2D]) -> None:
    """
    Writes Qt's data member 'QSSGLayerRenderData::RenderableItem2DEntries
    QSSGLayerRenderData::renderedItem2Ds'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderItem2D
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderItem2D](value)
    if not isinstance(value, QList[QSSGRenderItem2D]):
      raise TypeException('renderedItem2Ds', value, QList[QSSGRenderItem2D])
    #  writes the data member RenderableItem2DEntries
    #      QSSGLayerRenderData::renderedItem2Ds
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData15renderedItem2Ds',
        self._valueOf(value),
    )

  @layerPrepResult.SET
  def _setLayerPrepResult(
      self,
      value: QSSGLayerRenderPreparationResult,
  ) -> None:
    """
    Writes Qt's data member 'QSSGLayerRenderPreparationResult
    QSSGLayerRenderData::layerPrepResult'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGLayerRenderPreparationResult
    if not isinstance(value, QSSGLayerRenderPreparationResult):
      raise TypeException(
          'layerPrepResult', value, QSSGLayerRenderPreparationResult)
    #  writes the data member QSSGLayerRenderPreparationResult
    #      QSSGLayerRenderData::layerPrepResult
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData15layerPrepResult',
        self._valueOf(value),
    )

  @modelContexts.SET
  def _setModelContexts(self, value: QList[QSSGModelContext]) -> None:
    """
    Writes Qt's data member 'QSSGLayerRenderData::TModelContextPtrList
    QSSGLayerRenderData::modelContexts'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGModelContext
    if isinstance(value, (list, tuple)):
      value = QList[QSSGModelContext](value)
    if not isinstance(value, QList[QSSGModelContext]):
      raise TypeException('modelContexts', value, QList[QSSGModelContext])
    #  writes the data member TModelContextPtrList
    #      QSSGLayerRenderData::modelContexts
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData13modelContexts',
        self._valueOf(value),
    )

  @nonExplicitCameraWithLayerMaskWarningShown.SET
  def _setNonExplicitCameraWithLayerMaskWarningShown(
      self,
      value: bool,
  ) -> None:
    """
    Writes Qt's data member 'bool
    QSSGLayerRenderData::nonExplicitCameraWithLayerMaskWarningShown'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException(
          'nonExplicitCameraWithLayerMaskWarningShown', value, bool)
    #  writes the data member bool
    #      QSSGLayerRenderData::nonExplicitCameraWithLayerMaskWarningShown
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData42nonExplicitCameraWithLayerMaskWa'
        'rningShown',
        value,
    )

  @tooManyLightsWarningShown.SET
  def _setTooManyLightsWarningShown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGLayerRenderData::tooManyLightsWarningShown'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tooManyLightsWarningShown', value, bool)
    #  writes the data member bool
    #      QSSGLayerRenderData::tooManyLightsWarningShown
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData25tooManyLightsWarningShown', value,
    )

  @tooManyDirectionalLightsWarningShown.SET
  def _setTooManyDirectionalLightsWarningShown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGLayerRenderData::tooManyDirectionalLightsWarningShown'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException(
          'tooManyDirectionalLightsWarningShown', value, bool)
    #  writes the data member bool
    #      QSSGLayerRenderData::tooManyDirectionalLightsWarningShown
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData36tooManyDirectionalLightsWarningS'
        'hown',
        value,
    )

  @oitWarningUnsupportedShown.SET
  def _setOitWarningUnsupportedShown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGLayerRenderData::oitWarningUnsupportedShown'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('oitWarningUnsupportedShown', value, bool)
    #  writes the data member bool
    #      QSSGLayerRenderData::oitWarningUnsupportedShown
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData26oitWarningUnsupportedShown',
        value,
    )

  @oitWarningInvalidBlendModeShown.SET
  def _setOitWarningInvalidBlendModeShown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGLayerRenderData::oitWarningInvalidBlendModeShown'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('oitWarningInvalidBlendModeShown', value, bool)
    #  writes the data member bool
    #      QSSGLayerRenderData::oitWarningInvalidBlendModeShown
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData31oitWarningInvalidBlendModeShown',
        value,
    )

  @orderIndependentTransparencyEnabled.SET
  def _setOrderIndependentTransparencyEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGLayerRenderData::orderIndependentTransparencyEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('orderIndependentTransparencyEnabled', value, bool)
    #  writes the data member bool
    #      QSSGLayerRenderData::orderIndependentTransparencyEnabled
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData35orderIndependentTransparencyEnab'
        'led',
        value,
    )

  @disableMainPasses.SET
  def _setDisableMainPasses(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGLayerRenderData::disableMainPasses'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('disableMainPasses', value, bool)
    #  writes the data member bool QSSGLayerRenderData::disableMainPasses
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData17disableMainPasses', value,
    )

  @skyMaterialTexture.SET
  def _setSkyMaterialTexture(self, value: QSSGRenderImageTexture) -> None:
    """
    Writes Qt's data member 'QSSGRenderImageTexture
    QSSGLayerRenderData::skyMaterialTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImageTexture
    if not isinstance(value, QSSGRenderImageTexture):
      raise TypeException(
          'skyMaterialTexture', value, QSSGRenderImageTexture)
    #  writes the data member QSSGRenderImageTexture
    #      QSSGLayerRenderData::skyMaterialTexture
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData18skyMaterialTexture',
        self._valueOf(value),
    )

  @generatedShaderString.SET
  def _setGeneratedShaderString(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGLayerRenderData::generatedShaderString'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('generatedShaderString', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGLayerRenderData::generatedShaderString
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData21generatedShaderString',
        self._valueOf(value),
    )

  @defaultMaterialShaderKeyProperties.SET
  def _setDefaultMaterialShaderKeyProperties(
      self,
      value: QSSGShaderDefaultMaterialKeyProperties,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderDefaultMaterialKeyProperties
    QSSGLayerRenderData::defaultMaterialShaderKeyProperties'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderDefaultMaterialKeyProperties
    if not isinstance(value, QSSGShaderDefaultMaterialKeyProperties):
      raise TypeException(
          'defaultMaterialShaderKeyProperties', value, QSSGShaderDefaultMaterialKeyProperties)
    #  writes the data member QSSGShaderDefaultMaterialKeyProperties
    #      QSSGLayerRenderData::defaultMaterialShaderKeyProperties
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData34defaultMaterialShaderKeyProperti'
        'es',
        self._valueOf(value),
    )

  @particleMaterialShaderKeyProperties.SET
  def _setParticleMaterialShaderKeyProperties(
      self,
      value: QSSGShaderParticleMaterialKeyProperties,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderParticleMaterialKeyProperties
    QSSGLayerRenderData::particleMaterialShaderKeyProperties'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderParticleMaterialKeyProperties
    if not isinstance(value, QSSGShaderParticleMaterialKeyProperties):
      raise TypeException(
          'particleMaterialShaderKeyProperties', value, QSSGShaderParticleMaterialKeyProperties)
    #  writes the data member QSSGShaderParticleMaterialKeyProperties
    #      QSSGLayerRenderData::particleMaterialShaderKeyProperties
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData35particleMaterialShaderKeyPropert'
        'ies',
        self._valueOf(value),
    )

  @frameData.SET
  def _setFrameData(self, value: QSSGFrameData) -> None:
    """
    Writes Qt's data member 'QSSGFrameData QSSGLayerRenderData::frameData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGFrameData
    if not isinstance(value, QSSGFrameData):
      raise TypeException('frameData', value, QSSGFrameData)
    #  writes the data member QSSGFrameData QSSGLayerRenderData::frameData
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData9frameData', self._valueOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState
    QSSGLayerRenderData::ps'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState
    #      QSSGLayerRenderData::ps
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData2ps', self._valueOf(value),
    )

  @features.SET
  def _setFeatures(self, value: QSSGShaderFeatures) -> None:
    """
    Writes Qt's data member 'QSSGShaderFeatures
    QSSGLayerRenderData::features'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGShaderFeatures
    if not isinstance(value, QSSGShaderFeatures):
      raise TypeException('features', value, QSSGShaderFeatures)
    #  writes the data member QSSGShaderFeatures
    #      QSSGLayerRenderData::features
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData8features', self._valueOf(value),
    )

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderNodeVersionType
    QSSGLayerRenderData::version'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member QSSGRenderNodeVersionType
    #      QSSGLayerRenderData::version
    self.uglySide.call('ritual_set_19QSSGLayerRenderData7version', value)

  @stateGeneration.SET
  def _setStateGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderNodeVersionType
    QSSGLayerRenderData::stateGeneration'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stateGeneration', value, int)
    #  writes the data member QSSGRenderNodeVersionType
    #      QSSGLayerRenderData::stateGeneration
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData15stateGeneration', value,
    )

  @particlesEnabled.SET
  def _setParticlesEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGLayerRenderData::particlesEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('particlesEnabled', value, bool)
    #  writes the data member bool QSSGLayerRenderData::particlesEnabled
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData16particlesEnabled', value,
    )

  @hasDepthWriteObjects.SET
  def _setHasDepthWriteObjects(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGLayerRenderData::hasDepthWriteObjects'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasDepthWriteObjects', value, bool)
    #  writes the data member bool QSSGLayerRenderData::hasDepthWriteObjects
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData20hasDepthWriteObjects', value,
    )

  @zPrePassActive.SET
  def _setZPrePassActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGLayerRenderData::zPrePassActive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('zPrePassActive', value, bool)
    #  writes the data member bool QSSGLayerRenderData::zPrePassActive
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData14zPrePassActive', value,
    )

  @renderablesModifiedByExtension.SET
  def _setRenderablesModifiedByExtension(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGLayerRenderData::renderablesModifiedByExtension'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('renderablesModifiedByExtension', value, bool)
    #  writes the data member bool
    #      QSSGLayerRenderData::renderablesModifiedByExtension
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData30renderablesModifiedByExtension',
        value,
    )

  @depthPrepassObjectsState.SET
  def _setDepthPrepassObjectsState(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGLayerRenderData::DepthPrepassObjectStateT
    QSSGLayerRenderData::depthPrepassObjectsState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('depthPrepassObjectsState', value, int)
    #  writes the data member DepthPrepassObjectStateT
    #      QSSGLayerRenderData::depthPrepassObjectsState
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData24depthPrepassObjectsState', value,
    )

  @oitRenderContext.SET
  def _setOitRenderContext(self, value: QSSGOITRenderContext) -> None:
    """
    Writes Qt's data member 'QSSGOITRenderContext
    QSSGLayerRenderData::oitRenderContext'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGOITRenderContext
    if not isinstance(value, QSSGOITRenderContext):
      raise TypeException('oitRenderContext', value, QSSGOITRenderContext)
    #  writes the data member QSSGOITRenderContext
    #      QSSGLayerRenderData::oitRenderContext
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData16oitRenderContext',
        self._valueOf(value),
    )

  @overload(QSSGModelContext, QRhiTexture)
  @overload(QSSGModelContext, NoneType)
  def setLightmapTexture(
      self,
      modelContext: QSSGModelContext,
      lightmapTexture: Optional[QRhiTexture],
  ) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::setLightmapTexture(const
    QSSGModelContext &modelContext, QRhiTexture *lightmapTexture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#setLightmapTexture

    Parameters
    ----------

    modelContext : QSSGModelContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    lightmapTexture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGLayerRenderData::setLightmapTexture(const QSSGModelContext
    #      &modelContext, QRhiTexture *lightmapTexture)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData18setLightmapTextureERK16QSSGModelCo'
        'ntextP11QRhiTexture',
        self._addressOf(modelContext), self._addressOf(lightmapTexture),
    )

  @overload(QSSGModelContext, QRhiTexture)
  @overload(QSSGModelContext, NoneType)
  def setBonemapTexture(
      self,
      modelContext: QSSGModelContext,
      bonemapTexture: Optional[QRhiTexture],
  ) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::setBonemapTexture(const
    QSSGModelContext &modelContext, QRhiTexture *bonemapTexture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#setBonemapTexture

    Parameters
    ----------

    modelContext : QSSGModelContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    bonemapTexture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGLayerRenderData::setBonemapTexture(const QSSGModelContext
    #      &modelContext, QRhiTexture *bonemapTexture)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData17setBonemapTextureERK16QSSGModelCon'
        'textP11QRhiTexture',
        self._addressOf(modelContext), self._addressOf(bonemapTexture),
    )

  @overload(bool)
  def setZPrePassPrepResult(self, res: bool) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::setZPrePassPrepResult(bool res)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#setZPrePassPrepResult

    Parameters
    ----------

    res : bool
      Passed on as it is.
    """
    #  void QSSGLayerRenderData::setZPrePassPrepResult(bool res)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData21setZPrePassPrepResultEb', res,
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

  @overload(QSSGRenderLayer, QSSGRenderer)
  def __init__(
      self,
      inLayer: QSSGRenderLayer,
      inRenderer: QSSGRenderer,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLayerRenderData::QSSGLayerRenderData(QSSGRenderLayer &inLayer,
    QSSGRenderer &inRenderer)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#QSSGLayerRenderData

    Parameters
    ----------

    inLayer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inRenderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSSGLayerRenderData::QSSGLayerRenderData(QSSGRenderLayer &inLayer,
    #      QSSGRenderer &inRenderer)
    self._noteCreation(QSSGLayerRenderData, lambda: Rituals.call(
        'ritual_ZN19QSSGLayerRenderDataC1ER15QSSGRenderLayerR12QSSGRenderer',
        self._addressOf(inLayer), self._addressOf(inRenderer),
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

  @overload(
      QList[QSSGRenderableNodeEntry], QSSGRenderCameraData,
      QSSGLayerRenderPreparationResultFlags,
  )
  def prepareParticlesForRender(
      self,
      renderableParticles: QList[QSSGRenderableNodeEntry],
      cameraData: QSSGRenderCameraData,
      ioFlags: QSSGLayerRenderPreparationResultFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGLayerRenderData::prepareParticlesForRender(const
    RenderableNodeEntries &renderableParticles, const QSSGRenderCameraData
    &cameraData, QSSGLayerRenderPreparationResultFlags &ioFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#prepareParticlesForRender

    Parameters
    ----------

    renderableParticles : QList[QSSGRenderableNodeEntry]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    cameraData : QSSGRenderCameraData
      Passed on as a value: Qt reads the C++ QSSGRenderCameraData, which
      stays Python's own.

    ioFlags : QSSGLayerRenderPreparationResultFlags
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSSGLayerRenderData::prepareParticlesForRender(const
    #      RenderableNodeEntries &renderableParticles, const
    #      QSSGRenderCameraData &cameraData,
    #      QSSGLayerRenderPreparationResultFlags &ioFlags)
    return self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData25prepareParticlesForRenderERK5QList'
        'I23QSSGRenderableNodeEntryERK20QSSGRenderCameraDataR37QSSGLayerRen'
        'derPreparationResultFlags',
        self._valueOf(renderableParticles), self._valueOf(cameraData),
        self._addressOf(ioFlags),
    )

  def prepareResourceLoaders(self) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::prepareResourceLoaders()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#prepareResourceLoaders
    """
    #  void QSSGLayerRenderData::prepareResourceLoaders()
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData22prepareResourceLoadersEv',
    )

  def prepareForRender(self) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::prepareForRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#prepareForRender
    """
    #  void QSSGLayerRenderData::prepareForRender()
    self.uglySide.call('ritual_ZN19QSSGLayerRenderData16prepareForRenderEv')

  def prepareReflectionProbesForRender(self) -> None:
    """
    Calls Qt's 'void
    QSSGLayerRenderData::prepareReflectionProbesForRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html
    """
    #  void QSSGLayerRenderData::prepareReflectionProbesForRender()
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData32prepareReflectionProbesForRenderEv',
    )

  @overload(QSSGRenderCamera)
  @overload(QSSGRenderCamera, int)
  @overload(QSSGRenderCamera, int, int)
  def getSortedOpaqueRenderableObjects(
      self,
      camera: QSSGRenderCamera,
      index: int = 0,
      layerMask: int = 4294967295,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Calls Qt's 'const QSSGRenderableObjectList
    &QSSGLayerRenderData::getSortedOpaqueRenderableObjects(const
    QSSGRenderCamera &camera, size_t index, quint32 layerMask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Parameters
    ----------

    camera : QSSGRenderCamera
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    index : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    layerMask : int
      Passed on as it is. May be left out, as in Qt: it is then 4294967295.

    Returns
    -------

    QList[QSSGRenderableObjectHandle]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QSSGRenderableObjectList
    #      &QSSGLayerRenderData::getSortedOpaqueRenderableObjects(const
    #      QSSGRenderCamera &camera, size_t index, quint32 layerMask)
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData32getSortedOpaqueRenderableObjectsER'
        'K16QSSGRenderCameramj',
        self._addressOf(camera), index, layerMask,
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteOwning(address)

  @overload(QSSGRenderCamera)
  @overload(QSSGRenderCamera, int)
  @overload(QSSGRenderCamera, int, int)
  def getSortedTransparentRenderableObjects(
      self,
      camera: QSSGRenderCamera,
      index: int = 0,
      layerMask: int = 4294967295,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Calls Qt's 'const QSSGRenderableObjectList
    &QSSGLayerRenderData::getSortedTransparentRenderableObjects(const
    QSSGRenderCamera &camera, size_t index, quint32 layerMask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Parameters
    ----------

    camera : QSSGRenderCamera
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    index : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    layerMask : int
      Passed on as it is. May be left out, as in Qt: it is then 4294967295.

    Returns
    -------

    QList[QSSGRenderableObjectHandle]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QSSGRenderableObjectList
    #      &QSSGLayerRenderData::getSortedTransparentRenderableObjects(const
    #      QSSGRenderCamera &camera, size_t index, quint32 layerMask)
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData37getSortedTransparentRenderableObje'
        'ctsERK16QSSGRenderCameramj',
        self._addressOf(camera), index, layerMask,
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteOwning(address)

  @overload(QSSGRenderCamera)
  @overload(QSSGRenderCamera, int)
  def getSortedScreenTextureRenderableObjects(
      self,
      camera: QSSGRenderCamera,
      index: int = 0,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Calls Qt's 'const QSSGRenderableObjectList
    &QSSGLayerRenderData::getSortedScreenTextureRenderableObjects(const
    QSSGRenderCamera &camera, size_t index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Parameters
    ----------

    camera : QSSGRenderCamera
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    index : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QList[QSSGRenderableObjectHandle]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QSSGRenderableObjectList
    #      &QSSGLayerRenderData::getSortedScreenTextureRenderableObjects(
    #      const QSSGRenderCamera &camera, size_t index)
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData39getSortedScreenTextureRenderableOb'
        'jectsERK16QSSGRenderCameram',
        self._addressOf(camera), index,
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteOwning(address)

  def getRenderableItem2Ds(self) -> QList[QSSGRenderItem2D]:
    """
    Calls Qt's 'const RenderableItem2DEntries
    &QSSGLayerRenderData::getRenderableItem2Ds()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getRenderableItem2Ds

    Returns
    -------

    QList[QSSGRenderItem2D]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const RenderableItem2DEntries
    #      &QSSGLayerRenderData::getRenderableItem2Ds()
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData20getRenderableItem2DsEv',
    )
    from . import QSSGRenderItem2D
    return QList[QSSGRenderItem2D]._cuteOwning(address)

  @overload(QSSGRenderCamera)
  @overload(QSSGRenderCamera, int)
  def getSortedRenderedDepthWriteObjects(
      self,
      camera: QSSGRenderCamera,
      index: int = 0,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Calls Qt's 'const QSSGRenderableObjectList
    &QSSGLayerRenderData::getSortedRenderedDepthWriteObjects(const
    QSSGRenderCamera &camera, size_t index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Parameters
    ----------

    camera : QSSGRenderCamera
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    index : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QList[QSSGRenderableObjectHandle]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QSSGRenderableObjectList
    #      &QSSGLayerRenderData::getSortedRenderedDepthWriteObjects(const
    #      QSSGRenderCamera &camera, size_t index)
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData34getSortedRenderedDepthWriteObjects'
        'ERK16QSSGRenderCameram',
        self._addressOf(camera), index,
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteOwning(address)

  @overload(QSSGRenderCamera)
  @overload(QSSGRenderCamera, int)
  def getSortedrenderedOpaqueDepthPrepassObjects(
      self,
      camera: QSSGRenderCamera,
      index: int = 0,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Calls Qt's 'const QSSGRenderableObjectList
    &QSSGLayerRenderData::getSortedrenderedOpaqueDepthPrepassObjects(const
    QSSGRenderCamera &camera, size_t index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Parameters
    ----------

    camera : QSSGRenderCamera
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    index : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QList[QSSGRenderableObjectHandle]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QSSGRenderableObjectList
    #      &QSSGLayerRenderData::getSortedrenderedOpaqueDepthPrepassObjects(
    #      const QSSGRenderCamera &camera, size_t index)
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData42getSortedrenderedOpaqueDepthPrepas'
        'sObjectsERK16QSSGRenderCameram',
        self._addressOf(camera), index,
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteOwning(address)

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::resetForFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#resetForFrame
    """
    #  void QSSGLayerRenderData::resetForFrame()
    self.uglySide.call('ritual_ZN19QSSGLayerRenderData13resetForFrameEv')

  def getFrameData(self) -> Optional[QSSGFrameData]:
    """
    Calls Qt's 'QSSGFrameData &QSSGLayerRenderData::getFrameData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getFrameData

    Returns
    -------

    Optional[QSSGFrameData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGFrameData &QSSGLayerRenderData::getFrameData()
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData12getFrameDataEv',
    )
    from . import QSSGFrameData
    return QSSGFrameData._cuteAt(address)

  @overload(QSSGLightmapBaker.Context)
  def initializeLightmapBaking(self, ctx: QSSGLightmapBaker.Context) -> None:
    """
    Calls Qt's 'void
    QSSGLayerRenderData::initializeLightmapBaking(QSSGLightmapBaker::Context
    &ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#initializeLightmapBaking

    Parameters
    ----------

    ctx : QSSGLightmapBaker.Context
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGLayerRenderData::initializeLightmapBaking(QSSGLightmapBaker::
    #      Context &ctx)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData24initializeLightmapBakingERN17QSSGL'
        'ightmapBaker7ContextE',
        self._addressOf(ctx),
    )

  def maybeProcessLightmapBaking(self) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::maybeProcessLightmapBaking()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html
    """
    #  void QSSGLayerRenderData::maybeProcessLightmapBaking()
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData26maybeProcessLightmapBakingEv',
    )

  @overload(QSSGRenderCamera)
  @overload(NoneType)
  def getCameraRenderData(
      self,
      camera: Optional[QSSGRenderCamera],
  ) -> QSSGRenderCameraData:
    """
    Calls Qt's 'QSSGRenderCameraData
    QSSGLayerRenderData::getCameraRenderData(const QSSGRenderCamera
    *camera)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getCameraRenderData

    Parameters
    ----------

    camera : Optional[QSSGRenderCamera]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGRenderCameraData
      A new cute QSSGRenderCameraData around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGRenderCameraData QSSGLayerRenderData::getCameraRenderData(const
    #      QSSGRenderCamera *camera)
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData19getCameraRenderDataEPK16QSSGRender'
        'Camera',
        self._addressOf(camera),
    )
    from . import QSSGRenderCameraData
    return QSSGRenderCameraData._cuteOwning(address)

  def getOitRenderContext(self) -> Optional[QSSGOITRenderContext]:
    """
    Calls Qt's 'QSSGOITRenderContext
    &QSSGLayerRenderData::getOitRenderContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getOitRenderContext

    Returns
    -------

    Optional[QSSGOITRenderContext]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGOITRenderContext &QSSGLayerRenderData::getOitRenderContext()
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData19getOitRenderContextEv',
    )
    from . import QSSGOITRenderContext
    return QSSGOITRenderContext._cuteAt(address)

  @overload(QSSGRenderResult.Key)
  def getRenderResult(
      self,
      id: QSSGRenderResult.Key,
  ) -> Optional[QSSGRhiRenderableTexture]:
    """
    Calls Qt's 'QSSGRhiRenderableTexture
    *QSSGLayerRenderData::getRenderResult(QSSGRenderResult::Key id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getRenderResult

    Parameters
    ----------

    id : QSSGRenderResult.Key
      Passed on as its number.

    Returns
    -------

    Optional[QSSGRhiRenderableTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRhiRenderableTexture
    #      *QSSGLayerRenderData::getRenderResult(QSSGRenderResult::Key id)
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData15getRenderResultEN16QSSGRenderResul'
        't3KeyE',
        id.value,
    )
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  def resolveLayerIblTexture(self) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::resolveLayerIblTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#resolveLayerIblTexture
    """
    #  void QSSGLayerRenderData::resolveLayerIblTexture()
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData22resolveLayerIblTextureEv',
    )

  @overload(QSSGRenderer)
  def saveRenderState(self, renderer: QSSGRenderer) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::saveRenderState(const QSSGRenderer
    &renderer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#saveRenderState

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGLayerRenderData::saveRenderState(const QSSGRenderer
    #      &renderer)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData15saveRenderStateERK12QSSGRenderer',
        self._addressOf(renderer),
    )

  @overload(QSSGRenderer)
  def restoreRenderState(self, renderer: QSSGRenderer) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::restoreRenderState(QSSGRenderer
    &renderer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#restoreRenderState

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGLayerRenderData::restoreRenderState(QSSGRenderer &renderer)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData18restoreRenderStateER12QSSGRenderer',
        self._addressOf(renderer),
    )

  @overload(
      QSSGRenderDefaultMaterial, QSSGRenderableObjectFlags, float, bool,
      bool, QSSGLayerRenderPreparationResultFlags,
  )
  def prepareDefaultMaterialForRender(
      self,
      inMaterial: QSSGRenderDefaultMaterial,
      inExistingFlags: QSSGRenderableObjectFlags,
      inOpacity: float,
      hasAnyLights: bool,
      anyLightHasShadows: bool,
      ioFlags: QSSGLayerRenderPreparationResultFlags,
  ) -> QSSGDefaultMaterialPreparationResult:
    """
    Calls Qt's 'QSSGDefaultMaterialPreparationResult
    QSSGLayerRenderData::prepareDefaultMaterialForRender(
    QSSGRenderDefaultMaterial &inMaterial, QSSGRenderableObjectFlags
    &inExistingFlags, float inOpacity, bool hasAnyLights, bool
    anyLightHasShadows, QSSGLayerRenderPreparationResultFlags &ioFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Parameters
    ----------

    inMaterial : QSSGRenderDefaultMaterial
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inExistingFlags : QSSGRenderableObjectFlags
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inOpacity : float
      Passed on as it is.

    hasAnyLights : bool
      Passed on as it is.

    anyLightHasShadows : bool
      Passed on as it is.

    ioFlags : QSSGLayerRenderPreparationResultFlags
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSSGDefaultMaterialPreparationResult
      A new cute QSSGDefaultMaterialPreparationResult around the copy Qt gave
      back. Python owns it.
    """
    #  QSSGDefaultMaterialPreparationResult
    #      QSSGLayerRenderData::prepareDefaultMaterialForRender(
    #      QSSGRenderDefaultMaterial &inMaterial, QSSGRenderableObjectFlags
    #      &inExistingFlags, float inOpacity, bool hasAnyLights, bool
    #      anyLightHasShadows, QSSGLayerRenderPreparationResultFlags
    #      &ioFlags)
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData31prepareDefaultMaterialForRenderER2'
        '5QSSGRenderDefaultMaterialR25QSSGRenderableObjectFlagsfbbR37QSSGLa'
        'yerRenderPreparationResultFlags',
        self._addressOf(inMaterial), self._addressOf(inExistingFlags),
        inOpacity, hasAnyLights, anyLightHasShadows,
        self._addressOf(ioFlags),
    )
    from . import QSSGDefaultMaterialPreparationResult
    return QSSGDefaultMaterialPreparationResult._cuteOwning(address)

  @overload(
      QSSGRenderCustomMaterial, QSSGRenderableObjectFlags, float, bool, bool,
      bool, QSSGLayerRenderPreparationResultFlags,
  )
  def prepareCustomMaterialForRender(
      self,
      inMaterial: QSSGRenderCustomMaterial,
      inExistingFlags: QSSGRenderableObjectFlags,
      inOpacity: float,
      alreadyDirty: bool,
      hasAnyLights: bool,
      anyLightHasShadows: bool,
      ioFlags: QSSGLayerRenderPreparationResultFlags,
  ) -> QSSGDefaultMaterialPreparationResult:
    """
    Calls Qt's 'QSSGDefaultMaterialPreparationResult
    QSSGLayerRenderData::prepareCustomMaterialForRender(
    QSSGRenderCustomMaterial &inMaterial, QSSGRenderableObjectFlags
    &inExistingFlags, float inOpacity, bool alreadyDirty, bool hasAnyLights,
    bool anyLightHasShadows, QSSGLayerRenderPreparationResultFlags
    &ioFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Parameters
    ----------

    inMaterial : QSSGRenderCustomMaterial
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inExistingFlags : QSSGRenderableObjectFlags
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inOpacity : float
      Passed on as it is.

    alreadyDirty : bool
      Passed on as it is.

    hasAnyLights : bool
      Passed on as it is.

    anyLightHasShadows : bool
      Passed on as it is.

    ioFlags : QSSGLayerRenderPreparationResultFlags
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSSGDefaultMaterialPreparationResult
      A new cute QSSGDefaultMaterialPreparationResult around the copy Qt gave
      back. Python owns it.
    """
    #  QSSGDefaultMaterialPreparationResult
    #      QSSGLayerRenderData::prepareCustomMaterialForRender(
    #      QSSGRenderCustomMaterial &inMaterial, QSSGRenderableObjectFlags
    #      &inExistingFlags, float inOpacity, bool alreadyDirty, bool
    #      hasAnyLights, bool anyLightHasShadows,
    #      QSSGLayerRenderPreparationResultFlags &ioFlags)
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData30prepareCustomMaterialForRenderER24'
        'QSSGRenderCustomMaterialR25QSSGRenderableObjectFlagsfbbbR37QSSGLay'
        'erRenderPreparationResultFlags',
        self._addressOf(inMaterial), self._addressOf(inExistingFlags),
        inOpacity, alreadyDirty, hasAnyLights, anyLightHasShadows,
        self._addressOf(ioFlags),
    )
    from . import QSSGDefaultMaterialPreparationResult
    return QSSGDefaultMaterialPreparationResult._cuteOwning(address)

  @overload(int)
  def updateFilteredLayerNodes(self, layerMask: int) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::updateFilteredLayerNodes(quint32
    layerMask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#updateFilteredLayerNodes

    Parameters
    ----------

    layerMask : int
      Passed on as it is.
    """
    #  void QSSGLayerRenderData::updateFilteredLayerNodes(quint32 layerMask)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData24updateFilteredLayerNodesEj',
        layerMask,
    )

  def ensureCachedCameraDatas(self) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::ensureCachedCameraDatas()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#ensureCachedCameraDatas
    """
    #  void QSSGLayerRenderData::ensureCachedCameraDatas()
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData23ensureCachedCameraDatasEv',
    )

  @overload(QSSGRenderCamera, int)
  def updateSortedDepthObjectsListImp(
      self,
      camera: QSSGRenderCamera,
      index: int,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGLayerRenderData::updateSortedDepthObjectsListImp(const
    QSSGRenderCamera &camera, size_t index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Parameters
    ----------

    camera : QSSGRenderCamera
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    index : int
      Passed on as it is.
    """
    #  void QSSGLayerRenderData::updateSortedDepthObjectsListImp(const
    #      QSSGRenderCamera &camera, size_t index)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData31updateSortedDepthObjectsListImpERK'
        '16QSSGRenderCameram',
        self._addressOf(camera), index,
    )

  @staticmethod
  def calculateGlobalVariables(*__, **_) -> Never:
    """
    Qt's 'bool QSSGLayerRenderData::calculateGlobalVariables(QSSGRenderNode
    &node, std::vector<QMatrix4x4> &globalTransforms, std::vector<float>
    &globalOpacities)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.calculateGlobalVariables' has no cute "
        "function yet. Qt's 'bool "
        "QSSGLayerRenderData::calculateGlobalVariables(QSSGRenderNode "
        "&node, std::vector<QMatrix4x4> &globalTransforms, "
        "std::vector<float> &globalOpacities)': cannot be called and cannot "
        "be called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def categorizeAndFilterNodes(*__, **_) -> Never:
    """
    Qt's 'void QSSGLayerRenderData::categorizeAndFilterNodes(const
    QSSGGlobalRenderNodeData::LayerNodeView &layerNodes,
    QSSGLayerRenderData::NodeCollection &nodeCollection, quint32 layerMask)':
    names 'QSSGGlobalRenderNodeData::LayerNodeView', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.categorizeAndFilterNodes' has no cute "
        "function yet. Qt's 'void "
        "QSSGLayerRenderData::categorizeAndFilterNodes(const "
        "QSSGGlobalRenderNodeData::LayerNodeView &layerNodes, "
        "QSSGLayerRenderData::NodeCollection &nodeCollection, quint32 "
        "layerMask)': names 'QSSGGlobalRenderNodeData::LayerNodeView', "
        "which has no cute class yet.")

  @staticmethod
  def createRenderables(*__, **_) -> Never:
    """
    Qt's 'QSSGRenderablesId
    QSSGLayerRenderData::createRenderables(QSSGPrepContextId prepId, const
    QSSGNodeIdList &nodes, QSSGRenderHelpers::CreateFlags createFlags)':
    names the enum 'QSSGPrepContextId', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.createRenderables' has no cute function yet. "
        "Qt's 'QSSGRenderablesId "
        "QSSGLayerRenderData::createRenderables(QSSGPrepContextId prepId, "
        "const QSSGNodeIdList &nodes, QSSGRenderHelpers::CreateFlags "
        "createFlags)': names the enum 'QSSGPrepContextId', whose class "
        "cannot be named here.")

  @staticmethod
  def filter(*__, **_) -> Never:
    """
    Qt's 'QSSGNodeIdList QSSGLayerRenderData::filter(const
    QSSGGlobalRenderNodeData::LayerNodeView &layerNodes, quint32 layerMask,
    quint32 typeMask)': names 'QSSGGlobalRenderNodeData::LayerNodeView',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.filter' has no cute function yet. Qt's "
        "'QSSGNodeIdList QSSGLayerRenderData::filter(const "
        "QSSGGlobalRenderNodeData::LayerNodeView &layerNodes, quint32 "
        "layerMask, quint32 typeMask)': names "
        "'QSSGGlobalRenderNodeData::LayerNodeView', which has no cute class "
        "yet.")

  @staticmethod
  def filterLayerMaskInline(*__, **_) -> Never:
    """
    Qt's 'qsizetype QSSGLayerRenderData::filterLayerMaskInline(quint32
    layerMask, QSSGRenderableObjectList &renderables)': names
    'QSSGRenderableObjectList', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.filterLayerMaskInline' has no cute function "
        "yet. Qt's 'qsizetype "
        "QSSGLayerRenderData::filterLayerMaskInline(quint32 layerMask, "
        "QSSGRenderableObjectList &renderables)': names "
        "'QSSGRenderableObjectList', which has no cute class yet.")

  @staticmethod
  def frustumCullingInline(*__, **_) -> Never:
    """
    Qt's 'qsizetype QSSGLayerRenderData::frustumCullingInline(const
    QSSGClippingFrustum &clipFrustum, QSSGRenderableObjectList
    &renderables)': names 'QSSGRenderableObjectList', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.frustumCullingInline' has no cute function "
        "yet. Qt's 'qsizetype "
        "QSSGLayerRenderData::frustumCullingInline(const "
        "QSSGClippingFrustum &clipFrustum, QSSGRenderableObjectList "
        "&renderables)': names 'QSSGRenderableObjectList', which has no "
        "cute class yet.")

  @staticmethod
  def getCachedCameraDatas(*__, **_) -> Never:
    """
    Qt's 'const QSSGRenderCameraDataList
    &QSSGLayerRenderData::getCachedCameraDatas()': gives
    'QVarLengthArray<QSSGRenderCameraData, 2>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getCachedCameraDatas' has no cute function "
        "yet. Qt's 'const QSSGRenderCameraDataList "
        "&QSSGLayerRenderData::getCachedCameraDatas()': gives "
        "'QVarLengthArray<QSSGRenderCameraData, 2>', which has no cute "
        "class yet.")

  @staticmethod
  def getCamera(*__, **_) -> Never:
    """
    Qt's 'QSSGRenderGraphObject *QSSGLayerRenderData::getCamera(QSSGCameraId
    id) const': names the enum 'QSSGCameraId', whose class cannot be named
    here.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getCamera' has no cute function yet. Qt's "
        "'QSSGRenderGraphObject "
        "*QSSGLayerRenderData::getCamera(QSSGCameraId id) const': names the "
        "enum 'QSSGCameraId', whose class cannot be named here.")

  @staticmethod
  def getItem2DMvps(*__, **_) -> Never:
    """
    - Qt's 'ModelViewProjections
      QSSGLayerRenderData::getItem2DMvps(QSSGRenderNodeHandle h) const':
      leans on
      'QSSGRenderItem2DData::getModelViewProjection(QSSGRenderStorageHandle<(
      HandleType)1>) const', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    - Qt's 'ModelViewProjections QSSGLayerRenderData::getItem2DMvps(const
      QSSGRenderItem2D &item) const': leans on
      'QSSGRenderItem2DData::getModelViewProjection(QSSGRenderItem2D const&)
      const', which Qt's source does not mark for use from outside Qt and has
      no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getItem2DMvps' has no cute function yet. Qt's "
        "'ModelViewProjections "
        "QSSGLayerRenderData::getItem2DMvps(QSSGRenderNodeHandle h) const': "
        "leans on "
        "'QSSGRenderItem2DData::getModelViewProjection(QSSGRenderStorageHand"
        "le<(HandleType)1>) const', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken. Qt's "
        "'ModelViewProjections QSSGLayerRenderData::getItem2DMvps(const "
        "QSSGRenderItem2D &item) const': leans on "
        "'QSSGRenderItem2DData::getModelViewProjection(QSSGRenderItem2D "
        "const&) const', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def getItem2DRenderer(*__, **_) -> Never:
    """
    Qt's 'QSSGRenderItem2DData::Item2DRenderer
    QSSGLayerRenderData::getItem2DRenderer(const QSSGRenderItem2D &item)
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getItem2DRenderer' has no cute function yet. "
        "Qt's 'QSSGRenderItem2DData::Item2DRenderer "
        "QSSGLayerRenderData::getItem2DRenderer(const QSSGRenderItem2D "
        "&item) const': gives a type Python has no way to take yet.")

  @staticmethod
  def getModelMvps(*__, **_) -> Never:
    """
    - Qt's 'QMatrix4x4 QSSGLayerRenderData::getModelMvps(QSSGPrepContextId
      prepId, const QSSGRenderModel &model) const': cannot be called and
      cannot be called through the meta-object and cannot be copied: no
      header file has its code, Qt's source does not mark it or its class for
      use from outside Qt or writes it 'inline' or nowhere, and it is no
      signal, slot or invokable function giving back nothing, of a class
      built on QObject, and Qt's source has no code for it that could be told
      from the rest.
    - Qt's 'ModelViewProjections
      QSSGLayerRenderData::getModelMvps(QSSGRenderNodeHandle h) const': leans
      on
      'QSSGRenderModelData::getModelViewProjection(QSSGRenderStorageHandle<(
      HandleType)1>) const', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    - Qt's 'ModelViewProjections QSSGLayerRenderData::getModelMvps(const
      QSSGRenderModel &model) const': leans on
      'QSSGRenderModelData::getModelViewProjection(QSSGRenderModel const&)
      const', which Qt's source does not mark for use from outside Qt and has
      no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getModelMvps' has no cute function yet. Qt's "
        "'QMatrix4x4 QSSGLayerRenderData::getModelMvps(QSSGPrepContextId "
        "prepId, const QSSGRenderModel &model) const': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest. Qt's "
        "'ModelViewProjections "
        "QSSGLayerRenderData::getModelMvps(QSSGRenderNodeHandle h) const': "
        "leans on "
        "'QSSGRenderModelData::getModelViewProjection(QSSGRenderStorageHandl"
        "e<(HandleType)1>) const', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken. Qt's "
        "'ModelViewProjections QSSGLayerRenderData::getModelMvps(const "
        "QSSGRenderModel &model) const': leans on "
        "'QSSGRenderModelData::getModelViewProjection(QSSGRenderModel "
        "const&) const', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def getMotionvectorMapManager(*__, **_) -> Never:
    """
    Qt's 'const QSSGRenderMotionVectorMapPtr
    &QSSGLayerRenderData::getMotionvectorMapManager() const': gives
    'std::shared_ptr<QSSGRenderMotionVectorMap>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getMotionvectorMapManager' has no cute "
        "function yet. Qt's 'const QSSGRenderMotionVectorMapPtr "
        "&QSSGLayerRenderData::getMotionvectorMapManager() const': gives "
        "'std::shared_ptr<QSSGRenderMotionVectorMap>', which has no cute "
        "class yet.")

  @staticmethod
  def getNormalMatrix(*__, **_) -> Never:
    """
    - Qt's 'QMatrix3x3
      QSSGLayerRenderData::getNormalMatrix(QSSGRenderNodeHandle h) const':
      takes a type Python has no way to hand over yet.
    - Qt's 'QMatrix3x3 QSSGLayerRenderData::getNormalMatrix(const
      QSSGRenderModel &model) const': gives a type Python has no way to take
      yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getNormalMatrix' has no cute function yet. "
        "Qt's 'QMatrix3x3 "
        "QSSGLayerRenderData::getNormalMatrix(QSSGRenderNodeHandle h) "
        "const': takes a type Python has no way to hand over yet. Qt's "
        "'QMatrix3x3 QSSGLayerRenderData::getNormalMatrix(const "
        "QSSGRenderModel &model) const': gives a type Python has no way to "
        "take yet.")

  @staticmethod
  def getOrCreateExtensionContext(*__, **_) -> Never:
    """
    Qt's 'QSSGPrepContextId
    QSSGLayerRenderData::getOrCreateExtensionContext(const
    QSSGRenderExtension &ext, QSSGRenderCamera *camera, quint32 slot)': gives
    the enum 'QSSGPrepContextId', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getOrCreateExtensionContext' has no cute "
        "function yet. Qt's 'QSSGPrepContextId "
        "QSSGLayerRenderData::getOrCreateExtensionContext(const "
        "QSSGRenderExtension &ext, QSSGRenderCamera *camera, quint32 "
        "slot)': gives the enum 'QSSGPrepContextId', whose class cannot be "
        "named here.")

  @staticmethod
  def getReflectionMapManager(*__, **_) -> Never:
    """
    Qt's 'const QSSGRenderReflectionMapPtr
    &QSSGLayerRenderData::getReflectionMapManager() const': gives
    'std::shared_ptr<QSSGRenderReflectionMap>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getReflectionMapManager' has no cute function "
        "yet. Qt's 'const QSSGRenderReflectionMapPtr "
        "&QSSGLayerRenderData::getReflectionMapManager() const': gives "
        "'std::shared_ptr<QSSGRenderReflectionMap>', which has no cute "
        "class yet.")

  @staticmethod
  def getShadowCastingObjects(*__, **_) -> Never:
    """
    Qt's 'void QSSGLayerRenderData::getShadowCastingObjects(const
    QSSGRenderCamera &camera, QSSGRenderableObjectList &outObjects,
    QSSGBounds3 &outBoundsCasting, QSSGBounds3 &outBoundsReceiving)': names
    'QSSGRenderableObjectList', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getShadowCastingObjects' has no cute function "
        "yet. Qt's 'void QSSGLayerRenderData::getShadowCastingObjects(const "
        "QSSGRenderCamera &camera, QSSGRenderableObjectList &outObjects, "
        "QSSGBounds3 &outBoundsCasting, QSSGBounds3 &outBoundsReceiving)': "
        "names 'QSSGRenderableObjectList', which has no cute class yet.")

  @staticmethod
  def getShadowMapManager(*__, **_) -> Never:
    """
    Qt's 'const QSSGRenderShadowMapPtr
    &QSSGLayerRenderData::getShadowMapManager() const': gives
    'std::shared_ptr<QSSGRenderShadowMap>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getShadowMapManager' has no cute function "
        "yet. Qt's 'const QSSGRenderShadowMapPtr "
        "&QSSGLayerRenderData::getShadowMapManager() const': gives "
        "'std::shared_ptr<QSSGRenderShadowMap>', which has no cute class "
        "yet.")

  @staticmethod
  def getSkyMaterialManager(*__, **_) -> Never:
    """
    Qt's 'const QSSGRenderSkyMaterialManagerPtr
    &QSSGLayerRenderData::getSkyMaterialManager() const': gives
    'std::shared_ptr<QSSGRenderSkyMaterialManager>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getSkyMaterialManager' has no cute function "
        "yet. Qt's 'const QSSGRenderSkyMaterialManagerPtr "
        "&QSSGLayerRenderData::getSkyMaterialManager() const': gives "
        "'std::shared_ptr<QSSGRenderSkyMaterialManager>', which has no cute "
        "class yet.")

  @staticmethod
  def getSortedBakedLightingModels(*__, **_) -> Never:
    """
    Qt's 'const QVector<QSSGBakedLightingModel>
    &QSSGLayerRenderData::getSortedBakedLightingModels()': gives
    'QVector<QSSGBakedLightingModel>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getSortedBakedLightingModels' has no cute "
        "function yet. Qt's 'const QVector<QSSGBakedLightingModel> "
        "&QSSGLayerRenderData::getSortedBakedLightingModels()': gives "
        "'QVector<QSSGBakedLightingModel>', which has no cute class yet.")

  @staticmethod
  def getUserRenderPassManager(*__, **_) -> Never:
    """
    Qt's 'const QSSGUserRenderPassManagerPtr
    &QSSGLayerRenderData::getUserRenderPassManager() const': gives
    'std::shared_ptr<QSSGUserRenderPassManager>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getUserRenderPassManager' has no cute "
        "function yet. Qt's 'const QSSGUserRenderPassManagerPtr "
        "&QSSGLayerRenderData::getUserRenderPassManager() const': gives "
        "'std::shared_ptr<QSSGUserRenderPassManager>', which has no cute "
        "class yet.")

  @staticmethod
  def perFrameAllocator(*__, **_) -> Never:
    """
    Qt's 'const std::unique_ptr<QSSGPerFrameAllocator>
    &QSSGLayerRenderData::perFrameAllocator(QSSGRenderContextInterface
    &ctx)': gives 'std::unique_ptr<QSSGPerFrameAllocator>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.perFrameAllocator' has no cute function yet. "
        "Qt's 'const std::unique_ptr<QSSGPerFrameAllocator> "
        "&QSSGLayerRenderData::perFrameAllocator(QSSGRenderContextInterface "
        "&ctx)': gives 'std::unique_ptr<QSSGPerFrameAllocator>', which has "
        "no cute class yet.")

  @staticmethod
  def prepareImageForRender(*__, **_) -> Never:
    """
    Qt's 'void QSSGLayerRenderData::prepareImageForRender(QSSGRenderImage
    &inImage, QSSGRenderableImage::Type inMapType, QSSGRenderableImage
    *&ioFirstImage, QSSGRenderableImage *&ioNextImage,
    QSSGRenderableObjectFlags &ioFlags, QSSGShaderDefaultMaterialKey
    &ioGeneratedShaderKey, quint32 inImageIndex, QSSGRenderDefaultMaterial
    *inMaterial)': takes or gives a type that cannot be passed yet:
    QSSGRenderableImage *&.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.prepareImageForRender' has no cute function "
        "yet. Qt's 'void "
        "QSSGLayerRenderData::prepareImageForRender(QSSGRenderImage "
        "&inImage, QSSGRenderableImage::Type inMapType, QSSGRenderableImage "
        "*&ioFirstImage, QSSGRenderableImage *&ioNextImage, "
        "QSSGRenderableObjectFlags &ioFlags, QSSGShaderDefaultMaterialKey "
        "&ioGeneratedShaderKey, quint32 inImageIndex, "
        "QSSGRenderDefaultMaterial *inMaterial)': takes or gives a type "
        "that cannot be passed yet: QSSGRenderableImage *&.")

  @staticmethod
  def prepareModelBoneTextures(*__, **_) -> Never:
    """
    Qt's 'void QSSGLayerRenderData::prepareModelBoneTextures(const
    QSSGRenderContextInterface &contextInterface, const RenderableNodeEntries
    &renderableModels)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.prepareModelBoneTextures' has no cute "
        "function yet. Qt's 'void "
        "QSSGLayerRenderData::prepareModelBoneTextures(const "
        "QSSGRenderContextInterface &contextInterface, const "
        "RenderableNodeEntries &renderableModels)': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def prepareModelsForRender(*__, **_) -> Never:
    """
    - Qt's 'bool
      QSSGLayerRenderData::prepareModelsForRender(QSSGRenderContextInterface
      &ctx, const RenderableNodeEntries &renderableModels,
      QSSGLayerRenderPreparationResultFlags &ioFlags, const
      QSSGRenderCameraList &allCameras, const QSSGRenderCameraDataList
      &allCameraData, TModelContextPtrList &modelContexts,
      QSSGRenderableObjectList &opaqueObjects, QSSGRenderableObjectList
      &transparentObjects, QSSGRenderableObjectList &screenTextureObjects,
      float lodThreshold)': names 'QSSGRenderCameraList', which has no cute
      class yet.
    - Qt's 'QSSGPrepResultId
      QSSGLayerRenderData::prepareModelsForRender(QSSGRenderContextInterface
      &contextInterface, QSSGPrepContextId prepId, QSSGRenderablesId
      renderablesId, float lodThreshold)': names the enum
      'QSSGPrepContextId', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.prepareModelsForRender' has no cute function "
        "yet. Qt's 'bool "
        "QSSGLayerRenderData::prepareModelsForRender(QSSGRenderContextInterf"
        "ace &ctx, const RenderableNodeEntries &renderableModels, "
        "QSSGLayerRenderPreparationResultFlags &ioFlags, const "
        "QSSGRenderCameraList &allCameras, const QSSGRenderCameraDataList "
        "&allCameraData, TModelContextPtrList &modelContexts, "
        "QSSGRenderableObjectList &opaqueObjects, QSSGRenderableObjectList "
        "&transparentObjects, QSSGRenderableObjectList "
        "&screenTextureObjects, float lodThreshold)': names "
        "'QSSGRenderCameraList', which has no cute class yet. Qt's "
        "'QSSGPrepResultId "
        "QSSGLayerRenderData::prepareModelsForRender(QSSGRenderContextInterf"
        "ace &contextInterface, QSSGPrepContextId prepId, QSSGRenderablesId "
        "renderablesId, float lodThreshold)': names the enum "
        "'QSSGPrepContextId', whose class cannot be named here.")

  @staticmethod
  def prepareRenderables(*__, **_) -> Never:
    """
    Qt's 'void
    QSSGLayerRenderData::prepareRenderables(QSSGRenderContextInterface &ctx,
    QSSGPrepResultId prepId, QRhiRenderPassDescriptor *renderPassDescriptor,
    const QSSGRhiGraphicsPipelineState &ps, QSSGRenderablesFilters filter)':
    names the enum 'QSSGPrepResultId', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.prepareRenderables' has no cute function yet. "
        "Qt's 'void "
        "QSSGLayerRenderData::prepareRenderables(QSSGRenderContextInterface "
        "&ctx, QSSGPrepResultId prepId, QRhiRenderPassDescriptor "
        "*renderPassDescriptor, const QSSGRhiGraphicsPipelineState &ps, "
        "QSSGRenderablesFilters filter)': names the enum "
        "'QSSGPrepResultId', whose class cannot be named here.")

  @staticmethod
  def renderRenderables(*__, **_) -> Never:
    """
    Qt's 'void
    QSSGLayerRenderData::renderRenderables(QSSGRenderContextInterface &ctx,
    QSSGPrepResultId prepId)': names the enum 'QSSGPrepResultId', whose class
    cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.renderRenderables' has no cute function yet. "
        "Qt's 'void "
        "QSSGLayerRenderData::renderRenderables(QSSGRenderContextInterface "
        "&ctx, QSSGPrepResultId prepId)': names the enum "
        "'QSSGPrepResultId', whose class cannot be named here.")

  @staticmethod
  def requestMotionVectorMapManager(*__, **_) -> Never:
    """
    Qt's 'const QSSGRenderMotionVectorMapPtr
    &QSSGLayerRenderData::requestMotionVectorMapManager()': gives
    'std::shared_ptr<QSSGRenderMotionVectorMap>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.requestMotionVectorMapManager' has no cute "
        "function yet. Qt's 'const QSSGRenderMotionVectorMapPtr "
        "&QSSGLayerRenderData::requestMotionVectorMapManager()': gives "
        "'std::shared_ptr<QSSGRenderMotionVectorMap>', which has no cute "
        "class yet.")

  @staticmethod
  def requestReflectionMapManager(*__, **_) -> Never:
    """
    Qt's 'const QSSGRenderReflectionMapPtr
    &QSSGLayerRenderData::requestReflectionMapManager()': gives
    'std::shared_ptr<QSSGRenderReflectionMap>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.requestReflectionMapManager' has no cute "
        "function yet. Qt's 'const QSSGRenderReflectionMapPtr "
        "&QSSGLayerRenderData::requestReflectionMapManager()': gives "
        "'std::shared_ptr<QSSGRenderReflectionMap>', which has no cute "
        "class yet.")

  @staticmethod
  def requestShadowMapManager(*__, **_) -> Never:
    """
    Qt's 'const QSSGRenderShadowMapPtr
    &QSSGLayerRenderData::requestShadowMapManager()': gives
    'std::shared_ptr<QSSGRenderShadowMap>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.requestShadowMapManager' has no cute function "
        "yet. Qt's 'const QSSGRenderShadowMapPtr "
        "&QSSGLayerRenderData::requestShadowMapManager()': gives "
        "'std::shared_ptr<QSSGRenderShadowMap>', which has no cute class "
        "yet.")

  @staticmethod
  def requestSkyMaterialManager(*__, **_) -> Never:
    """
    Qt's 'const QSSGRenderSkyMaterialManagerPtr
    &QSSGLayerRenderData::requestSkyMaterialManager()': gives
    'std::shared_ptr<QSSGRenderSkyMaterialManager>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.requestSkyMaterialManager' has no cute "
        "function yet. Qt's 'const QSSGRenderSkyMaterialManagerPtr "
        "&QSSGLayerRenderData::requestSkyMaterialManager()': gives "
        "'std::shared_ptr<QSSGRenderSkyMaterialManager>', which has no cute "
        "class yet.")

  @staticmethod
  def requestUserRenderPassManager(*__, **_) -> Never:
    """
    Qt's 'const QSSGUserRenderPassManagerPtr
    &QSSGLayerRenderData::requestUserRenderPassManager()': gives
    'std::shared_ptr<QSSGUserRenderPassManager>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.requestUserRenderPassManager' has no cute "
        "function yet. Qt's 'const QSSGUserRenderPassManagerPtr "
        "&QSSGLayerRenderData::requestUserRenderPassManager()': gives "
        "'std::shared_ptr<QSSGUserRenderPassManager>', which has no cute "
        "class yet.")

  @staticmethod
  def setGlobalOpacity(*__, **_) -> Never:
    """
    Qt's 'void QSSGLayerRenderData::setGlobalOpacity(QSSGRenderablesId
    renderablesId, const QSSGRenderModel &model, float opacity)': names the
    enum 'QSSGRenderablesId', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.setGlobalOpacity' has no cute function yet. "
        "Qt's 'void QSSGLayerRenderData::setGlobalOpacity(QSSGRenderablesId "
        "renderablesId, const QSSGRenderModel &model, float opacity)': "
        "names the enum 'QSSGRenderablesId', whose class cannot be named "
        "here.")

  @staticmethod
  def setGlobalTransform(*__, **_) -> Never:
    """
    Qt's 'void QSSGLayerRenderData::setGlobalTransform(QSSGRenderablesId
    renderablesId, const QSSGRenderModel &model, const QMatrix4x4 &mvp)':
    names the enum 'QSSGRenderablesId', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.setGlobalTransform' has no cute function yet. "
        "Qt's 'void "
        "QSSGLayerRenderData::setGlobalTransform(QSSGRenderablesId "
        "renderablesId, const QSSGRenderModel &model, const QMatrix4x4 "
        "&mvp)': names the enum 'QSSGRenderablesId', whose class cannot be "
        "named here.")

  @staticmethod
  def setModelMaterials(*__, **_) -> Never:
    """
    - Qt's 'void QSSGLayerRenderData::setModelMaterials(QSSGRenderablesId
      renderablesId, const QSSGRenderModel &model, const
      QList<QSSGResourceId> &materials)': names the enum 'QSSGRenderablesId',
      whose class cannot be named here.
    - Qt's 'void QSSGLayerRenderData::setModelMaterials(const
      QSSGRenderablesId renderablesId, const QList<QSSGResourceId>
      &materials)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.setModelMaterials' has no cute function yet. "
        "Qt's 'void "
        "QSSGLayerRenderData::setModelMaterials(QSSGRenderablesId "
        "renderablesId, const QSSGRenderModel &model, const "
        "QList<QSSGResourceId> &materials)': names the enum "
        "'QSSGRenderablesId', whose class cannot be named here. Qt's 'void "
        "QSSGLayerRenderData::setModelMaterials(const QSSGRenderablesId "
        "renderablesId, const QList<QSSGResourceId> &materials)': takes a "
        "type Python has no way to hand over yet.")

  @staticmethod
  def setVertexInputPresence(*__, **_) -> Never:
    """
    Qt's 'void QSSGLayerRenderData::setVertexInputPresence(const
    QSSGRenderableObjectFlags &renderableFlags, QSSGShaderDefaultMaterialKey
    &key)': names 'QSSGShaderDefaultMaterialKey', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.setVertexInputPresence' has no cute function "
        "yet. Qt's 'void QSSGLayerRenderData::setVertexInputPresence(const "
        "QSSGRenderableObjectFlags &renderableFlags, "
        "QSSGShaderDefaultMaterialKey &key)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")
