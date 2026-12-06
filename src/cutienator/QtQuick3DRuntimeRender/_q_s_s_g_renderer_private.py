"""
QSSGRendererPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRendererPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from ..QtGui import QVector3D
  from ..QtQuick import QSGRenderContext
  from . import QSSGBufferManager, QSSGLayerRenderData, QSSGProgramGenerator
  from . import QSSGRenderContextInterface, QSSGRenderLayer, QSSGRenderNode
  from . import QSSGRenderPickResult, QSSGRenderer, QSSGRhiShaderPipeline
  from . import QSSGShaderCache, QSSGShaderDefaultMaterialKeyProperties
  from . import QSSGShaderFeatures, QSSGShaderLibraryManager
  from . import QSSGSubsetRenderable, QSSGUserShaderAugmentation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QSGRenderContext = WAIT['QSGRenderContext']
  QSSGBufferManager = WAIT['QSSGBufferManager']
  QSSGProgramGenerator = WAIT['QSSGProgramGenerator']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderLayer = WAIT['QSSGRenderLayer']
  QSSGRenderNode = WAIT['QSSGRenderNode']
  QSSGRenderer = WAIT['QSSGRenderer']
  QSSGShaderCache = WAIT['QSSGShaderCache']
  QSSGShaderDefaultMaterialKeyProperties = WAIT['QSSGShaderDefaultMaterialKeyProperties']
  QSSGShaderFeatures = WAIT['QSSGShaderFeatures']
  QSSGShaderLibraryManager = WAIT['QSSGShaderLibraryManager']
  QSSGSubsetRenderable = WAIT['QSSGSubsetRenderable']
  QSSGUserShaderAugmentation = WAIT['QSSGUserShaderAugmentation']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRendererPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRendererPrivate: a plain Python object standing
  in front of one C++ QSSGRendererPrivate.

  C++ hands a QSSGRendererPrivate around as a copy, so every C++
  QSSGRendererPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRendererPrivate that has a ritual and that
  Python can call so far, 11 names in all: 'generateRhiShaderPipelineImpl',
  'generateRhiShaderPipeline', 'getShaderPipelineForDefaultMaterial',
  'closestPointOnSubsetRenderable', 'syncPickClosestPoint',
  'isGlobalPickingEnabled', 'setGlobalPickingEnabled',
  'setRenderContextInterface', 'setSgRenderContext', 'getCurrentRenderData',
  'getSgRenderContext'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QSSGRendererPrivate::getLayerHitObjectList(const
    QSSGRenderLayer &layer, QSSGBufferManager &bufferManager, const
    QSSGRenderRay &ray, bool inPickEverything, PickResultList
    &outIntersectionResult)': names 'QSSGRendererPrivate::PickResultList',
    which has no cute class yet.
  - Qt's 'void QSSGRendererPrivate::intersectRayWithSubsetRenderable(const
    QSSGRenderLayer &layer, QSSGBufferManager &bufferManager, const
    QSSGRenderRay &inRay, const QSSGRenderNode &node, PickResultList
    &outIntersectionResultList)': names
    'QSSGRendererPrivate::PickResultList', which has no cute class yet.
  - Qt's 'void QSSGRendererPrivate::intersectRayWithItem2D(const
    QSSGRenderLayer &layer, const QSSGRenderRay &inRay, const
    QSSGRenderItem2D &item2D, PickResultList &outIntersectionResultList)':
    names 'QSSGRendererPrivate::PickResultList', which has no cute class yet.
  - Qt's 'PickResultList QSSGRendererPrivate::syncPickAll(const
    QSSGRenderContextInterface &ctx, const QSSGRenderLayer &layer, const
    QSSGRenderRay &ray)': gives a type Python has no way to take yet.
  - Qt's 'PickResultList QSSGRendererPrivate::syncPick(const
    QSSGRenderContextInterface &ctx, const QSSGRenderLayer &layer, const
    QSSGRenderRay &ray, QSSGRenderNode *target)': gives a type Python has no
    way to take yet.
  - Qt's 'PickResultList QSSGRendererPrivate::syncPickSubset(const
    QSSGRenderLayer &layer, QSSGBufferManager &bufferManager, const
    QSSGRenderRay &ray, QVarLengthArray<QSSGRenderNode *> subset)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QList<const QSSGRenderNode *>
    QSSGRendererPrivate::syncPickInFrustum(const QSSGRenderContextInterface
    &ctx, const QSSGRenderLayer &layer, const QSSGFrustum &frustum)': gives a
    type Python has no way to take yet.
  - Qt's 'QSSGRendererPrivate::~QSSGRendererPrivate()': the destructor:
    Python removes its C++ QSSGRendererPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGRendererPrivate is created at the first use, not by
    'QSSGRendererPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRendererPrivate back gives a copy the ritual made
    for Python, in a new cute QSSGRendererPrivate.
  - Each name of Qt's QSSGRendererPrivate that has no cute function yet,
    'getLayerHitObjectList', 'intersectRayWithItem2D',
    'intersectRayWithSubsetRenderable', 'syncPick', 'syncPickAll',
    'syncPickInFrustum', 'syncPickSubset', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(
      QSSGSubsetRenderable, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGProgramGenerator, QSSGShaderDefaultMaterialKeyProperties,
      QSSGShaderFeatures, QSSGUserShaderAugmentation, QByteArray,
  )
  def generateRhiShaderPipelineImpl(
      renderable: QSSGSubsetRenderable,
      shaderLibraryManager: QSSGShaderLibraryManager,
      shaderCache: QSSGShaderCache,
      shaderProgramGenerator: QSSGProgramGenerator,
      shaderKeyProperties: QSSGShaderDefaultMaterialKeyProperties,
      featureSet: QSSGShaderFeatures,
      shaderAugmentation: QSSGUserShaderAugmentation,
      shaderString: QByteArray,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGRendererPrivate::generateRhiShaderPipelineImpl(QSSGSubsetRenderable
    &renderable, QSSGShaderLibraryManager &shaderLibraryManager,
    QSSGShaderCache &shaderCache, QSSGProgramGenerator
    &shaderProgramGenerator, const QSSGShaderDefaultMaterialKeyProperties
    &shaderKeyProperties, const QSSGShaderFeatures &featureSet, const
    QSSGUserShaderAugmentation &shaderAugmentation, QByteArray
    &shaderString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html

    Parameters
    ----------

    renderable : QSSGSubsetRenderable
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    shaderLibraryManager : QSSGShaderLibraryManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    shaderCache : QSSGShaderCache
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    shaderProgramGenerator : QSSGProgramGenerator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    shaderKeyProperties : QSSGShaderDefaultMaterialKeyProperties
      Passed on as a value: Qt reads the C++
      QSSGShaderDefaultMaterialKeyProperties, which stays Python's own.

    featureSet : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    shaderAugmentation : QSSGUserShaderAugmentation
      Passed on as a value: Qt reads the C++ QSSGUserShaderAugmentation,
      which stays Python's own.

    shaderString : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGRendererPrivate::generateRhiShaderPipelineImpl(
    #      QSSGSubsetRenderable &renderable, QSSGShaderLibraryManager
    #      &shaderLibraryManager, QSSGShaderCache &shaderCache,
    #      QSSGProgramGenerator &shaderProgramGenerator, const
    #      QSSGShaderDefaultMaterialKeyProperties &shaderKeyProperties, const
    #      QSSGShaderFeatures &featureSet, const QSSGUserShaderAugmentation
    #      &shaderAugmentation, QByteArray &shaderString)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRendererPrivate29generateRhiShaderPipelineImplER20Q'
        'SSGSubsetRenderableR24QSSGShaderLibraryManagerR15QSSGShaderCacheR2'
        '0QSSGProgramGeneratorRK38QSSGShaderDefaultMaterialKeyPropertiesRK1'
        '8QSSGShaderFeaturesRK26QSSGUserShaderAugmentationR10QByteArray',
        CuteMixin._addressOf(renderable),
        CuteMixin._addressOf(shaderLibraryManager),
        CuteMixin._addressOf(shaderCache),
        CuteMixin._addressOf(shaderProgramGenerator),
        CuteMixin._valueOf(shaderKeyProperties),
        CuteMixin._valueOf(featureSet),
        CuteMixin._valueOf(shaderAugmentation),
        CuteMixin._addressOf(shaderString),
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRendererPrivate__ssp_QSSGRhiShaderPipeline')

  @staticmethod
  @overload(
      QSSGRenderer, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGUserShaderAugmentation,
  )
  def generateRhiShaderPipeline(
      renderer: QSSGRenderer,
      inRenderable: QSSGSubsetRenderable,
      inFeatureSet: QSSGShaderFeatures,
      shaderAugmentation: QSSGUserShaderAugmentation,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGRendererPrivate::generateRhiShaderPipeline(QSSGRenderer &renderer,
    QSSGSubsetRenderable &inRenderable, const QSSGShaderFeatures
    &inFeatureSet, const QSSGUserShaderAugmentation &shaderAugmentation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html#generateRhiShaderPipeline

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inRenderable : QSSGSubsetRenderable
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inFeatureSet : QSSGShaderFeatures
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
    #      QSSGRendererPrivate::generateRhiShaderPipeline(QSSGRenderer
    #      &renderer, QSSGSubsetRenderable &inRenderable, const
    #      QSSGShaderFeatures &inFeatureSet, const QSSGUserShaderAugmentation
    #      &shaderAugmentation)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRendererPrivate25generateRhiShaderPipelineER12QSSGR'
        'endererR20QSSGSubsetRenderableRK18QSSGShaderFeaturesRK26QSSGUserSh'
        'aderAugmentation',
        CuteMixin._addressOf(renderer), CuteMixin._addressOf(inRenderable),
        CuteMixin._valueOf(inFeatureSet),
        CuteMixin._valueOf(shaderAugmentation),
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRendererPrivate__ssp_QSSGRhiShaderPipeline')

  @staticmethod
  @overload(
      QSSGRenderer, QSSGSubsetRenderable, QSSGShaderFeatures,
      QSSGUserShaderAugmentation,
  )
  def getShaderPipelineForDefaultMaterial(
      renderer: QSSGRenderer,
      inRenderable: QSSGSubsetRenderable,
      inFeatureSet: QSSGShaderFeatures,
      shaderAugmentation: QSSGUserShaderAugmentation,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGRendererPrivate::getShaderPipelineForDefaultMaterial(QSSGRenderer
    &renderer, QSSGSubsetRenderable &inRenderable, const QSSGShaderFeatures
    &inFeatureSet, const QSSGUserShaderAugmentation &shaderAugmentation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inRenderable : QSSGSubsetRenderable
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inFeatureSet : QSSGShaderFeatures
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
    #      QSSGRendererPrivate::getShaderPipelineForDefaultMaterial(
    #      QSSGRenderer &renderer, QSSGSubsetRenderable &inRenderable, const
    #      QSSGShaderFeatures &inFeatureSet, const QSSGUserShaderAugmentation
    #      &shaderAugmentation)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRendererPrivate35getShaderPipelineForDefaultMateria'
        'lER12QSSGRendererR20QSSGSubsetRenderableRK18QSSGShaderFeaturesRK26'
        'QSSGUserShaderAugmentation',
        CuteMixin._addressOf(renderer), CuteMixin._addressOf(inRenderable),
        CuteMixin._valueOf(inFeatureSet),
        CuteMixin._valueOf(shaderAugmentation),
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRendererPrivate__ssp_QSSGRhiShaderPipeline')

  @staticmethod
  @overload(
      QSSGRenderLayer, QSSGBufferManager, QVector3D, float, QSSGRenderNode,
  )
  def closestPointOnSubsetRenderable(
      layer: QSSGRenderLayer,
      bufferManager: QSSGBufferManager,
      center: QVector3D,
      radiusSquared: float,
      node: QSSGRenderNode,
  ) -> Optional[QSSGRenderPickResult]:
    """
    Calls Qt's 'std::optional<QSSGRenderPickResult>
    QSSGRendererPrivate::closestPointOnSubsetRenderable(const QSSGRenderLayer
    &layer, QSSGBufferManager &bufferManager, const QVector3D &center, float
    radiusSquared, const QSSGRenderNode &node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html

    Parameters
    ----------

    layer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    bufferManager : QSSGBufferManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    center : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    radiusSquared : float
      Passed on as it is.

    node : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGRenderPickResult]
      A new cute QSSGRenderPickResult around the copy Qt gave back. Python
      owns it. None where Qt gave back none.
    """
    #  std::optional<QSSGRenderPickResult>
    #      QSSGRendererPrivate::closestPointOnSubsetRenderable(const
    #      QSSGRenderLayer &layer, QSSGBufferManager &bufferManager, const
    #      QVector3D &center, float radiusSquared, const QSSGRenderNode
    #      &node)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRendererPrivate30closestPointOnSubsetRenderableERK1'
        '5QSSGRenderLayerR17QSSGBufferManagerRK9QVector3DfRK14QSSGRenderNod'
        'e',
        CuteMixin._addressOf(layer), CuteMixin._addressOf(bufferManager),
        CuteMixin._valueOf(center), radiusSquared,
        CuteMixin._addressOf(node),
    )
    if address is None:
      return None
    from . import QSSGRenderPickResult
    return QSSGRenderPickResult._cuteOwning(address)

  @staticmethod
  @overload(QSSGRenderContextInterface, QSSGRenderLayer, QVector3D, float)
  @overload(
      QSSGRenderContextInterface, QSSGRenderLayer, QVector3D, float,
      QSSGRenderNode,
  )
  @overload(
      QSSGRenderContextInterface, QSSGRenderLayer, QVector3D, float,
      NoneType,
  )
  def syncPickClosestPoint(
      ctx: QSSGRenderContextInterface,
      layer: QSSGRenderLayer,
      center: QVector3D,
      radiusSquared: float,
      target: Optional[QSSGRenderNode] = None,
  ) -> Optional[QSSGRenderPickResult]:
    """
    Calls Qt's 'std::optional<QSSGRenderPickResult>
    QSSGRendererPrivate::syncPickClosestPoint(const
    QSSGRenderContextInterface &ctx, const QSSGRenderLayer &layer, const
    QVector3D &center, const float radiusSquared, QSSGRenderNode *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html#syncPickClosestPoint

    Parameters
    ----------

    ctx : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    layer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    center : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    radiusSquared : float
      Passed on as it is.

    target : Optional[QSSGRenderNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QSSGRenderPickResult]
      A new cute QSSGRenderPickResult around the copy Qt gave back. Python
      owns it. None where Qt gave back none.
    """
    #  std::optional<QSSGRenderPickResult>
    #      QSSGRendererPrivate::syncPickClosestPoint(const
    #      QSSGRenderContextInterface &ctx, const QSSGRenderLayer &layer,
    #      const QVector3D &center, const float radiusSquared, QSSGRenderNode
    #      *target)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRendererPrivate20syncPickClosestPointERK26QSSGRende'
        'rContextInterfaceRK15QSSGRenderLayerRK9QVector3DfP14QSSGRenderNode',
        CuteMixin._addressOf(ctx), CuteMixin._addressOf(layer),
        CuteMixin._valueOf(center), radiusSquared,
        CuteMixin._addressOf(target),
    )
    if address is None:
      return None
    from . import QSSGRenderPickResult
    return QSSGRenderPickResult._cuteOwning(address)

  @staticmethod
  @overload(QSSGRenderer)
  def isGlobalPickingEnabled(renderer: QSSGRenderer) -> bool:
    """
    Calls Qt's 'bool QSSGRendererPrivate::isGlobalPickingEnabled(const
    QSSGRenderer &renderer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html#isGlobalPickingEnabled

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSSGRendererPrivate::isGlobalPickingEnabled(const QSSGRenderer
    #      &renderer)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRendererPrivate22isGlobalPickingEnabledERK12QSSGRen'
        'derer',
        CuteMixin._addressOf(renderer),
    )

  @staticmethod
  @overload(QSSGRenderer, bool)
  def setGlobalPickingEnabled(
      renderer: QSSGRenderer,
      isEnabled: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGRendererPrivate::setGlobalPickingEnabled(QSSGRenderer &renderer, bool
    isEnabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html#setGlobalPickingEnabled

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    isEnabled : bool
      Passed on as it is.
    """
    #  void QSSGRendererPrivate::setGlobalPickingEnabled(QSSGRenderer
    #      &renderer, bool isEnabled)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRendererPrivate23setGlobalPickingEnabledER12QSSGRen'
        'dererb',
        CuteMixin._addressOf(renderer), isEnabled,
    )

  @staticmethod
  @overload(QSSGRenderer, QSSGRenderContextInterface)
  @overload(QSSGRenderer, NoneType)
  def setRenderContextInterface(
      renderer: QSSGRenderer,
      ctx: Optional[QSSGRenderContextInterface],
  ) -> None:
    """
    Calls Qt's 'void
    QSSGRendererPrivate::setRenderContextInterface(QSSGRenderer &renderer,
    QSSGRenderContextInterface *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html#setRenderContextInterface

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    ctx : Optional[QSSGRenderContextInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRendererPrivate::setRenderContextInterface(QSSGRenderer
    #      &renderer, QSSGRenderContextInterface *ctx)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRendererPrivate25setRenderContextInterfaceER12QSSGR'
        'endererP26QSSGRenderContextInterface',
        CuteMixin._addressOf(renderer), CuteMixin._addressOf(ctx),
    )

  @staticmethod
  @overload(QSSGRenderer, QSGRenderContext)
  @overload(QSSGRenderer, NoneType)
  def setSgRenderContext(
      renderer: QSSGRenderer,
      sgRenderCtx: Optional[QSGRenderContext],
  ) -> None:
    """
    Calls Qt's 'void QSSGRendererPrivate::setSgRenderContext(QSSGRenderer
    &renderer, QSGRenderContext *sgRenderCtx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html#setSgRenderContext

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    sgRenderCtx : Optional[QSGRenderContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRendererPrivate::setSgRenderContext(QSSGRenderer &renderer,
    #      QSGRenderContext *sgRenderCtx)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRendererPrivate18setSgRenderContextER12QSSGRenderer'
        'P16QSGRenderContext',
        CuteMixin._addressOf(renderer), CuteMixin._addressOf(sgRenderCtx),
    )

  @staticmethod
  @overload(QSSGRenderer)
  def getCurrentRenderData(
      renderer: QSSGRenderer,
  ) -> Optional[QSSGLayerRenderData]:
    """
    Calls Qt's 'QSSGLayerRenderData
    *QSSGRendererPrivate::getCurrentRenderData(const QSSGRenderer
    &renderer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html#getCurrentRenderData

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
    #  QSSGLayerRenderData *QSSGRendererPrivate::getCurrentRenderData(const
    #      QSSGRenderer &renderer)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRendererPrivate20getCurrentRenderDataERK12QSSGRende'
        'rer',
        CuteMixin._addressOf(renderer),
    )
    from . import QSSGLayerRenderData
    return QSSGLayerRenderData._cuteAt(address)

  @staticmethod
  @overload(QSSGRenderer)
  def getSgRenderContext(
      renderer: QSSGRenderer,
  ) -> Optional[QSGRenderContext]:
    """
    Calls Qt's 'QSGRenderContext
    *QSSGRendererPrivate::getSgRenderContext(const QSSGRenderer &renderer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html#getSgRenderContext

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSGRenderContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGRenderContext *QSSGRendererPrivate::getSgRenderContext(const
    #      QSSGRenderer &renderer)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRendererPrivate18getSgRenderContextERK12QSSGRendere'
        'r',
        CuteMixin._addressOf(renderer),
    )
    from ..QtQuick import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRendererPrivate'

  #  Qt's '~QSSGRendererPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRendererPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSSGRendererPrivateD1Ev'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRendererPrivate:
    """
    Gives a new QSSGRendererPrivate made by Qt's copy constructor: a C++
    QSSGRendererPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRendererPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSSGRendererPrivate:
    """As '__copy__': C++ copies a QSSGRendererPrivate whole."""
    return QSSGRendererPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRendererPrivate::QSSGRendererPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html#QSSGRendererPrivate
    """
    #  QSSGRendererPrivate::QSSGRendererPrivate()
    self._noteCreation(QSSGRendererPrivate, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGRendererPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRendererPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRendererPrivate::QSSGRendererPrivate(const QSSGRendererPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendererprivate.html#QSSGRendererPrivate

    Parameters
    ----------

    other : QSSGRendererPrivate
      Passed on as a value: Qt reads the C++ QSSGRendererPrivate, which stays
      Python's own.
    """
    #  QSSGRendererPrivate::QSSGRendererPrivate(const QSSGRendererPrivate
    #      &other)
    self._noteCreation(QSSGRendererPrivate, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGRendererPrivateC1ERKS_',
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

  @staticmethod
  def getLayerHitObjectList(*__, **_) -> Never:
    """
    Qt's 'void QSSGRendererPrivate::getLayerHitObjectList(const
    QSSGRenderLayer &layer, QSSGBufferManager &bufferManager, const
    QSSGRenderRay &ray, bool inPickEverything, PickResultList
    &outIntersectionResult)': names 'QSSGRendererPrivate::PickResultList',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRendererPrivate.getLayerHitObjectList' has no cute function "
        "yet. Qt's 'void QSSGRendererPrivate::getLayerHitObjectList(const "
        "QSSGRenderLayer &layer, QSSGBufferManager &bufferManager, const "
        "QSSGRenderRay &ray, bool inPickEverything, PickResultList "
        "&outIntersectionResult)': names "
        "'QSSGRendererPrivate::PickResultList', which has no cute class yet."
    )

  @staticmethod
  def intersectRayWithItem2D(*__, **_) -> Never:
    """
    Qt's 'void QSSGRendererPrivate::intersectRayWithItem2D(const
    QSSGRenderLayer &layer, const QSSGRenderRay &inRay, const
    QSSGRenderItem2D &item2D, PickResultList &outIntersectionResultList)':
    names 'QSSGRendererPrivate::PickResultList', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRendererPrivate.intersectRayWithItem2D' has no cute function "
        "yet. Qt's 'void QSSGRendererPrivate::intersectRayWithItem2D(const "
        "QSSGRenderLayer &layer, const QSSGRenderRay &inRay, const "
        "QSSGRenderItem2D &item2D, PickResultList "
        "&outIntersectionResultList)': names "
        "'QSSGRendererPrivate::PickResultList', which has no cute class yet."
    )

  @staticmethod
  def intersectRayWithSubsetRenderable(*__, **_) -> Never:
    """
    Qt's 'void QSSGRendererPrivate::intersectRayWithSubsetRenderable(const
    QSSGRenderLayer &layer, QSSGBufferManager &bufferManager, const
    QSSGRenderRay &inRay, const QSSGRenderNode &node, PickResultList
    &outIntersectionResultList)': names
    'QSSGRendererPrivate::PickResultList', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRendererPrivate.intersectRayWithSubsetRenderable' has no cute "
        "function yet. Qt's 'void "
        "QSSGRendererPrivate::intersectRayWithSubsetRenderable(const "
        "QSSGRenderLayer &layer, QSSGBufferManager &bufferManager, const "
        "QSSGRenderRay &inRay, const QSSGRenderNode &node, PickResultList "
        "&outIntersectionResultList)': names "
        "'QSSGRendererPrivate::PickResultList', which has no cute class yet."
    )

  @staticmethod
  def syncPick(*__, **_) -> Never:
    """
    Qt's 'PickResultList QSSGRendererPrivate::syncPick(const
    QSSGRenderContextInterface &ctx, const QSSGRenderLayer &layer, const
    QSSGRenderRay &ray, QSSGRenderNode *target)': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QSSGRendererPrivate.syncPick' has no cute function yet. Qt's "
        "'PickResultList QSSGRendererPrivate::syncPick(const "
        "QSSGRenderContextInterface &ctx, const QSSGRenderLayer &layer, "
        "const QSSGRenderRay &ray, QSSGRenderNode *target)': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def syncPickAll(*__, **_) -> Never:
    """
    Qt's 'PickResultList QSSGRendererPrivate::syncPickAll(const
    QSSGRenderContextInterface &ctx, const QSSGRenderLayer &layer, const
    QSSGRenderRay &ray)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGRendererPrivate.syncPickAll' has no cute function yet. Qt's "
        "'PickResultList QSSGRendererPrivate::syncPickAll(const "
        "QSSGRenderContextInterface &ctx, const QSSGRenderLayer &layer, "
        "const QSSGRenderRay &ray)': gives a type Python has no way to take "
        "yet.")

  @staticmethod
  def syncPickInFrustum(*__, **_) -> Never:
    """
    Qt's 'QList<const QSSGRenderNode *>
    QSSGRendererPrivate::syncPickInFrustum(const QSSGRenderContextInterface
    &ctx, const QSSGRenderLayer &layer, const QSSGFrustum &frustum)': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGRendererPrivate.syncPickInFrustum' has no cute function yet. "
        "Qt's 'QList<const QSSGRenderNode *> "
        "QSSGRendererPrivate::syncPickInFrustum(const "
        "QSSGRenderContextInterface &ctx, const QSSGRenderLayer &layer, "
        "const QSSGFrustum &frustum)': gives a type Python has no way to "
        "take yet.")

  @staticmethod
  def syncPickSubset(*__, **_) -> Never:
    """
    Qt's 'PickResultList QSSGRendererPrivate::syncPickSubset(const
    QSSGRenderLayer &layer, QSSGBufferManager &bufferManager, const
    QSSGRenderRay &ray, QVarLengthArray<QSSGRenderNode *> subset)': takes a
    type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QSSGRendererPrivate.syncPickSubset' has no cute function yet. "
        "Qt's 'PickResultList QSSGRendererPrivate::syncPickSubset(const "
        "QSSGRenderLayer &layer, QSSGBufferManager &bufferManager, const "
        "QSSGRenderRay &ray, QVarLengthArray<QSSGRenderNode *> subset)': "
        "takes a type Python has no way to hand over yet.")
