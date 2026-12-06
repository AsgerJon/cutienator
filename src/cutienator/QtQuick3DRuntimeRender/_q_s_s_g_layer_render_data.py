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
from ..QtCore import QList, QSet
from ..QtQuick3DUtils import QSSGCameraId, QQsbCollection
from . import QSSGPrepContextId, QSSGPrepResultId, QSSGRenderResult
from . import QSSGRenderablesFilters, QSSGRenderablesId
from . import QSSGGlobalRenderNodeData, QSSGLightmapBaker, QSSGRenderLayer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtGui import QMatrix4x4, QRhiRenderPassDescriptor, QRhiTexture
  from ..QtGui import QVector3D
  from ..QtQuick3DUtils import QSSGBounds3
  from ..QtQuick import QSGRenderer
  from . import QSSGBakedLightingModel, QSSGClippingFrustum
  from . import QSSGDefaultMaterialPreparationResult, QSSGFrameData
  from . import QSSGLayerRenderPreparationResultFlags, QSSGModelContext
  from . import QSSGOITRenderContext, QSSGPerFrameAllocator, QSSGRenderCamera
  from . import QSSGRenderCameraData, QSSGRenderContextInterface
  from . import QSSGRenderCustomMaterial, QSSGRenderDefaultMaterial
  from . import QSSGRenderExtension, QSSGRenderGraphObject, QSSGRenderItem2D
  from . import QSSGRenderModel, QSSGRenderNode, QSSGRenderableObjectFlags
  from . import QSSGRenderableObjectHandle, QSSGRenderer, QSSGRhiContext
  from . import QSSGRhiGraphicsPipelineState, QSSGRhiRenderableTexture
  from . import QSSGShaderDefaultMaterialKeyProperties, QSSGShaderFeatures
  from . import QSSGShaderParticleMaterialKeyProperties, QSSGSubsetRenderable
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QRhiTexture = WAIT['QRhiTexture']
  QSSGBounds3 = WAIT['QSSGBounds3']
  QSSGClippingFrustum = WAIT['QSSGClippingFrustum']
  QSSGFrameData = WAIT['QSSGFrameData']
  QSSGLayerRenderPreparationResultFlags = WAIT['QSSGLayerRenderPreparationResultFlags']
  QSSGModelContext = WAIT['QSSGModelContext']
  QSSGRenderCamera = WAIT['QSSGRenderCamera']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderCustomMaterial = WAIT['QSSGRenderCustomMaterial']
  QSSGRenderDefaultMaterial = WAIT['QSSGRenderDefaultMaterial']
  QSSGRenderExtension = WAIT['QSSGRenderExtension']
  QSSGRenderItem2D = WAIT['QSSGRenderItem2D']
  QSSGRenderModel = WAIT['QSSGRenderModel']
  QSSGRenderNode = WAIT['QSSGRenderNode']
  QSSGRenderableObjectFlags = WAIT['QSSGRenderableObjectFlags']
  QSSGRenderableObjectHandle = WAIT['QSSGRenderableObjectHandle']
  QSSGRenderer = WAIT['QSSGRenderer']
  QSSGRhiContext = WAIT['QSSGRhiContext']
  QSSGRhiGraphicsPipelineState = WAIT['QSSGRhiGraphicsPipelineState']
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
  Python can call so far, 57 names in all: 'prepareResourceLoaders',
  'prepareForRender', 'prepareReflectionProbesForRender',
  'frustumCullingInline', 'filterLayerMaskInline',
  'getSortedOpaqueRenderableObjects',
  'getSortedTransparentRenderableObjects',
  'getSortedScreenTextureRenderableObjects', 'getSortedBakedLightingModels',
  'getSortedRenderedDepthWriteObjects',
  'getSortedrenderedOpaqueDepthPrepassObjects', 'getShadowCastingObjects',
  'resetForFrame', 'getFrameData', 'getShaderFeatures', 'getPipelineState',
  'initializeLightmapBaking', 'maybeProcessLightmapBaking', 'getCamera',
  'activeCamera', 'getCameraRenderData', 'setLightmapTexture',
  'getLightmapTexture', 'setBonemapTexture', 'getBonemapTexture',
  'contextInterface', 'isZPrePassActive', 'setZPrePassPrepResult',
  'getDefaultMaterialPropertyTable', 'getParticleMaterialPropertyTable',
  'globalRenderProperties', 'getOitRenderContext',
  'getOitRenderContextConst', 'prepareInstancing', 'getRenderResult',
  'resolveLayerIblTexture', 'perFrameAllocator', 'getCurrent',
  'saveRenderState', 'restoreRenderState', 'setTonemapFeatures',
  'getOrCreateExtensionContext', 'setGlobalTransform', 'getGlobalTransform',
  'setGlobalOpacity', 'getGlobalOpacity', 'prepareModelsForRender',
  'getInstanceTransforms', 'getItem2DRenderer', 'prepareRenderables',
  'renderRenderables', 'getCameraDataImpl',
  'prepareDefaultMaterialForRender', 'prepareCustomMaterialForRender',
  'updateFilteredLayerNodes', 'ensureCachedCameraDatas',
  'updateSortedDepthObjectsListImp'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QSSGLayerRenderData that Python
  can read are attributes, 56 in all: 'reflectionMapPass', 'zPrePassPass',
  'ssaoMapPass', 'depthMapPass', 'depthMapPassMS', 'skyMaterialPass',
  'screenMapPass', 'reflectionPass', 'item2DPass', 'skyboxPass',
  'skyMaterialBackgroundPass', 'skyboxCubeMapPass', 'userRenderPasses',
  'opaquePass', 'transparentPass', 'oitRenderPass', 'oitCompositePass',
  'infiniteGridPass', 'debugDrawPass', 'normalPass', 'motionVectorMapPass',
  'layer', 'renderer', 'bakedLightingModels', 'renderedBakedLightingModels',
  'layerPrepResult', 'm_particleShaderEntries',
  'nonExplicitCameraWithLayerMaskWarningShown', 'tooManyLightsWarningShown',
  'tooManyDirectionalLightsWarningShown', 'oitWarningUnsupportedShown',
  'oitWarningInvalidBlendModeShown', 'orderIndependentTransparencyEnabled',
  'disableMainPasses', 'skyMaterialTexture', 'nodeData',
  'generatedShaderString', 'savedRenderState',
  'defaultMaterialShaderKeyProperties',
  'particleMaterialShaderKeyProperties', 'frameData', 'ps', 'features',
  'version', 'stateGeneration', 'particlesEnabled', 'hasDepthWriteObjects',
  'zPrePassActive', 'renderablesModifiedByExtension',
  'depthPrepassObjectsState', 'shadowMapManager', 'reflectionMapManager',
  'skyMaterialManager', 'userRenderPassManager', 'motionVectorMapManager',
  'oitRenderContext'; see the section 'NAMESPACE'.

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
    float lodThreshold)': names a list of 'QSSGRenderableNodeEntry', whose
    class has no rituals of that list, so its cute class makes no kind of
    list of it.
  - Qt's 'bool QSSGLayerRenderData::prepareParticlesForRender(const
    RenderableNodeEntries &renderableParticles, const QSSGRenderCameraData
    &cameraData, QSSGLayerRenderPreparationResultFlags &ioFlags)': names a
    list of 'QSSGRenderableNodeEntry', whose class has no rituals of that
    list, so its cute class makes no kind of list of it.
  - Qt's 'const RenderableItem2DEntries
    &QSSGLayerRenderData::getRenderableItem2Ds()': gives a list of
    'QSSGRenderItem2D', whose class has no rituals of that list, so its cute
    class makes no kind of list of it.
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
  - Qt's 'QSSGRenderablesId
    QSSGLayerRenderData::createRenderables(QSSGPrepContextId prepId, const
    QSSGNodeIdList &nodes, QSSGRenderHelpers::CreateFlags createFlags)':
    names a list of the enum 'QSSGNodeId', which no class declares, so no
    class has the rituals of its list.
  - Qt's 'void QSSGLayerRenderData::setModelMaterials(QSSGRenderablesId
    renderablesId, const QSSGRenderModel &model, const QList<QSSGResourceId>
    &materials)': names a list of the enum 'QSSGResourceId', which no class
    declares, so no class has the rituals of its list.
  - Qt's 'void QSSGLayerRenderData::setModelMaterials(const QSSGRenderablesId
    renderablesId, const QList<QSSGResourceId> &materials)': takes a type
    Python has no way to hand over yet.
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
  - Qt's 'reads the data member RenderableNodeEntries
    QSSGLayerRenderData::renderableModels': a list of
    'QSSGRenderableNodeEntry', whose class has no rituals of that list, so
    its cute class makes no kind of list of it.
  - Qt's 'reads the data member RenderableNodeEntries
    QSSGLayerRenderData::renderableParticles': a list of
    'QSSGRenderableNodeEntry', whose class has no rituals of that list, so
    its cute class makes no kind of list of it.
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
  - Qt's 'reads the data member RenderableItem2DEntries
    QSSGLayerRenderData::renderedItem2Ds': a list of 'QSSGRenderItem2D',
    whose class has no rituals of that list, so its cute class makes no kind
    of list of it.
  - Qt's 'reads the data member TModelContextPtrList
    QSSGLayerRenderData::modelContexts': a list of 'QSSGModelContext', whose
    class has no rituals of that list, so its cute class makes no kind of
    list of it.
  - Qt's 'writes the data member std::shared_ptr<QSSGGlobalRenderNodeData>
    QSSGLayerRenderData::nodeData': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member std::optional<SavedRenderState>
    QSSGLayerRenderData::savedRenderState': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QSSGRenderShadowMapPtr
    QSSGLayerRenderData::shadowMapManager': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QSSGRenderReflectionMapPtr
    QSSGLayerRenderData::reflectionMapManager': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QSSGRenderSkyMaterialManagerPtr
    QSSGLayerRenderData::skyMaterialManager': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QSSGUserRenderPassManagerPtr
    QSSGLayerRenderData::userRenderPassManager': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QSSGRenderMotionVectorMapPtr
    QSSGLayerRenderData::motionVectorMapManager': a data member of a type
    Python has no way to hand over yet.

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
    'createRenderables', 'filter', 'getCachedCameraDatas', 'getItem2DMvps',
    'getModelMvps', 'getMotionvectorMapManager', 'getNormalMatrix',
    'getReflectionMapManager', 'getRenderableItem2Ds', 'getShadowMapManager',
    'getSkyMaterialManager', 'getUserRenderPassManager',
    'prepareImageForRender', 'prepareModelBoneTextures',
    'prepareParticlesForRender', 'requestMotionVectorMapManager',
    'requestReflectionMapManager', 'requestShadowMapManager',
    'requestSkyMaterialManager', 'requestUserRenderPassManager',
    'setModelMaterials', 'setVertexInputPresence', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGLayerRenderData, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class DepthPrepassObject(CuteNum, scoped=True):
    """
    The enum 'QSSGLayerRenderData::DepthPrepassObject' of Qt, with the 4
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    NULL = Kee[int](0)
    ScreenTexture = Kee[int](1)
    Transparent = Kee[int](2)
    Opaque = Kee[int](4)

  class Enum(CuteNum):
    """
    The enum 'QSSGLayerRenderData::Enum' of Qt, with the 2 names Qt gives in
    it.
    """

    MAX_AA_LEVELS = Kee[int](8)
    MAX_TEMPORAL_AA_LEVELS = Kee[int](2)

  #  The classes Qt writes inside QSSGLayerRenderData, each a class in here
  #  as in C++.

  class CameraKeyEq(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGLayerRenderData::CameraKeyEq: a plain Python
    object standing in front of one C++ QSSGLayerRenderData::CameraKeyEq.

    C++ hands a QSSGLayerRenderData::CameraKeyEq around as a copy, so every
    C++ QSSGLayerRenderData::CameraKeyEq behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGLayerRenderData::CameraKeyEq yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'bool QSSGLayerRenderData::CameraKeyEq::operator()(const CameraKey
      &a, const CameraKey &b) const': names 'QSSGLayerRenderData::CameraKey',
      which has no cute class yet.
    - Qt's 'QSSGLayerRenderData::CameraKeyEq::~CameraKeyEq()': the
      destructor: Python removes its C++ QSSGLayerRenderData::CameraKeyEq by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGLayerRenderData::CameraKeyEq is created at the first use,
      not by 'QSSGLayerRenderData::CameraKeyEq(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGLayerRenderData::CameraKeyEq back gives a copy
      the ritual made for Python, in a new cute
      QSSGLayerRenderData::CameraKeyEq.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGLayerRenderData::CameraKeyEq'

    #  Qt's '~QSSGLayerRenderData::CameraKeyEq()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGLayerRenderData::CameraKeyEq
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSSGLayerRenderData11CameraKeyEqD1Ev'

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

    def __copy__(self) -> CameraKeyEq:
      """
      Gives a new QSSGLayerRenderData::CameraKeyEq made by Qt's copy
      constructor: a C++ QSSGLayerRenderData::CameraKeyEq of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGLayerRenderData.CameraKeyEq(self)

    def __deepcopy__(self, memo: dict) -> CameraKeyEq:
      """As '__copy__': C++ copies a QSSGLayerRenderData::CameraKeyEq whole."""
      return QSSGLayerRenderData.CameraKeyEq(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::CameraKeyEq::CameraKeyEq()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-camerakeyeq.html#CameraKeyEq
      """
      #  QSSGLayerRenderData::CameraKeyEq::CameraKeyEq()
      self._noteCreation(
          QSSGLayerRenderData.CameraKeyEq, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGLayerRenderData11CameraKeyEqC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGLayerRenderData.CameraKeyEq) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::CameraKeyEq::CameraKeyEq(const
      QSSGLayerRenderData::CameraKeyEq &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-camerakeyeq.html#CameraKeyEq

      Parameters
      ----------

      other : QSSGLayerRenderData.CameraKeyEq
        Passed on as a value: Qt reads the C++
        QSSGLayerRenderData::CameraKeyEq, which stays Python's own.
      """
      #  QSSGLayerRenderData::CameraKeyEq::CameraKeyEq(const
      #      QSSGLayerRenderData::CameraKeyEq &other)
      self._noteCreation(
          QSSGLayerRenderData.CameraKeyEq, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGLayerRenderData11CameraKeyEqC1ERKS0_',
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

  class CameraKeyHash(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGLayerRenderData::CameraKeyHash: a plain Python
    object standing in front of one C++ QSSGLayerRenderData::CameraKeyHash.

    C++ hands a QSSGLayerRenderData::CameraKeyHash around as a copy, so every
    C++ QSSGLayerRenderData::CameraKeyHash behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGLayerRenderData::CameraKeyHash yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'std::size_t QSSGLayerRenderData::CameraKeyHash::operator()(const
      CameraKey &k) const': names 'QSSGLayerRenderData::CameraKey', which has
      no cute class yet.
    - Qt's 'QSSGLayerRenderData::CameraKeyHash::~CameraKeyHash()': the
      destructor: Python removes its C++ QSSGLayerRenderData::CameraKeyHash
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGLayerRenderData::CameraKeyHash is created at the first use,
      not by 'QSSGLayerRenderData::CameraKeyHash(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGLayerRenderData::CameraKeyHash back gives a
      copy the ritual made for Python, in a new cute
      QSSGLayerRenderData::CameraKeyHash.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGLayerRenderData::CameraKeyHash'

    #  Qt's '~QSSGLayerRenderData::CameraKeyHash()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGLayerRenderData::CameraKeyHash
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSSGLayerRenderData13CameraKeyHashD1Ev'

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

    def __copy__(self) -> CameraKeyHash:
      """
      Gives a new QSSGLayerRenderData::CameraKeyHash made by Qt's copy
      constructor: a C++ QSSGLayerRenderData::CameraKeyHash of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGLayerRenderData.CameraKeyHash(self)

    def __deepcopy__(self, memo: dict) -> CameraKeyHash:
      """As '__copy__': C++ copies a QSSGLayerRenderData::CameraKeyHash whole."""
      return QSSGLayerRenderData.CameraKeyHash(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::CameraKeyHash::CameraKeyHash()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-camerakeyhash.html
      """
      #  QSSGLayerRenderData::CameraKeyHash::CameraKeyHash()
      self._noteCreation(
          QSSGLayerRenderData.CameraKeyHash, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGLayerRenderData13CameraKeyHashC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGLayerRenderData.CameraKeyHash) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::CameraKeyHash::CameraKeyHash(const
      QSSGLayerRenderData::CameraKeyHash &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-camerakeyhash.html

      Parameters
      ----------

      other : QSSGLayerRenderData.CameraKeyHash
        Passed on as a value: Qt reads the C++
        QSSGLayerRenderData::CameraKeyHash, which stays Python's own.
      """
      #  QSSGLayerRenderData::CameraKeyHash::CameraKeyHash(const
      #      QSSGLayerRenderData::CameraKeyHash &other)
      self._noteCreation(
          QSSGLayerRenderData.CameraKeyHash, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGLayerRenderData13CameraKeyHashC1ERKS0_',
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

  class ExtensionContext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGLayerRenderData::ExtensionContext: a plain
    Python object standing in front of one C++
    QSSGLayerRenderData::ExtensionContext.

    C++ hands a QSSGLayerRenderData::ExtensionContext around as a copy, so
    every C++ QSSGLayerRenderData::ExtensionContext behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGLayerRenderData::ExtensionContext yet. It can be
    made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QSSGLayerRenderData::ExtensionContext that Python can read are
    attributes, 5 in all: 'owner', 'camera', 'filter', 'index', 'slot'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGLayerRenderData::ExtensionContext::~ExtensionContext()': the
      destructor: Python removes its C++
      QSSGLayerRenderData::ExtensionContext by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QSSGLayerRenderData::ExtensionContext is created at the first
      use, not by 'QSSGLayerRenderData::ExtensionContext(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGLayerRenderData::ExtensionContext back gives a
      copy the ritual made for Python, in a new cute
      QSSGLayerRenderData::ExtensionContext.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QSSGRenderCamera = WAIT['QSSGRenderCamera']
      QSSGRenderExtension = WAIT['QSSGRenderExtension']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGLayerRenderData::ExtensionContext'

    #  Qt's '~QSSGLayerRenderData::ExtensionContext()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QSSGLayerRenderData::ExtensionContext behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QSSGLayerRenderData16ExtensionContextD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGLayerRenderData::ExtensionContext, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    owner = Field()
    camera = Field()
    filter = Field()
    index = Field()
    slot = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @owner.GET
    def _getOwner(self) -> Optional[QSSGRenderExtension]:
      """
      Reads Qt's data member 'const QSSGRenderExtension *
      QSSGLayerRenderData::ExtensionContext::owner'.
      """
      #  reads the data member const QSSGRenderExtension *
      #      QSSGLayerRenderData::ExtensionContext::owner
      address = self.uglySide.call(
          'ritual_get_19QSSGLayerRenderData16ExtensionContext5owner',
      )
      from . import QSSGRenderExtension
      return QSSGRenderExtension._cuteAt(address)

    @camera.GET
    def _getCamera(self) -> Optional[QSSGRenderCamera]:
      """
      Reads Qt's data member 'QSSGRenderCamera *
      QSSGLayerRenderData::ExtensionContext::camera'.
      """
      #  reads the data member QSSGRenderCamera *
      #      QSSGLayerRenderData::ExtensionContext::camera
      address = self.uglySide.call(
          'ritual_get_19QSSGLayerRenderData16ExtensionContext6camera',
      )
      from . import QSSGRenderCamera
      return QSSGRenderCamera._cuteAt(address)

    @filter.GET
    def _getFilter(self) -> QSSGRenderablesFilters:
      """
      Reads Qt's data member 'QSSGRenderablesFilters
      QSSGLayerRenderData::ExtensionContext::filter'.
      """
      #  reads the data member QSSGRenderablesFilters
      #      QSSGLayerRenderData::ExtensionContext::filter
      return QSSGRenderablesFilters(self.uglySide.call(
          'ritual_get_19QSSGLayerRenderData16ExtensionContext6filter',
      ))

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'size_t
      QSSGLayerRenderData::ExtensionContext::index'.
      """
      #  reads the data member size_t
      #      QSSGLayerRenderData::ExtensionContext::index
      return self.uglySide.call(
          'ritual_get_19QSSGLayerRenderData16ExtensionContext5index',
      )

    @slot.GET
    def _getSlot(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGLayerRenderData::ExtensionContext::slot'.
      """
      #  reads the data member quint32
      #      QSSGLayerRenderData::ExtensionContext::slot
      return self.uglySide.call(
          'ritual_get_19QSSGLayerRenderData16ExtensionContext4slot',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @owner.SET
    def _setOwner(self, value: QSSGRenderExtension) -> None:
      """
      Writes Qt's data member 'const QSSGRenderExtension *
      QSSGLayerRenderData::ExtensionContext::owner'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderExtension
      if not isinstance(value, (QSSGRenderExtension, NoneType)):
        raise TypeException('owner', value, QSSGRenderExtension, NoneType)
      #  writes the data member const QSSGRenderExtension *
      #      QSSGLayerRenderData::ExtensionContext::owner
      self.uglySide.call(
          'ritual_set_19QSSGLayerRenderData16ExtensionContext5owner',
          self._addressOf(value),
      )

    @camera.SET
    def _setCamera(self, value: QSSGRenderCamera) -> None:
      """
      Writes Qt's data member 'QSSGRenderCamera *
      QSSGLayerRenderData::ExtensionContext::camera'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderCamera
      if not isinstance(value, (QSSGRenderCamera, NoneType)):
        raise TypeException('camera', value, QSSGRenderCamera, NoneType)
      #  writes the data member QSSGRenderCamera *
      #      QSSGLayerRenderData::ExtensionContext::camera
      self.uglySide.call(
          'ritual_set_19QSSGLayerRenderData16ExtensionContext6camera',
          self._addressOf(value),
      )

    @filter.SET
    def _setFilter(self, value: QSSGRenderablesFilters) -> None:
      """
      Writes Qt's data member 'QSSGRenderablesFilters
      QSSGLayerRenderData::ExtensionContext::filter'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderablesFilters):
        raise TypeException('filter', value, QSSGRenderablesFilters)
      #  writes the data member QSSGRenderablesFilters
      #      QSSGLayerRenderData::ExtensionContext::filter
      self.uglySide.call(
          'ritual_set_19QSSGLayerRenderData16ExtensionContext6filter',
          value.value,
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QSSGLayerRenderData::ExtensionContext::index'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member size_t
      #      QSSGLayerRenderData::ExtensionContext::index
      self.uglySide.call(
          'ritual_set_19QSSGLayerRenderData16ExtensionContext5index', value,
      )

    @slot.SET
    def _setSlot(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGLayerRenderData::ExtensionContext::slot'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('slot', value, int)
      #  writes the data member quint32
      #      QSSGLayerRenderData::ExtensionContext::slot
      self.uglySide.call(
          'ritual_set_19QSSGLayerRenderData16ExtensionContext4slot', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExtensionContext:
      """
      Gives a new QSSGLayerRenderData::ExtensionContext made by Qt's copy
      constructor: a C++ QSSGLayerRenderData::ExtensionContext of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGLayerRenderData.ExtensionContext(self)

    def __deepcopy__(self, memo: dict) -> ExtensionContext:
      """As '__copy__': C++ copies a QSSGLayerRenderData::ExtensionContext whole."""
      return QSSGLayerRenderData.ExtensionContext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::ExtensionContext::ExtensionContext()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-extensioncontext.html
      """
      #  QSSGLayerRenderData::ExtensionContext::ExtensionContext()
      self._noteCreation(
          QSSGLayerRenderData.ExtensionContext, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGLayerRenderData16ExtensionContextC1Ev',
          ))

    @overload(QSSGRenderExtension, QSSGRenderCamera, int, int)
    @overload(QSSGRenderExtension, NoneType, int, int)
    def __init__(
        self,
        ownerExt: QSSGRenderExtension,
        cam: Optional[QSSGRenderCamera],
        idx: int,
        slot: int,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::ExtensionContext::ExtensionContext(const
      QSSGRenderExtension &ownerExt, QSSGRenderCamera *cam, size_t idx,
      quint32 slot)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-extensioncontext.html

      Parameters
      ----------

      ownerExt : QSSGRenderExtension
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.

      cam : Optional[QSSGRenderCamera]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      idx : int
        Passed on as it is.

      slot : int
        Passed on as it is.
      """
      #  QSSGLayerRenderData::ExtensionContext::ExtensionContext(const
      #      QSSGRenderExtension &ownerExt, QSSGRenderCamera *cam, size_t
      #      idx, quint32 slot)
      self._noteCreation(
          QSSGLayerRenderData.ExtensionContext, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGLayerRenderData16ExtensionContextC1ERK19QSSGR'
              'enderExtensionP16QSSGRenderCameramj',
              self._addressOf(ownerExt), self._addressOf(cam), idx, slot,
          ))

    @overload(THIS)
    def __init__(self, other: QSSGLayerRenderData.ExtensionContext) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::ExtensionContext::ExtensionContext(const
      QSSGLayerRenderData::ExtensionContext &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-extensioncontext.html

      Parameters
      ----------

      other : QSSGLayerRenderData.ExtensionContext
        Passed on as a value: Qt reads the C++
        QSSGLayerRenderData::ExtensionContext, which stays Python's own.
      """
      #  QSSGLayerRenderData::ExtensionContext::ExtensionContext(const
      #      QSSGLayerRenderData::ExtensionContext &other)
      self._noteCreation(
          QSSGLayerRenderData.ExtensionContext, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGLayerRenderData16ExtensionContextC1ERKS0_',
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
          QSSGLayerRenderData.GlobalRenderProperties,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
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
          QSSGLayerRenderData.GlobalRenderProperties,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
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
          QSSGLayerRenderData.NodeCollection, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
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

  class SavedRenderState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGLayerRenderData::SavedRenderState: a plain
    Python object standing in front of one C++
    QSSGLayerRenderData::SavedRenderState.

    C++ hands a QSSGLayerRenderData::SavedRenderState around as a copy, so
    every C++ QSSGLayerRenderData::SavedRenderState behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGLayerRenderData::SavedRenderState yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGLayerRenderData::SavedRenderState that Python can read are
    attributes, 3 in all: 'viewport', 'scissorRect', 'dpr'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGLayerRenderData::SavedRenderState::~SavedRenderState()': the
      destructor: Python removes its C++
      QSSGLayerRenderData::SavedRenderState by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QSSGLayerRenderData::SavedRenderState is created at the first
      use, not by 'QSSGLayerRenderData::SavedRenderState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGLayerRenderData::SavedRenderState back gives a
      copy the ritual made for Python, in a new cute
      QSSGLayerRenderData::SavedRenderState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGLayerRenderData::SavedRenderState'

    #  Qt's '~QSSGLayerRenderData::SavedRenderState()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QSSGLayerRenderData::SavedRenderState behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QSSGLayerRenderData16SavedRenderStateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGLayerRenderData::SavedRenderState, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    viewport = Field()
    scissorRect = Field()
    dpr = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @viewport.GET
    def _getViewport(self) -> QRect:
      """
      Reads Qt's data member 'QRect
      QSSGLayerRenderData::SavedRenderState::viewport' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGLayerRenderData::SavedRenderState. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRect
      #      QSSGLayerRenderData::SavedRenderState::viewport
      address = self.uglySide.call(
          'ritual_get_19QSSGLayerRenderData16SavedRenderState8viewport',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @scissorRect.GET
    def _getScissorRect(self) -> QRect:
      """
      Reads Qt's data member 'QRect
      QSSGLayerRenderData::SavedRenderState::scissorRect' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGLayerRenderData::SavedRenderState. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRect
      #      QSSGLayerRenderData::SavedRenderState::scissorRect
      address = self.uglySide.call(
          'ritual_get_19QSSGLayerRenderData16SavedRenderState11scissorRect',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @dpr.GET
    def _getDpr(self) -> float:
      """
      Reads Qt's data member 'float
      QSSGLayerRenderData::SavedRenderState::dpr'.
      """
      #  reads the data member float
      #      QSSGLayerRenderData::SavedRenderState::dpr
      return self.uglySide.call(
          'ritual_get_19QSSGLayerRenderData16SavedRenderState3dpr',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @viewport.SET
    def _setViewport(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect
      QSSGLayerRenderData::SavedRenderState::viewport'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('viewport', value, QRect)
      #  writes the data member QRect
      #      QSSGLayerRenderData::SavedRenderState::viewport
      self.uglySide.call(
          'ritual_set_19QSSGLayerRenderData16SavedRenderState8viewport',
          self._valueOf(value),
      )

    @scissorRect.SET
    def _setScissorRect(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect
      QSSGLayerRenderData::SavedRenderState::scissorRect'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('scissorRect', value, QRect)
      #  writes the data member QRect
      #      QSSGLayerRenderData::SavedRenderState::scissorRect
      self.uglySide.call(
          'ritual_set_19QSSGLayerRenderData16SavedRenderState11scissorRect',
          self._valueOf(value),
      )

    @dpr.SET
    def _setDpr(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGLayerRenderData::SavedRenderState::dpr'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dpr', value, int, float)
      #  writes the data member float
      #      QSSGLayerRenderData::SavedRenderState::dpr
      self.uglySide.call(
          'ritual_set_19QSSGLayerRenderData16SavedRenderState3dpr', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SavedRenderState:
      """
      Gives a new QSSGLayerRenderData::SavedRenderState made by Qt's copy
      constructor: a C++ QSSGLayerRenderData::SavedRenderState of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGLayerRenderData.SavedRenderState(self)

    def __deepcopy__(self, memo: dict) -> SavedRenderState:
      """As '__copy__': C++ copies a QSSGLayerRenderData::SavedRenderState whole."""
      return QSSGLayerRenderData.SavedRenderState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::SavedRenderState::SavedRenderState()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-savedrenderstate.html
      """
      #  QSSGLayerRenderData::SavedRenderState::SavedRenderState()
      self._noteCreation(
          QSSGLayerRenderData.SavedRenderState, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGLayerRenderData16SavedRenderStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGLayerRenderData.SavedRenderState) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLayerRenderData::SavedRenderState::SavedRenderState(const
      QSSGLayerRenderData::SavedRenderState &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglayerrenderdata-savedrenderstate.html

      Parameters
      ----------

      other : QSSGLayerRenderData.SavedRenderState
        Passed on as a value: Qt reads the C++
        QSSGLayerRenderData::SavedRenderState, which stays Python's own.
      """
      #  QSSGLayerRenderData::SavedRenderState::SavedRenderState(const
      #      QSSGLayerRenderData::SavedRenderState &other)
      self._noteCreation(
          QSSGLayerRenderData.SavedRenderState, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGLayerRenderData16SavedRenderStateC1ERKS0_',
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
  @overload(QSSGClippingFrustum, QList[QSSGRenderableObjectHandle])
  def frustumCullingInline(
      clipFrustum: QSSGClippingFrustum,
      renderables: QList[QSSGRenderableObjectHandle],
  ) -> Tuple[int, QList[QSSGRenderableObjectHandle]]:
    """
    Calls Qt's 'qsizetype QSSGLayerRenderData::frustumCullingInline(const
    QSSGClippingFrustum &clipFrustum, QSSGRenderableObjectList
    &renderables)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#frustumCullingInline

    Parameters
    ----------

    clipFrustum : QSSGClippingFrustum
      Passed on as a value: Qt reads the C++ QSSGClippingFrustum, which stays
      Python's own.

    renderables : QList[QSSGRenderableObjectHandle]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    Tuple[int, QList[QSSGRenderableObjectHandle]]
      What Qt gave back. Then what Qt left in 'renderables'.
    """
    #  qsizetype QSSGLayerRenderData::frustumCullingInline(const
    #      QSSGClippingFrustum &clipFrustum, QSSGRenderableObjectList
    #      &renderables)
    given = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGLayerRenderData20frustumCullingInlineERK19QSSGClipp'
        'ingFrustumR5QListI26QSSGRenderableObjectHandleE',
        CuteMixin._valueOf(clipFrustum), CuteMixin._valueOf(renderables),
    )
    return given, renderables

  @staticmethod
  @overload(int, QList[QSSGRenderableObjectHandle])
  def filterLayerMaskInline(
      layerMask: int,
      renderables: QList[QSSGRenderableObjectHandle],
  ) -> Tuple[int, QList[QSSGRenderableObjectHandle]]:
    """
    Calls Qt's 'qsizetype QSSGLayerRenderData::filterLayerMaskInline(quint32
    layerMask, QSSGRenderableObjectList &renderables)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#filterLayerMaskInline

    Parameters
    ----------

    layerMask : int
      Passed on as it is.

    renderables : QList[QSSGRenderableObjectHandle]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    Tuple[int, QList[QSSGRenderableObjectHandle]]
      What Qt gave back. Then what Qt left in 'renderables'.
    """
    #  qsizetype QSSGLayerRenderData::filterLayerMaskInline(quint32
    #      layerMask, QSSGRenderableObjectList &renderables)
    given = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGLayerRenderData21filterLayerMaskInlineEjR5QListI26Q'
        'SSGRenderableObjectHandleE',
        layerMask, CuteMixin._valueOf(renderables),
    )
    return given, renderables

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
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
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
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGLayerRenderData17prepareInstancingEP14QSSGRhiContex'
        'tP20QSSGSubsetRenderableRK9QVector3DS6_ff',
        CuteMixin._addressOf(rhiCtx), CuteMixin._addressOf(renderable),
        CuteMixin._valueOf(cameraDirection),
        CuteMixin._valueOf(cameraPosition), minThreshold, maxThreshold,
    )

  @staticmethod
  @overload(QSSGRenderContextInterface)
  def perFrameAllocator(
      ctx: QSSGRenderContextInterface,
  ) -> Optional[QSSGPerFrameAllocator]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGPerFrameAllocator>
    &QSSGLayerRenderData::perFrameAllocator(QSSGRenderContextInterface
    &ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#perFrameAllocator

    Parameters
    ----------

    ctx : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGPerFrameAllocator]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QSSGPerFrameAllocator>
    #      &QSSGLayerRenderData::perFrameAllocator(QSSGRenderContextInterface
    #      &ctx)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGLayerRenderData17perFrameAllocatorER26QSSGRenderCon'
        'textInterface',
        CuteMixin._addressOf(ctx),
    )
    from . import QSSGPerFrameAllocator
    return QSSGPerFrameAllocator._cuteAt(address)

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
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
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
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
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
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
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
  bakedLightingModels = Field()
  renderedBakedLightingModels = Field()
  layerPrepResult = Field()
  m_particleShaderEntries = Field()
  nonExplicitCameraWithLayerMaskWarningShown = Field()
  tooManyLightsWarningShown = Field()
  tooManyDirectionalLightsWarningShown = Field()
  oitWarningUnsupportedShown = Field()
  oitWarningInvalidBlendModeShown = Field()
  orderIndependentTransparencyEnabled = Field()
  disableMainPasses = Field()
  skyMaterialTexture = Field()
  nodeData = Field()
  generatedShaderString = Field()
  savedRenderState = Field()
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
  shadowMapManager = Field()
  reflectionMapManager = Field()
  skyMaterialManager = Field()
  userRenderPassManager = Field()
  motionVectorMapManager = Field()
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

  @m_particleShaderEntries.GET
  def _getM_particleShaderEntries(self) -> QSet[QQsbCollection.Entry]:
    """
    Reads Qt's data member 'QQsbCollection::EntryMap
    QSSGLayerRenderData::m_particleShaderEntries' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGLayerRenderData. It keeps this object alive while it is held.
    """
    #  reads the data member QQsbCollection::EntryMap
    #      QSSGLayerRenderData::m_particleShaderEntries
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData23m_particleShaderEntries',
    )
    return QSet[QQsbCollection.Entry]._cuteInside(address, self)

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

  @nodeData.GET
  def _getNodeData(self) -> Optional[QSSGGlobalRenderNodeData]:
    """
    Reads Qt's data member 'std::shared_ptr<QSSGGlobalRenderNodeData>
    QSSGLayerRenderData::nodeData'.
    """
    #  reads the data member std::shared_ptr<QSSGGlobalRenderNodeData>
    #      QSSGLayerRenderData::nodeData
    address = self.uglySide.call('ritual_get_19QSSGLayerRenderData8nodeData')
    return QSSGGlobalRenderNodeData._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGLayerRenderData__ssp_QSSGGlobalRenderNodeData')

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

  @savedRenderState.GET
  def _getSavedRenderState(self) -> Optional[SavedRenderState]:
    """
    Reads Qt's data member
    'std::optional<QSSGLayerRenderData::SavedRenderState>
    QSSGLayerRenderData::savedRenderState'.
    """
    #  reads the data member std::optional<SavedRenderState>
    #      QSSGLayerRenderData::savedRenderState
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData16savedRenderState',
    )
    if address is None:
      return None
    return QSSGLayerRenderData.SavedRenderState._cuteOwning(address)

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

  @shadowMapManager.GET
  def _getShadowMapManager(self) -> Optional[QSSGRenderShadowMap]:
    """
    Reads Qt's data member 'QSSGRenderShadowMapPtr
    QSSGLayerRenderData::shadowMapManager'.
    """
    #  reads the data member QSSGRenderShadowMapPtr
    #      QSSGLayerRenderData::shadowMapManager
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData16shadowMapManager',
    )
    from . import QSSGRenderShadowMap
    return QSSGRenderShadowMap._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGLayerRenderData__ssp_QSSGRenderShadowMap')

  @reflectionMapManager.GET
  def _getReflectionMapManager(self) -> Optional[QSSGRenderReflectionMap]:
    """
    Reads Qt's data member 'QSSGRenderReflectionMapPtr
    QSSGLayerRenderData::reflectionMapManager'.
    """
    #  reads the data member QSSGRenderReflectionMapPtr
    #      QSSGLayerRenderData::reflectionMapManager
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData20reflectionMapManager',
    )
    from . import QSSGRenderReflectionMap
    return QSSGRenderReflectionMap._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGLayerRenderData__ssp_QSSGRenderReflectionMap')

  @skyMaterialManager.GET
  def _getSkyMaterialManager(self) -> Optional[QSSGRenderSkyMaterialManager]:
    """
    Reads Qt's data member 'QSSGRenderSkyMaterialManagerPtr
    QSSGLayerRenderData::skyMaterialManager'.
    """
    #  reads the data member QSSGRenderSkyMaterialManagerPtr
    #      QSSGLayerRenderData::skyMaterialManager
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData18skyMaterialManager',
    )
    from . import QSSGRenderSkyMaterialManager
    return QSSGRenderSkyMaterialManager._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGLayerRenderData__ssp_QSSGRenderSkyMaterialManager')

  @userRenderPassManager.GET
  def _getUserRenderPassManager(self) -> Optional[QSSGUserRenderPassManager]:
    """
    Reads Qt's data member 'QSSGUserRenderPassManagerPtr
    QSSGLayerRenderData::userRenderPassManager'.
    """
    #  reads the data member QSSGUserRenderPassManagerPtr
    #      QSSGLayerRenderData::userRenderPassManager
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData21userRenderPassManager',
    )
    from . import QSSGUserRenderPassManager
    return QSSGUserRenderPassManager._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGLayerRenderData__ssp_QSSGUserRenderPassManager')

  @motionVectorMapManager.GET
  def _getMotionVectorMapManager(
      self,
  ) -> Optional[QSSGRenderMotionVectorMap]:
    """
    Reads Qt's data member 'QSSGRenderMotionVectorMapPtr
    QSSGLayerRenderData::motionVectorMapManager'.
    """
    #  reads the data member QSSGRenderMotionVectorMapPtr
    #      QSSGLayerRenderData::motionVectorMapManager
    address = self.uglySide.call(
        'ritual_get_19QSSGLayerRenderData22motionVectorMapManager',
    )
    from . import QSSGRenderMotionVectorMap
    return QSSGRenderMotionVectorMap._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGLayerRenderData__ssp_QSSGRenderMotionVectorMap')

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

  @overload(QSSGCameraId)
  def getCamera(self, id: QSSGCameraId) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QSSGLayerRenderData::getCamera(QSSGCameraId id) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssglayerrenderdata.html#getCamera

    Parameters
    ----------

    id : QSSGCameraId
      Passed on as its number.

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderGraphObject *QSSGLayerRenderData::getCamera(QSSGCameraId id)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData9getCameraE12QSSGCameraId', id.value,
    )
    from . import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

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

  @overload(QSSGRenderItem2D)
  def getItem2DRenderer(
      self,
      item: QSSGRenderItem2D,
  ) -> Optional[QSGRenderer]:
    """
    Calls Qt's 'QSSGRenderItem2DData::Item2DRenderer
    QSSGLayerRenderData::getItem2DRenderer(const QSSGRenderItem2D &item)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getItem2DRenderer

    Parameters
    ----------

    item : QSSGRenderItem2D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSGRenderer]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  QSSGRenderItem2DData::Item2DRenderer
    #      QSSGLayerRenderData::getItem2DRenderer(const QSSGRenderItem2D
    #      &item) const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGLayerRenderData17getItem2DRendererERK16QSSGRenderI'
        'tem2D',
        self._addressOf(item),
    )
    from ..QtQuick import QSGRenderer
    return QSGRenderer._cuteAt(address)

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

  @m_particleShaderEntries.SET
  def _setM_particleShaderEntries(
      self,
      value: QSet[QQsbCollection.Entry],
  ) -> None:
    """
    Writes Qt's data member 'QQsbCollection::EntryMap
    QSSGLayerRenderData::m_particleShaderEntries'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QQsbCollection.Entry](value)
    if not isinstance(value, QSet[QQsbCollection.Entry]):
      raise TypeException(
          'm_particleShaderEntries', value, QSet[QQsbCollection.Entry])
    #  writes the data member QQsbCollection::EntryMap
    #      QSSGLayerRenderData::m_particleShaderEntries
    self.uglySide.call(
        'ritual_set_19QSSGLayerRenderData23m_particleShaderEntries',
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

  @overload(QSSGRenderablesId, QSSGRenderModel, QMatrix4x4)
  def setGlobalTransform(
      self,
      renderablesId: QSSGRenderablesId,
      model: QSSGRenderModel,
      mvp: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGLayerRenderData::setGlobalTransform(QSSGRenderablesId renderablesId,
    const QSSGRenderModel &model, const QMatrix4x4 &mvp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#setGlobalTransform

    Parameters
    ----------

    renderablesId : QSSGRenderablesId
      Passed on as its number.

    model : QSSGRenderModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    mvp : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void QSSGLayerRenderData::setGlobalTransform(QSSGRenderablesId
    #      renderablesId, const QSSGRenderModel &model, const QMatrix4x4
    #      &mvp)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData18setGlobalTransformE17QSSGRenderabl'
        'esIdRK15QSSGRenderModelRK10QMatrix4x4',
        renderablesId.value, self._addressOf(model), self._valueOf(mvp),
    )

  @overload(QSSGRenderablesId, QSSGRenderModel, float)
  def setGlobalOpacity(
      self,
      renderablesId: QSSGRenderablesId,
      model: QSSGRenderModel,
      opacity: float,
  ) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderData::setGlobalOpacity(QSSGRenderablesId
    renderablesId, const QSSGRenderModel &model, float opacity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#setGlobalOpacity

    Parameters
    ----------

    renderablesId : QSSGRenderablesId
      Passed on as its number.

    model : QSSGRenderModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    opacity : float
      Passed on as it is.
    """
    #  void QSSGLayerRenderData::setGlobalOpacity(QSSGRenderablesId
    #      renderablesId, const QSSGRenderModel &model, float opacity)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData16setGlobalOpacityE17QSSGRenderables'
        'IdRK15QSSGRenderModelf',
        renderablesId.value, self._addressOf(model), opacity,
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
    self._noteCreation(QSSGLayerRenderData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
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

  def getSortedBakedLightingModels(self) -> QList[QSSGBakedLightingModel]:
    """
    Calls Qt's 'const QVector<QSSGBakedLightingModel>
    &QSSGLayerRenderData::getSortedBakedLightingModels()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Returns
    -------

    QList[QSSGBakedLightingModel]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QVector<QSSGBakedLightingModel>
    #      &QSSGLayerRenderData::getSortedBakedLightingModels()
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData28getSortedBakedLightingModelsEv',
    )
    from . import QSSGBakedLightingModel
    return QList[QSSGBakedLightingModel]._cuteOwning(address)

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

  @overload(
      QSSGRenderCamera, QList[QSSGRenderableObjectHandle], QSSGBounds3,
      QSSGBounds3,
  )
  def getShadowCastingObjects(
      self,
      camera: QSSGRenderCamera,
      outObjects: QList[QSSGRenderableObjectHandle],
      outBoundsCasting: QSSGBounds3,
      outBoundsReceiving: QSSGBounds3,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Calls Qt's 'void QSSGLayerRenderData::getShadowCastingObjects(const
    QSSGRenderCamera &camera, QSSGRenderableObjectList &outObjects,
    QSSGBounds3 &outBoundsCasting, QSSGBounds3 &outBoundsReceiving)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getShadowCastingObjects

    Parameters
    ----------

    camera : QSSGRenderCamera
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    outObjects : QList[QSSGRenderableObjectHandle]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    outBoundsCasting : QSSGBounds3
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    outBoundsReceiving : QSSGBounds3
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QList[QSSGRenderableObjectHandle]
      What Qt left in 'outObjects', in that order.
    """
    #  void QSSGLayerRenderData::getShadowCastingObjects(const
    #      QSSGRenderCamera &camera, QSSGRenderableObjectList &outObjects,
    #      QSSGBounds3 &outBoundsCasting, QSSGBounds3 &outBoundsReceiving)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData23getShadowCastingObjectsERK16QSSGRe'
        'nderCameraR5QListI26QSSGRenderableObjectHandleER11QSSGBounds3S8_',
        self._addressOf(camera), self._valueOf(outObjects),
        self._addressOf(outBoundsCasting),
        self._addressOf(outBoundsReceiving),
    )
    return outObjects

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

  @overload(QSSGRenderExtension)
  @overload(QSSGRenderExtension, QSSGRenderCamera)
  @overload(QSSGRenderExtension, NoneType)
  @overload(QSSGRenderExtension, QSSGRenderCamera, int)
  @overload(QSSGRenderExtension, NoneType, int)
  def getOrCreateExtensionContext(
      self,
      ext: QSSGRenderExtension,
      camera: Optional[QSSGRenderCamera] = None,
      slot: int = 0,
  ) -> QSSGPrepContextId:
    """
    Calls Qt's 'QSSGPrepContextId
    QSSGLayerRenderData::getOrCreateExtensionContext(const
    QSSGRenderExtension &ext, QSSGRenderCamera *camera, quint32 slot)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html

    Parameters
    ----------

    ext : QSSGRenderExtension
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    camera : Optional[QSSGRenderCamera]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    slot : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QSSGPrepContextId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGPrepContextId(number)' gives.
    """
    #  QSSGPrepContextId
    #      QSSGLayerRenderData::getOrCreateExtensionContext(const
    #      QSSGRenderExtension &ext, QSSGRenderCamera *camera, quint32 slot)
    return QSSGPrepContextId(self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData27getOrCreateExtensionContextERK19QS'
        'SGRenderExtensionP16QSSGRenderCameraj',
        self._addressOf(ext), self._addressOf(camera), slot,
    ))

  @overload(QSSGPrepContextId, QSSGRenderModel)
  def getGlobalTransform(
      self,
      prepId: QSSGPrepContextId,
      model: QSSGRenderModel,
  ) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4
    QSSGLayerRenderData::getGlobalTransform(QSSGPrepContextId prepId, const
    QSSGRenderModel &model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getGlobalTransform

    Parameters
    ----------

    prepId : QSSGPrepContextId
      Passed on as its number.

    model : QSSGRenderModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QSSGLayerRenderData::getGlobalTransform(QSSGPrepContextId
    #      prepId, const QSSGRenderModel &model)
    address = self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData18getGlobalTransformE17QSSGPrepConte'
        'xtIdRK15QSSGRenderModel',
        prepId.value, self._addressOf(model),
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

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

  @overload(QSSGPrepContextId, QSSGRenderModel)
  def getGlobalOpacity(
      self,
      prepId: QSSGPrepContextId,
      model: QSSGRenderModel,
  ) -> float:
    """
    Calls Qt's 'float QSSGLayerRenderData::getGlobalOpacity(QSSGPrepContextId
    prepId, const QSSGRenderModel &model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#getGlobalOpacity

    Parameters
    ----------

    prepId : QSSGPrepContextId
      Passed on as its number.

    model : QSSGRenderModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  float QSSGLayerRenderData::getGlobalOpacity(QSSGPrepContextId prepId,
    #      const QSSGRenderModel &model)
    return self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData16getGlobalOpacityE17QSSGPrepContext'
        'IdRK15QSSGRenderModel',
        prepId.value, self._addressOf(model),
    )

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

  @overload(
      QSSGRenderContextInterface, QSSGPrepContextId, QSSGRenderablesId,
      float,
  )
  def prepareModelsForRender(
      self,
      contextInterface: QSSGRenderContextInterface,
      prepId: QSSGPrepContextId,
      renderablesId: QSSGRenderablesId,
      lodThreshold: float,
  ) -> QSSGPrepResultId:
    """
    Calls Qt's 'QSSGPrepResultId
    QSSGLayerRenderData::prepareModelsForRender(QSSGRenderContextInterface
    &contextInterface, QSSGPrepContextId prepId, QSSGRenderablesId
    renderablesId, float lodThreshold)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#prepareModelsForRender

    Parameters
    ----------

    contextInterface : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    prepId : QSSGPrepContextId
      Passed on as its number.

    renderablesId : QSSGRenderablesId
      Passed on as its number.

    lodThreshold : float
      Passed on as it is.

    Returns
    -------

    QSSGPrepResultId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSSGPrepResultId(number)'
      gives.
    """
    #  QSSGPrepResultId QSSGLayerRenderData::prepareModelsForRender(
    #      QSSGRenderContextInterface &contextInterface, QSSGPrepContextId
    #      prepId, QSSGRenderablesId renderablesId, float lodThreshold)
    return QSSGPrepResultId(self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData22prepareModelsForRenderER26QSSGRend'
        'erContextInterface17QSSGPrepContextId17QSSGRenderablesIdf',
        self._addressOf(contextInterface), prepId.value, renderablesId.value,
        lodThreshold,
    ))

  @overload(
      QSSGRenderContextInterface, QSSGPrepResultId, QRhiRenderPassDescriptor,
      QSSGRhiGraphicsPipelineState, QSSGRenderablesFilters,
  )
  @overload(
      QSSGRenderContextInterface, QSSGPrepResultId, NoneType,
      QSSGRhiGraphicsPipelineState, QSSGRenderablesFilters,
  )
  def prepareRenderables(
      self,
      ctx: QSSGRenderContextInterface,
      prepId: QSSGPrepResultId,
      renderPassDescriptor: Optional[QRhiRenderPassDescriptor],
      ps: QSSGRhiGraphicsPipelineState,
      filter: QSSGRenderablesFilters,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGLayerRenderData::prepareRenderables(QSSGRenderContextInterface &ctx,
    QSSGPrepResultId prepId, QRhiRenderPassDescriptor *renderPassDescriptor,
    const QSSGRhiGraphicsPipelineState &ps, QSSGRenderablesFilters filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#prepareRenderables

    Parameters
    ----------

    ctx : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    prepId : QSSGPrepResultId
      Passed on as its number.

    renderPassDescriptor : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ps : QSSGRhiGraphicsPipelineState
      Passed on as a value: Qt reads the C++ QSSGRhiGraphicsPipelineState,
      which stays Python's own.

    filter : QSSGRenderablesFilters
      Passed on as its number.
    """
    #  void
    #      QSSGLayerRenderData::prepareRenderables(QSSGRenderContextInterface
    #      &ctx, QSSGPrepResultId prepId, QRhiRenderPassDescriptor
    #      *renderPassDescriptor, const QSSGRhiGraphicsPipelineState &ps,
    #      QSSGRenderablesFilters filter)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData18prepareRenderablesER26QSSGRenderCo'
        'ntextInterface16QSSGPrepResultIdP24QRhiRenderPassDescriptorRK28QSS'
        'GRhiGraphicsPipelineState6QFlagsI21QSSGRenderablesFilterE',
        self._addressOf(ctx), prepId.value,
        self._addressOf(renderPassDescriptor), self._valueOf(ps),
        filter.value,
    )

  @overload(QSSGRenderContextInterface, QSSGPrepResultId)
  def renderRenderables(
      self,
      ctx: QSSGRenderContextInterface,
      prepId: QSSGPrepResultId,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGLayerRenderData::renderRenderables(QSSGRenderContextInterface &ctx,
    QSSGPrepResultId prepId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderdata.html#renderRenderables

    Parameters
    ----------

    ctx : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    prepId : QSSGPrepResultId
      Passed on as its number.
    """
    #  void QSSGLayerRenderData::renderRenderables(QSSGRenderContextInterface
    #      &ctx, QSSGPrepResultId prepId)
    self.uglySide.call(
        'ritual_ZN19QSSGLayerRenderData17renderRenderablesER26QSSGRenderCon'
        'textInterface16QSSGPrepResultId',
        self._addressOf(ctx), prepId.value,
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
    names a list of the enum 'QSSGNodeId', which no class declares, so no
    class has the rituals of its list.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.createRenderables' has no cute function yet. "
        "Qt's 'QSSGRenderablesId "
        "QSSGLayerRenderData::createRenderables(QSSGPrepContextId prepId, "
        "const QSSGNodeIdList &nodes, QSSGRenderHelpers::CreateFlags "
        "createFlags)': names a list of the enum 'QSSGNodeId', which no "
        "class declares, so no class has the rituals of its list.")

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
      'QSSGRenderItem2DData::getModelViewProjection(QSSGRenderStorageHandle<(
      HandleType)1>) const', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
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
        "'QSSGRenderItem2DData::getModelViewProjection(QSSGRenderStorageHand"
        "le<(HandleType)1>) const', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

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
      'QSSGRenderModelData::getModelViewProjection(QSSGRenderStorageHandle<(
      HandleType)1>) const', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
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
        "'QSSGRenderModelData::getModelViewProjection(QSSGRenderStorageHandl"
        "e<(HandleType)1>) const', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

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
  def getRenderableItem2Ds(*__, **_) -> Never:
    """
    Qt's 'const RenderableItem2DEntries
    &QSSGLayerRenderData::getRenderableItem2Ds()': gives a list of
    'QSSGRenderItem2D', whose class has no rituals of that list, so its cute
    class makes no kind of list of it.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.getRenderableItem2Ds' has no cute function "
        "yet. Qt's 'const RenderableItem2DEntries "
        "&QSSGLayerRenderData::getRenderableItem2Ds()': gives a list of "
        "'QSSGRenderItem2D', whose class has no rituals of that list, so "
        "its cute class makes no kind of list of it.")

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
  def prepareParticlesForRender(*__, **_) -> Never:
    """
    Qt's 'bool QSSGLayerRenderData::prepareParticlesForRender(const
    RenderableNodeEntries &renderableParticles, const QSSGRenderCameraData
    &cameraData, QSSGLayerRenderPreparationResultFlags &ioFlags)': names a
    list of 'QSSGRenderableNodeEntry', whose class has no rituals of that
    list, so its cute class makes no kind of list of it.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.prepareParticlesForRender' has no cute "
        "function yet. Qt's 'bool "
        "QSSGLayerRenderData::prepareParticlesForRender(const "
        "RenderableNodeEntries &renderableParticles, const "
        "QSSGRenderCameraData &cameraData, "
        "QSSGLayerRenderPreparationResultFlags &ioFlags)': names a list of "
        "'QSSGRenderableNodeEntry', whose class has no rituals of that "
        "list, so its cute class makes no kind of list of it.")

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
  def setModelMaterials(*__, **_) -> Never:
    """
    - Qt's 'void QSSGLayerRenderData::setModelMaterials(QSSGRenderablesId
      renderablesId, const QSSGRenderModel &model, const
      QList<QSSGResourceId> &materials)': names a list of the enum
      'QSSGResourceId', which no class declares, so no class has the rituals
      of its list.
    - Qt's 'void QSSGLayerRenderData::setModelMaterials(const
      QSSGRenderablesId renderablesId, const QList<QSSGResourceId>
      &materials)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QSSGLayerRenderData.setModelMaterials' has no cute function yet. "
        "Qt's 'void "
        "QSSGLayerRenderData::setModelMaterials(QSSGRenderablesId "
        "renderablesId, const QSSGRenderModel &model, const "
        "QList<QSSGResourceId> &materials)': names a list of the enum "
        "'QSSGResourceId', which no class declares, so no class has the "
        "rituals of its list. Qt's 'void "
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
