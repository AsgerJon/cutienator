//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenerenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dscenerenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgfrustum_p.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <optional>
#include <QtCore/QPointF>
#include <QtCore/QVarLengthArray>
#include <QtGui/QVector3D>
#include <QtCore/QList>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dlightmapbaker_p.h>
#include <QtQuick3D/private/qquick3dviewport_p.h>
#include <QtQuick3D/private/qquick3dcubemaptexture_p.h>
#include <QtQuick3D/private/qquick3dscenerenderer_p.h>
#include <QtQuick3D/private/qquick3dsceneenvironment_p.h>
#include <QtQuick3D/private/qquick3dobject_p.h>
#include <QtQuick3D/private/qquick3dnode_p.h>
#include <QtQuick3D/private/qquick3dscenemanager_p.h>
#include <QtQuick3D/private/qquick3dtexture_p.h>
#include <QtQuick3D/private/qquick3dcamera_p.h>
#include <QtQuick3D/private/qquick3dpickresult_p.h>
#include <QtQuick3D/private/qquick3dmodel_p.h>
#include <QtQuick3D/private/qquick3drenderstats_p.h>
#include <QtQuick3D/private/qquick3ddebugsettings_p.h>
#include <QtQuick3D/private/qquick3dskymaterial_p.h>
#include <QtQuick3DUtils/private/qquick3dprofiler_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendererutil_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderer_p.h>
#include <QtQuick/private/qquickwindow_p.h>
#include <QtQuick/private/qsgdefaultrendercontext_p.h>
#include <QtQuick/private/qsgtexture_p.h>
#include <QtQuick/private/qsgplaintexture_p.h>
#include <QtQuick/private/qsgrendernode_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendereffect_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhieffectsystem_p.h>
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhiquadrenderer_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#include <QtQuick3DRuntimeRender/private/qssgcputonemapper_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderroot_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderskymaterial_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderuserpass_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#include <QtQuick3DUtils/private/qssgutils_p.h>
#include <QtQuick3DUtils/private/qssgassert_p.h>
#include <QtCore/QObject>
#include <QtCore/qqueue.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/quick3d/qquick3dlightmapbaker.cpp, line 238, as _ZNK21QQuick3DLightmapBaker13BakingControl11isCancelledEv
inline bool QQuick3DLightmapBaker::BakingControl::isCancelled() const {
    return cancelFlag;
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 201, as _ZN21QQuick3DSceneRendererC1ERKSt10shared_ptrI26QSSGRenderContextInterfaceE
inline QQuick3DSceneRenderer::QQuick3DSceneRenderer(const std::shared_ptr<QSSGRenderContextInterface> &rci)
    : m_sgContext(rci)
{
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 206, as _ZN21QQuick3DSceneRendererD1Ev
inline QQuick3DSceneRenderer::~QQuick3DSceneRenderer()
{
    const auto &rhiCtx = m_sgContext->rhiContext();
    auto *rhi = rhiCtx->rhi();
    rhi->finish(); // finish active readbacks
    QSSGRhiContextStats::get(*rhiCtx).cleanupLayerInfo(m_layer);
    m_sgContext->bufferManager()->releaseResourcesForLayer(m_layer);

    if (m_layer) {
        // The scene root is created by the scene manager and released by the normal cleanup of
        // scene nodes. Since we delete the layer at a later point, detach the scene root from the
        // layer now. QSSGRenderNode::removeChild() ignores a node that is no longer a child of
        // the layer, so this is safe even if the scene manager has already cleaned up (and
        // unlinked) the scene root.
        if (m_sceneRootNode)
            removeNodeFromLayer(m_sceneRootNode);
        m_sceneRootNode = nullptr;

        // There might be nodes queued for cleanup that still reference the layer,
        // so we schedule the layer for cleanup so that it is deleted after the nodes
        // have been cleaned up.
        if (winAttacment)
            winAttacment->queueForCleanup(m_layer);
        else
            delete m_layer;
        m_layer = nullptr;
    }

    delete m_texture;

    releaseAaDependentRhiResources();
    delete m_effectSystem;
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 571, as _ZN21QQuick3DSceneRenderer10beginFrameEv
inline void QQuick3DSceneRenderer::beginFrame()
{
    m_sgContext->renderer()->beginFrame(*m_layer);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 576, as _ZN21QQuick3DSceneRenderer8endFrameEv
inline void QQuick3DSceneRenderer::endFrame()
{
    m_sgContext->renderer()->endFrame(*m_layer);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 581, as _ZN21QQuick3DSceneRenderer10rhiPrepareERK5QRectd
inline void QQuick3DSceneRenderer::rhiPrepare(const QRect &viewport, qreal displayPixelRatio)
{
    if (!m_layer)
        return;

    const auto &renderer = m_sgContext->renderer();

    renderer->setDpr(displayPixelRatio);

    renderer->setViewport(viewport);

    renderer->prepareLayerForRender(*m_layer);
    // If sync was called the assumption is that the scene is dirty regardless of what
    // the scene prep function says, we still should verify that we have a camera before
    // we call render prep and render.
    const bool renderReady = !m_layer->renderData->renderedCameras.isEmpty();
    if (renderReady) {
        renderer->rhiPrepare(*m_layer);
        m_prepared = true;
    }
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 603, as _ZN21QQuick3DSceneRenderer9rhiRenderEv
inline void QQuick3DSceneRenderer::rhiRender()
{
    if (m_prepared) {
        // There is no clearFirst flag - the rendering here does not record a
        // beginPass() so it never clears on its own.

        m_sgContext->renderer()->rhiRender(*m_layer);
    }

    m_prepared = false;
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1273, as _ZN21QQuick3DSceneRenderer27invalidateFramebufferObjectEv
inline void QQuick3DSceneRenderer::invalidateFramebufferObject()
{
    if (fboNode)
        fboNode->invalidatePending = true;
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1279, as _ZN21QQuick3DSceneRenderer22releaseCachedResourcesEv
inline void QQuick3DSceneRenderer::releaseCachedResources()
{
    if (m_layer && m_layer->renderData) {
        if (const auto &mgr = m_layer->renderData->getShadowMapManager())
            mgr->releaseCachedResources();
        if (const auto &mgr = m_layer->renderData->getReflectionMapManager())
            mgr->releaseCachedResources();
    }
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1289, as _ZN21QQuick3DSceneRenderer21getRayFromViewportPosERK7QPointF
inline std::optional<QSSGRenderRay> QQuick3DSceneRenderer::getRayFromViewportPos(const QPointF &pos)
{
    if (!m_layer || !m_layer->renderData)
        return std::nullopt;

    QMutexLocker locker(&m_layer->renderedCamerasMutex);

    if (m_layer->renderedCameras.isEmpty())
        return std::nullopt;

    QMatrix4x4 globalTransform = m_layer->renderData->getGlobalTransform(*m_layer->renderedCameras[0]);

    const QVector2D viewportSize(m_surfaceSize.width(), m_surfaceSize.height());
    const QVector2D position(float(pos.x()), float(pos.y()));
    const QRectF viewportRect(QPointF{}, QSizeF(m_surfaceSize));

    // First invert the y so we are dealing with numbers in a normal coordinate space.
    // Second, move into our layer's coordinate space
    QVector2D correctCoords(position.x(), viewportSize.y() - position.y());
    QVector2D theLocalMouse = QSSGUtils::rect::toRectRelative(viewportRect, correctCoords);
    if ((theLocalMouse.x() < 0.0f || theLocalMouse.x() >= viewportSize.x() || theLocalMouse.y() < 0.0f
         || theLocalMouse.y() >= viewportSize.y()))
        return std::nullopt;

    return m_layer->renderedCameras[0]->unproject(globalTransform, theLocalMouse, viewportRect);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1327, as _ZN21QQuick3DSceneRenderer8syncPickERK13QSSGRenderRay
inline QQuick3DSceneRenderer::PickResultList QQuick3DSceneRenderer::syncPick(const QSSGRenderRay &ray)
{
    if (!m_layer)
        return QQuick3DSceneRenderer::PickResultList();

    return QSSGRendererPrivate::syncPick(*m_sgContext,
                                         *m_layer,
                                         ray);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1337, as _ZN21QQuick3DSceneRenderer11syncPickOneERK13QSSGRenderRayP14QSSGRenderNode
inline QQuick3DSceneRenderer::PickResultList QQuick3DSceneRenderer::syncPickOne(const QSSGRenderRay &ray, QSSGRenderNode *node)
{
    if (!m_layer)
        return QQuick3DSceneRenderer::PickResultList();

    return QSSGRendererPrivate::syncPick(*m_sgContext,
                                         *m_layer,
                                         ray,
                                         node);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1348, as _ZN21QQuick3DSceneRenderer14syncPickSubsetERK13QSSGRenderRay15QVarLengthArrayIP14QSSGRenderNodeLx256EE
inline QQuick3DSceneRenderer::PickResultList QQuick3DSceneRenderer::syncPickSubset(const QSSGRenderRay &ray,
                                                                            QVarLengthArray<QSSGRenderNode *> subset)
{
    if (!m_layer)
        return QQuick3DSceneRenderer::PickResultList();

    return QSSGRendererPrivate::syncPickSubset(*m_layer,
                                               *m_sgContext->bufferManager(),
                                               ray,
                                               subset);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1360, as _ZN21QQuick3DSceneRenderer11syncPickAllERK13QSSGRenderRay
inline QQuick3DSceneRenderer::PickResultList QQuick3DSceneRenderer::syncPickAll(const QSSGRenderRay &ray)
{
    if (!m_layer)
        return QQuick3DSceneRenderer::PickResultList();

    return QSSGRendererPrivate::syncPickAll(*m_sgContext,
                                            *m_layer,
                                            ray);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1316, as _ZN21QQuick3DSceneRenderer20syncPickClosestPointERK9QVector3DfP14QSSGRenderNode
inline std::optional<QSSGRenderPickResult> QQuick3DSceneRenderer::syncPickClosestPoint(const QVector3D &center, float radiusSquared, QSSGRenderNode *node)
{
    if (!m_layer)
        return std::nullopt;

    return QSSGRendererPrivate::syncPickClosestPoint(*m_sgContext,
                                                     *m_layer,
                                                     center, radiusSquared,
                                                     node);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1370, as _ZN21QQuick3DSceneRenderer17syncPickInFrustumERK11QSSGFrustum
inline QList<const QSSGRenderNode *> QQuick3DSceneRenderer::syncPickInFrustum(const QSSGFrustum &frustum)
{
    if (!m_layer)
        return {};

    return QSSGRendererPrivate::syncPickInFrustum(*m_sgContext, *m_layer, frustum);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1378, as _ZN21QQuick3DSceneRenderer23setGlobalPickingEnabledEb
inline void QQuick3DSceneRenderer::setGlobalPickingEnabled(bool isEnabled)
{
    QSSGRendererPrivate::setGlobalPickingEnabled(*m_sgContext->renderer(), isEnabled);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1383, as _ZN21QQuick3DSceneRenderer11renderStatsEv
inline QQuick3DRenderStats *QQuick3DSceneRenderer::renderStats()
{
    return m_renderStats;
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 240, as _ZN21QQuick3DSceneRenderer30releaseAaDependentRhiResourcesEv
inline void QQuick3DSceneRenderer::releaseAaDependentRhiResources()
{
    const auto &rhiCtx = m_sgContext->rhiContext();
    if (!rhiCtx->isValid())
        return;

    delete m_textureRenderTarget;
    m_textureRenderTarget = nullptr;

    delete m_textureRenderPassDescriptor;
    m_textureRenderPassDescriptor = nullptr;

    delete m_depthStencilBuffer;
    m_depthStencilBuffer = nullptr;

    delete m_multiViewDepthStencilBuffer;
    m_multiViewDepthStencilBuffer = nullptr;

    delete m_msaaRenderBufferLegacy;
    m_msaaRenderBufferLegacy = nullptr;

    delete m_msaaRenderTexture;
    m_msaaRenderTexture = nullptr;

    delete m_msaaMultiViewRenderBuffer;
    m_msaaMultiViewRenderBuffer = nullptr;

    delete m_ssaaTexture;
    m_ssaaTexture = nullptr;

    delete m_ssaaTextureToTextureRenderTarget;
    m_ssaaTextureToTextureRenderTarget = nullptr;

    delete m_ssaaTextureToTextureRenderPassDescriptor;
    m_ssaaTextureToTextureRenderPassDescriptor = nullptr;

    delete m_temporalAATexture;
    m_temporalAATexture = nullptr;
    delete m_temporalAARenderTarget;
    m_temporalAARenderTarget = nullptr;
    delete m_temporalAARenderPassDescriptor;
    m_temporalAARenderPassDescriptor = nullptr;

    delete m_prevTempAATexture;
    m_prevTempAATexture = nullptr;
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1405, as _ZN21QQuick3DSceneRenderer15updateLayerNodeER15QSSGRenderLayerRK16QQuick3DViewportRK5QListIP21QSSGRenderGraphObjectE
inline void QQuick3DSceneRenderer::updateLayerNode(QSSGRenderLayer &layerNode,
                                            const QQuick3DViewport &view3D,
                                            const QList<QSSGRenderGraphObject *> &resourceLoaders)
{
    QQuick3DSceneEnvironment *environment = view3D.environment();
    const auto &effects = environment->effectList();

    QSSGRenderLayer::AAMode aaMode = QSSGRenderLayer::AAMode(environment->antialiasingMode());
    if (aaMode != layerNode.antialiasingMode) {
        layerNode.antialiasingMode = aaMode;
        layerNode.progAAPassIndex = 0;
        m_aaIsDirty = true;
    }
    QSSGRenderLayer::AAQuality aaQuality = QSSGRenderLayer::AAQuality(environment->antialiasingQuality());
    if (aaQuality != layerNode.antialiasingQuality) {
        layerNode.antialiasingQuality = aaQuality;
        layerNode.ssaaMultiplier = QSSGRenderLayer::ssaaMultiplierForQuality(aaQuality);
        m_aaIsDirty = true;
    }

    // NOTE: Temporal AA is disabled when MSAA is enabled.
    const bool temporalAARequested = environment->temporalAAEnabled();
    const bool wasTaaEnabled = layerNode.isTemporalAAEnabled();
    layerNode.temporalAAMode = temporalAARequested ? QSSGRenderLayer::TAAMode(environment->m_temporalAAMode + 1) // map the environment mode to the layer mode
                                                   : QSSGRenderLayer::TAAMode::Off;

    // If the state changed we need to reset the temporal AA pass index etc.
    if (wasTaaEnabled != layerNode.isTemporalAAEnabled()) {
        layerNode.tempAAPassIndex = 0;
        m_aaIsDirty = true;
        m_temporalIsDirty = true;
    }

    layerNode.temporalAAStrength = environment->temporalAAStrength();

    layerNode.specularAAEnabled = environment->specularAAEnabled();

    layerNode.background = QSSGRenderLayer::Background(environment->backgroundMode());
    layerNode.clearColor = QVector3D(float(environment->clearColor().redF()),
                                      float(environment->clearColor().greenF()),
                                      float(environment->clearColor().blueF()));

    layerNode.gridEnabled = environment->gridEnabled();
    layerNode.gridScale = environment->gridScale();
    layerNode.gridFlags = environment->gridFlags();

    layerNode.aoStrength = environment->aoStrength();
    layerNode.aoDistance = environment->aoDistance();
    layerNode.aoSoftness = environment->aoSoftness();
    layerNode.aoEnabled = environment->aoEnabled();
    layerNode.aoBias = environment->aoBias();
    layerNode.aoSamplerate = environment->aoSampleRate();
    layerNode.aoDither = environment->aoDither();

    // ### These images will not be registered anywhere
    if (environment->lightProbe()) {
        layerNode.lightProbe = environment->lightProbe()->getRenderImage();
        // FIXME: Band-aid. Need a proper solution where textureData is setting the format of the render node.
        if (auto texData = environment->lightProbe()->textureData();
            texData && texData->format() == QQuick3DTextureData::Format::RGBE8) {
            layerNode.lightProbe->m_format = QSSGRenderTextureFormat::Format::RGBE8;
        }
    } else
        layerNode.lightProbe = nullptr;
    if (view3D.environment()->skyBoxCubeMap())
        layerNode.skyBoxCubeMap = view3D.environment()->skyBoxCubeMap()->getRenderImage();
    else
        layerNode.skyBoxCubeMap = nullptr;

    layerNode.skyMaterial = nullptr;
    if (auto skyMaterial = environment->skyMaterial())
        layerNode.skyMaterial = static_cast<QSSGRenderSkyMaterial *>(QQuick3DObjectPrivate::get(skyMaterial)->spatialNode);

    layerNode.lightProbeSettings.probeExposure = environment->probeExposure();
    // Remap the probeHorizon to the expected Range
    layerNode.lightProbeSettings.probeHorizon = qMin(environment->probeHorizon() - 1.0f, -0.001f);
    layerNode.setProbeOrientation(environment->probeOrientation());

    QQuick3DViewport::updateCameraForLayer(view3D, layerNode);

    layerNode.layerFlags.setFlag(QSSGRenderLayer::LayerFlag::EnableDepthTest, environment->depthTestEnabled());
    layerNode.layerFlags.setFlag(QSSGRenderLayer::LayerFlag::EnableDepthPrePass, environment->depthPrePassEnabled());

    layerNode.tonemapMode = QQuick3DSceneRenderer::getTonemapMode(*environment);
    layerNode.skyboxBlurAmount = environment->skyboxBlurAmount();
    if (auto debugSettings = view3D.environment()->debugSettings()) {
        layerNode.debugMode = QSSGRenderLayer::MaterialDebugMode(debugSettings->materialOverride());
        layerNode.wireframeMode = debugSettings->wireframeEnabled();
        layerNode.drawDirectionalLightShadowBoxes = debugSettings->drawDirectionalLightShadowBoxes();
        layerNode.drawPointLightShadowBoxes = debugSettings->drawPointLightShadowBoxes();
        layerNode.drawShadowCastingBounds = debugSettings->drawShadowCastingBounds();
        layerNode.drawShadowReceivingBounds = debugSettings->drawShadowReceivingBounds();
        layerNode.drawCascades = debugSettings->drawCascades();
        layerNode.drawSceneCascadeIntersection = debugSettings->drawSceneCascadeIntersection();
        layerNode.disableShadowCameraUpdate = debugSettings->disableShadowCameraUpdate();
        layerNode.drawCulledObjects = debugSettings->drawCulledObjects();
    } else {
        layerNode.debugMode = QSSGRenderLayer::MaterialDebugMode::None;
        layerNode.wireframeMode = false;
    }

    if (environment->fog() && environment->fog()->isEnabled()) {
        layerNode.fog.enabled = true;
        const QQuick3DFog *fog = environment->fog();
        layerNode.fog.color = QSSGUtils::color::sRGBToLinear(fog->color()).toVector3D();
        layerNode.fog.density = fog->density();
        layerNode.fog.depthEnabled = fog->isDepthEnabled();
        layerNode.fog.depthBegin = fog->depthNear();
        layerNode.fog.depthEnd = fog->depthFar();
        layerNode.fog.depthCurve = fog->depthCurve();
        layerNode.fog.heightEnabled = fog->isHeightEnabled();
        layerNode.fog.heightMin = fog->leastIntenseY();
        layerNode.fog.heightMax = fog->mostIntenseY();
        layerNode.fog.heightCurve = fog->heightCurve();
        layerNode.fog.transmitEnabled = fog->isTransmitEnabled();
        layerNode.fog.transmitCurve = fog->transmitCurve();
    } else {
        layerNode.fog.enabled = false;
    }
    const auto method = static_cast<QSSGRenderLayer::OITMethod>(environment->oitMethod());
    layerNode.oitMethodDirty = method != layerNode.oitMethod;
    layerNode.oitMethod = method;

    // Effects need to be rendered in reverse order as described in the file.
    // NOTE: We only build up the list here, don't do anything that depends
    //       on the collected layer state yet. See sync() for that.
    layerNode.firstEffect = nullptr; // We reset the linked list
    auto rit = effects.crbegin();
    const auto rend = effects.crend();
    for (; rit != rend; ++rit) {
        QQuick3DObjectPrivate *p = QQuick3DObjectPrivate::get(*rit);
        QSSGRenderEffect *effectNode = static_cast<QSSGRenderEffect *>(p->spatialNode);
        if (effectNode) {
            if (layerNode.hasEffect(effectNode)) {
                qWarning() << "Duplicate effect found, skipping!";
            } else {
                effectNode->className = (*rit)->metaObject()->className(); //### persistent, but still icky to store a const char* returned from a function
                layerNode.addEffect(*effectNode);
            }
        }
    }

    const bool hasEffects = (layerNode.firstEffect != nullptr);

    const auto renderMode = view3D.renderMode();

    const bool progressiveAA = layerNode.isProgressiveAAEnabled();
    const bool temporalAA = layerNode.isTemporalAAEnabled();
    const bool superSamplingAA = layerNode.isSsaaEnabled();
    m_timeBasedAA = progressiveAA || temporalAA;
    m_postProcessingStack = hasEffects || m_timeBasedAA  || superSamplingAA;
    m_useFBO = renderMode == QQuick3DViewport::RenderMode::Offscreen ||
            ((renderMode == QQuick3DViewport::RenderMode::Underlay || renderMode == QQuick3DViewport::RenderMode::Overlay)
             && m_postProcessingStack);

    // Update the view count

    // NOTE: If we're rendering to an FBO, the view count is more than 1, and the View3D is not an XR view instance,
    // we need to force the view count to 1 (The only time this should be the case is when embedding View3D(s)
    // in XR with multiview enabled).
    // Also, note that embedding View3D(s) in XR with multiview enabled only works if those View3D(s) are
    // being rendered through a FBO.
    if (m_useFBO && (layerNode.viewCount > 1) && !view3D.isXrViewInstance())
        layerNode.viewCount = 1;

    // ResourceLoaders
    layerNode.resourceLoaders.clear();
    layerNode.resourceLoaders = resourceLoaders;

    layerNode.renderOverrides = QSSGRenderLayer::RenderOverridesT(view3D.renderOverrides().toInt());
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1668, as _ZN21QQuick3DSceneRenderer14addNodeToLayerEP14QSSGRenderNode
inline void QQuick3DSceneRenderer::addNodeToLayer(QSSGRenderNode *node)
{
    if (!m_layer)
        return;

    m_layer->addChild(*node);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1577, as _ZN21QQuick3DSceneRenderer19removeNodeFromLayerEP14QSSGRenderNode
inline void QQuick3DSceneRenderer::removeNodeFromLayer(QSSGRenderNode *node)
{
    if (!m_layer)
        return;

    m_layer->removeChild(*node);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1585, as _ZN21QQuick3DSceneRenderer24maybeSetupLightmapBakingEP16QQuick3DViewport
inline void QQuick3DSceneRenderer::maybeSetupLightmapBaking(QQuick3DViewport *view3D)
{
    if (m_layer->renderData && m_layer->renderData->lightmapBaker)
        return;

    // Check if we have interactive bake requested or if we are coming in here the second
    // time from cmd line request (needs to wait a frame before starting to bake).
    bool bakeRequested = false;
    bool denoiseRequested = false;
    bool fromCmd = false;
    QQuick3DLightmapBaker *lightmapBaker = view3D->maybeLightmapBaker();
    if (lightmapBaker && (lightmapBaker->m_bakingRequested || lightmapBaker->m_denoisingRequested)) {
        bakeRequested = std::exchange(lightmapBaker->m_bakingRequested, false);
        denoiseRequested = std::exchange(lightmapBaker->m_denoisingRequested, false);
    } else {
        bakeRequested = m_lightmapBakingFromCmdRequested;
        denoiseRequested = m_lightmapDenoisingFromCmdRequested;
        fromCmd = bakeRequested;
    }

    // Start the bake (we should have a valid layer render data at this point).
    if (bakeRequested || denoiseRequested) {
        QSSGLightmapBaker::Context ctx;
        ctx.settings.bakeRequested = bakeRequested;
        ctx.settings.denoiseRequested = denoiseRequested;
        ctx.settings.quitWhenFinished = fromCmd;

        // We want the frontend callback in the case that a QQuick3DLightmapBaker is present
        if (lightmapBaker) {
            QQuick3DLightmapBaker::Callback qq3dCallback = lightmapBaker->m_callback;
            QQuick3DLightmapBaker::BakingControl *qq3dBakingControl = lightmapBaker->m_bakingControl;
            QSSGLightmapper::Callback callback =
                [qq3dCallback,
                 qq3dBakingControl](const QVariantMap &payload,
                                    QSSGLightmapper::BakingControl *qssgBakingControl) {
                    qq3dCallback(payload, qq3dBakingControl);

                    if (qq3dBakingControl->isCancelled() && !qssgBakingControl->cancelled)
                        qssgBakingControl->cancelled = true;
                };
            ctx.callbacks.lightmapBakingOutput = callback;
        }

        // Both the QQuick3DLightmapBaker and cmd / env variant needs this
        ctx.callbacks.triggerNewFrame = [view3D](bool releaseResources) {
            if (releaseResources) {
                QMetaObject::invokeMethod(view3D->window(),
                                            &QQuickWindow::releaseResources,
                                            Qt::QueuedConnection);
            }
            QMetaObject::invokeMethod(view3D, &QQuick3DViewport::update, Qt::QueuedConnection);
        };
        ctx.callbacks.setCurrentlyBaking = [this](bool value) {
            m_sgContext->bufferManager()->setCurrentlyLightmapBaking(value);
        };

        ctx.env.rhiCtx = m_sgContext->rhiContext().get();
        ctx.env.renderer = m_sgContext->renderer().get();
        ctx.env.lmOptions = lmOptions;
        m_layer->renderData->initializeLightmapBaking(ctx);

    } else {
        // Check cmd line and env flags for request
        static bool flagsChecked = false;
        if (flagsChecked)
            return;
        flagsChecked = true;

        auto isLightmapFlagSet = [](const QString &flag, const char *envVar) {
            return QCoreApplication::arguments().contains(flag)
            || qEnvironmentVariableIntValue(envVar);
        };

        m_lightmapBakingFromCmdRequested = isLightmapFlagSet(QStringLiteral("--bake-lightmaps"), "QT_QUICK3D_BAKE_LIGHTMAPS");
        m_lightmapDenoisingFromCmdRequested = isLightmapFlagSet(QStringLiteral("--denoise-lightmaps"), "QT_QUICK3D_DENOISE_LIGHTMAPS");

        if (m_lightmapBakingFromCmdRequested || m_lightmapDenoisingFromCmdRequested) {
            // Delay one frame so the render data is initialized
            QMetaObject::invokeMethod(view3D, &QQuick3DViewport::update, Qt::QueuedConnection);
        }
    }
}
//  -----------------------------------------------------------------------

//  QQuick3DSceneRenderer::QQuick3DSceneRenderer(const
//      std::shared_ptr<QSSGRenderContextInterface> &rci)
extern "C" Q_DECL_EXPORT
QQuick3DSceneRenderer *ritual_ZN21QQuick3DSceneRendererC1ERKSt10shared_ptrI26QSSGRenderContextInterfaceE(
    const std::shared_ptr<QSSGRenderContextInterface> *rci) {
  return new QQuick3DSceneRenderer(*rci);
}

//  QQuick3DSceneRenderer::~QQuick3DSceneRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRendererD1Ev(QQuick3DSceneRenderer *self) {
  delete self;
}

//  QSSGRenderLayer::TonemapMode QQuick3DSceneRenderer::getTonemapMode(const
//      QQuick3DSceneEnvironment &environment)
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::TonemapMode ritual_ZN21QQuick3DSceneRenderer14getTonemapModeERK24QQuick3DSceneEnvironment(
    const QQuick3DSceneEnvironment *environment) {
  return QQuick3DSceneRenderer::getTonemapMode(*environment);
}

//  void QQuick3DSceneRenderer::beginFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer10beginFrameEv(
    QQuick3DSceneRenderer *self) {
  self->beginFrame();
}

//  void QQuick3DSceneRenderer::endFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer8endFrameEv(
    QQuick3DSceneRenderer *self) {
  self->endFrame();
}

//  void QQuick3DSceneRenderer::rhiPrepare(const QRect &viewport, qreal
//      displayPixelRatio)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer10rhiPrepareERK5QRectd(
    QQuick3DSceneRenderer *self,
    const QRect *viewport,
    qreal displayPixelRatio) {
  self->rhiPrepare(*viewport, displayPixelRatio);
}

//  void QQuick3DSceneRenderer::rhiRender()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer9rhiRenderEv(
    QQuick3DSceneRenderer *self) {
  self->rhiRender();
}

//  void QQuick3DSceneRenderer::invalidateFramebufferObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer27invalidateFramebufferObjectEv(
    QQuick3DSceneRenderer *self) {
  self->invalidateFramebufferObject();
}

//  QSize QQuick3DSceneRenderer::surfaceSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK21QQuick3DSceneRenderer11surfaceSizeEv(
    const QQuick3DSceneRenderer *self) {
  return new QSize(self->surfaceSize());
}

//  void QQuick3DSceneRenderer::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer22releaseCachedResourcesEv(
    QQuick3DSceneRenderer *self) {
  self->releaseCachedResources();
}

//  std::optional<QSSGRenderRay>
//      QQuick3DSceneRenderer::getRayFromViewportPos(const QPointF &pos)
extern "C" Q_DECL_EXPORT
QSSGRenderRay *ritual_ZN21QQuick3DSceneRenderer21getRayFromViewportPosERK7QPointF(
    QQuick3DSceneRenderer *self,
    const QPointF *pos) {
  return [](std::optional<QSSGRenderRay> given) -> QSSGRenderRay * {
    return given ? new QSSGRenderRay(std::move(*given)) : nullptr;
  }(
      self->getRayFromViewportPos(
          *pos));
}

//  PickResultList QQuick3DSceneRenderer::syncPick(const QSSGRenderRay &ray)
extern "C" Q_DECL_EXPORT
QQuick3DSceneRenderer::PickResultList *ritual_ZN21QQuick3DSceneRenderer8syncPickERK13QSSGRenderRay(
    QQuick3DSceneRenderer *self,
    const QSSGRenderRay *ray) {
  return new QQuick3DSceneRenderer::PickResultList(self->syncPick(*ray));
}

//  PickResultList QQuick3DSceneRenderer::syncPickOne(const QSSGRenderRay
//      &ray, QSSGRenderNode *node)
extern "C" Q_DECL_EXPORT
QQuick3DSceneRenderer::PickResultList *ritual_ZN21QQuick3DSceneRenderer11syncPickOneERK13QSSGRenderRayP14QSSGRenderNode(
    QQuick3DSceneRenderer *self,
    const QSSGRenderRay *ray,
    QSSGRenderNode *node) {
  return new QQuick3DSceneRenderer::PickResultList(
      self->syncPickOne(
          *ray,
          node));
}

//  PickResultList QQuick3DSceneRenderer::syncPickSubset(const QSSGRenderRay
//      &ray, QVarLengthArray<QSSGRenderNode *> subset)
extern "C" Q_DECL_EXPORT
QQuick3DSceneRenderer::PickResultList *ritual_ZN21QQuick3DSceneRenderer14syncPickSubsetERK13QSSGRenderRay15QVarLengthArrayIP14QSSGRenderNodeLx256EE(
    QQuick3DSceneRenderer *self,
    const QSSGRenderRay *ray,
    const QVarLengthArray<QSSGRenderNode *> *subset) {
  return new QQuick3DSceneRenderer::PickResultList(
      self->syncPickSubset(
          *ray,
          *subset));
}

//  PickResultList QQuick3DSceneRenderer::syncPickAll(const QSSGRenderRay
//      &ray)
extern "C" Q_DECL_EXPORT
QQuick3DSceneRenderer::PickResultList *ritual_ZN21QQuick3DSceneRenderer11syncPickAllERK13QSSGRenderRay(
    QQuick3DSceneRenderer *self,
    const QSSGRenderRay *ray) {
  return new QQuick3DSceneRenderer::PickResultList(self->syncPickAll(*ray));
}

//  std::optional<QSSGRenderPickResult>
//      QQuick3DSceneRenderer::syncPickClosestPoint(const QVector3D &center,
//      float radiusSquared, QSSGRenderNode *node)
extern "C" Q_DECL_EXPORT
QSSGRenderPickResult *ritual_ZN21QQuick3DSceneRenderer20syncPickClosestPointERK9QVector3DfP14QSSGRenderNode(
    QQuick3DSceneRenderer *self,
    const QVector3D *center,
    float radiusSquared,
    QSSGRenderNode *node) {
  return [](std::optional<QSSGRenderPickResult> given) -> QSSGRenderPickResult * {
    return given ? new QSSGRenderPickResult(std::move(*given)) : nullptr;
  }(
      self->syncPickClosestPoint(
          *center,
          radiusSquared,
          node));
}

//  QList<const QSSGRenderNode *>
//      QQuick3DSceneRenderer::syncPickInFrustum(const QSSGFrustum &frustum)
extern "C" Q_DECL_EXPORT
QList<const QSSGRenderNode *> *ritual_ZN21QQuick3DSceneRenderer17syncPickInFrustumERK11QSSGFrustum(
    QQuick3DSceneRenderer *self,
    const QSSGFrustum *frustum) {
  return new QList<const QSSGRenderNode *>(
      self->syncPickInFrustum(
          *frustum));
}

//  void QQuick3DSceneRenderer::setGlobalPickingEnabled(bool isEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer23setGlobalPickingEnabledEb(
    QQuick3DSceneRenderer *self,
    bool isEnabled) {
  self->setGlobalPickingEnabled(isEnabled);
}

//  QQuick3DRenderStats *QQuick3DSceneRenderer::renderStats()
extern "C" Q_DECL_EXPORT
QQuick3DRenderStats *ritual_ZN21QQuick3DSceneRenderer11renderStatsEv(
    QQuick3DSceneRenderer *self) {
  return self->renderStats();
}

//  void QQuick3DSceneRenderer::releaseAaDependentRhiResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer30releaseAaDependentRhiResourcesEv(
    QQuick3DSceneRenderer *self) {
  self->releaseAaDependentRhiResources();
}

//  void QQuick3DSceneRenderer::updateLayerNode(QSSGRenderLayer &layerNode,
//      const QQuick3DViewport &view3D, const QList<QSSGRenderGraphObject *>
//      &resourceLoaders)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer15updateLayerNodeER15QSSGRenderLayerRK16QQuick3DViewportRK5QListIP21QSSGRenderGraphObjectE(
    QQuick3DSceneRenderer *self,
    QSSGRenderLayer *layerNode,
    const QQuick3DViewport *view3D,
    const QList<QSSGRenderGraphObject *> *resourceLoaders) {
  self->updateLayerNode(*layerNode, *view3D, *resourceLoaders);
}

//  void QQuick3DSceneRenderer::addNodeToLayer(QSSGRenderNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer14addNodeToLayerEP14QSSGRenderNode(
    QQuick3DSceneRenderer *self,
    QSSGRenderNode *node) {
  self->addNodeToLayer(node);
}

//  void QQuick3DSceneRenderer::removeNodeFromLayer(QSSGRenderNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer19removeNodeFromLayerEP14QSSGRenderNode(
    QQuick3DSceneRenderer *self,
    QSSGRenderNode *node) {
  self->removeNodeFromLayer(node);
}

//  void QQuick3DSceneRenderer::maybeSetupLightmapBaking(QQuick3DViewport
//      *view3D)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DSceneRenderer24maybeSetupLightmapBakingEP16QQuick3DViewport(
    QQuick3DSceneRenderer *self,
    QQuick3DViewport *view3D) {
  self->maybeSetupLightmapBaking(view3D);
}

//  a std::optional<QSSGRenderRay> a ritual of QQuick3DSceneRenderer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DSceneRenderer__std_optional_QSSGRenderRay(
    std::optional<QSSGRenderRay> *self) {
  delete self;
}

//  a QQuick3DSceneRenderer::PickResultList a ritual of QQuick3DSceneRenderer
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DSceneRenderer__QQuick3DSceneRenderer_PickResultList(
    QQuick3DSceneRenderer::PickResultList *self) {
  delete self;
}

//  a std::optional<QSSGRenderPickResult> a ritual of QQuick3DSceneRenderer
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DSceneRenderer__std_optional_QSSGRenderPickResult(
    std::optional<QSSGRenderPickResult> *self) {
  delete self;
}

//  a QList<const QSSGRenderNode *> a ritual of QQuick3DSceneRenderer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DSceneRenderer__QList_const_QSSGRenderNode(
    QList<const QSSGRenderNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>
#include <QtQuick3DRuntimeRender/ssg/qssglightmapper.h>

//  QQuick3DSceneRenderer::QQuick3DSceneRenderer(const QQuick3DSceneRenderer
//      &other)
extern "C" Q_DECL_EXPORT
QQuick3DSceneRenderer *ritual_ZN21QQuick3DSceneRendererC1ERKS_(
    const QQuick3DSceneRenderer *other) {
  return new QQuick3DSceneRenderer(*other);
}

//  reads the data member QSSGRenderLayer * QQuick3DSceneRenderer::m_layer
extern "C" Q_DECL_EXPORT
QSSGRenderLayer *ritual_get_21QQuick3DSceneRenderer7m_layer(
    QQuick3DSceneRenderer *self) {
  return self->m_layer;
}

//  writes the data member QSSGRenderLayer * QQuick3DSceneRenderer::m_layer
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer7m_layer(
    QQuick3DSceneRenderer *self,
    QSSGRenderLayer *value) {
  self->m_layer = value;
}

//  reads the data member QSize QQuick3DSceneRenderer::m_surfaceSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_21QQuick3DSceneRenderer13m_surfaceSize(
    QQuick3DSceneRenderer *self) {
  return &self->m_surfaceSize;
}

//  writes the data member QSize QQuick3DSceneRenderer::m_surfaceSize
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer13m_surfaceSize(
    QQuick3DSceneRenderer *self,
    const QSize *value) {
  self->m_surfaceSize = *value;
}

//  reads the data member SGFramebufferObjectNode *
//      QQuick3DSceneRenderer::fboNode
extern "C" Q_DECL_EXPORT
SGFramebufferObjectNode *ritual_get_21QQuick3DSceneRenderer7fboNode(
    QQuick3DSceneRenderer *self) {
  return self->fboNode;
}

//  writes the data member SGFramebufferObjectNode *
//      QQuick3DSceneRenderer::fboNode
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer7fboNode(
    QQuick3DSceneRenderer *self,
    SGFramebufferObjectNode *value) {
  self->fboNode = value;
}

//  reads the data member bool QQuick3DSceneRenderer::m_aaIsDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DSceneRenderer11m_aaIsDirty(
    QQuick3DSceneRenderer *self) {
  return self->m_aaIsDirty;
}

//  writes the data member bool QQuick3DSceneRenderer::m_aaIsDirty
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer11m_aaIsDirty(
    QQuick3DSceneRenderer *self,
    bool value) {
  self->m_aaIsDirty = value;
}

//  reads the data member bool QQuick3DSceneRenderer::m_temporalIsDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DSceneRenderer17m_temporalIsDirty(
    QQuick3DSceneRenderer *self) {
  return self->m_temporalIsDirty;
}

//  writes the data member bool QQuick3DSceneRenderer::m_temporalIsDirty
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer17m_temporalIsDirty(
    QQuick3DSceneRenderer *self,
    bool value) {
  self->m_temporalIsDirty = value;
}

//  reads the data member bool QQuick3DSceneRenderer::m_timeBasedAA
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DSceneRenderer13m_timeBasedAA(
    QQuick3DSceneRenderer *self) {
  return self->m_timeBasedAA;
}

//  writes the data member bool QQuick3DSceneRenderer::m_timeBasedAA
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer13m_timeBasedAA(
    QQuick3DSceneRenderer *self,
    bool value) {
  self->m_timeBasedAA = value;
}

//  reads the data member QRhiTexture * QQuick3DSceneRenderer::m_texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_21QQuick3DSceneRenderer9m_texture(
    QQuick3DSceneRenderer *self) {
  return self->m_texture;
}

//  writes the data member QRhiTexture * QQuick3DSceneRenderer::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer9m_texture(
    QQuick3DSceneRenderer *self,
    QRhiTexture *value) {
  self->m_texture = value;
}

//  reads the data member QRhiTextureRenderTarget *
//      QQuick3DSceneRenderer::m_textureRenderTarget
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_get_21QQuick3DSceneRenderer21m_textureRenderTarget(
    QQuick3DSceneRenderer *self) {
  return self->m_textureRenderTarget;
}

//  writes the data member QRhiTextureRenderTarget *
//      QQuick3DSceneRenderer::m_textureRenderTarget
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer21m_textureRenderTarget(
    QQuick3DSceneRenderer *self,
    QRhiTextureRenderTarget *value) {
  self->m_textureRenderTarget = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QQuick3DSceneRenderer::m_textureRenderPassDescriptor
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_21QQuick3DSceneRenderer29m_textureRenderPassDescriptor(
    QQuick3DSceneRenderer *self) {
  return self->m_textureRenderPassDescriptor;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QQuick3DSceneRenderer::m_textureRenderPassDescriptor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer29m_textureRenderPassDescriptor(
    QQuick3DSceneRenderer *self,
    QRhiRenderPassDescriptor *value) {
  self->m_textureRenderPassDescriptor = value;
}

//  reads the data member QRhiTextureRenderTarget *
//      QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderTarget
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_get_21QQuick3DSceneRenderer34m_ssaaTextureToTextureRenderTarget(
    QQuick3DSceneRenderer *self) {
  return self->m_ssaaTextureToTextureRenderTarget;
}

//  writes the data member QRhiTextureRenderTarget *
//      QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderTarget
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer34m_ssaaTextureToTextureRenderTarget(
    QQuick3DSceneRenderer *self,
    QRhiTextureRenderTarget *value) {
  self->m_ssaaTextureToTextureRenderTarget = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderPassDescriptor
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_21QQuick3DSceneRenderer42m_ssaaTextureToTextureRenderPassDescriptor(
    QQuick3DSceneRenderer *self) {
  return self->m_ssaaTextureToTextureRenderPassDescriptor;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderPassDescriptor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer42m_ssaaTextureToTextureRenderPassDescriptor(
    QQuick3DSceneRenderer *self,
    QRhiRenderPassDescriptor *value) {
  self->m_ssaaTextureToTextureRenderPassDescriptor = value;
}

//  reads the data member QRhiRenderBuffer *
//      QQuick3DSceneRenderer::m_msaaRenderBufferLegacy
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_21QQuick3DSceneRenderer24m_msaaRenderBufferLegacy(
    QQuick3DSceneRenderer *self) {
  return self->m_msaaRenderBufferLegacy;
}

//  writes the data member QRhiRenderBuffer *
//      QQuick3DSceneRenderer::m_msaaRenderBufferLegacy
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer24m_msaaRenderBufferLegacy(
    QQuick3DSceneRenderer *self,
    QRhiRenderBuffer *value) {
  self->m_msaaRenderBufferLegacy = value;
}

//  reads the data member QRhiTexture *
//      QQuick3DSceneRenderer::m_msaaRenderTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_21QQuick3DSceneRenderer19m_msaaRenderTexture(
    QQuick3DSceneRenderer *self) {
  return self->m_msaaRenderTexture;
}

//  writes the data member QRhiTexture *
//      QQuick3DSceneRenderer::m_msaaRenderTexture
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer19m_msaaRenderTexture(
    QQuick3DSceneRenderer *self,
    QRhiTexture *value) {
  self->m_msaaRenderTexture = value;
}

//  reads the data member QRhiTexture *
//      QQuick3DSceneRenderer::m_msaaMultiViewRenderBuffer
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_21QQuick3DSceneRenderer27m_msaaMultiViewRenderBuffer(
    QQuick3DSceneRenderer *self) {
  return self->m_msaaMultiViewRenderBuffer;
}

//  writes the data member QRhiTexture *
//      QQuick3DSceneRenderer::m_msaaMultiViewRenderBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer27m_msaaMultiViewRenderBuffer(
    QQuick3DSceneRenderer *self,
    QRhiTexture *value) {
  self->m_msaaMultiViewRenderBuffer = value;
}

//  reads the data member QRhiTexture * QQuick3DSceneRenderer::m_ssaaTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_21QQuick3DSceneRenderer13m_ssaaTexture(
    QQuick3DSceneRenderer *self) {
  return self->m_ssaaTexture;
}

//  writes the data member QRhiTexture * QQuick3DSceneRenderer::m_ssaaTexture
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer13m_ssaaTexture(
    QQuick3DSceneRenderer *self,
    QRhiTexture *value) {
  self->m_ssaaTexture = value;
}

//  reads the data member QRhiTexture *
//      QQuick3DSceneRenderer::m_temporalAATexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_21QQuick3DSceneRenderer19m_temporalAATexture(
    QQuick3DSceneRenderer *self) {
  return self->m_temporalAATexture;
}

//  writes the data member QRhiTexture *
//      QQuick3DSceneRenderer::m_temporalAATexture
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer19m_temporalAATexture(
    QQuick3DSceneRenderer *self,
    QRhiTexture *value) {
  self->m_temporalAATexture = value;
}

//  reads the data member QRhiTexture *
//      QQuick3DSceneRenderer::m_prevTempAATexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_21QQuick3DSceneRenderer19m_prevTempAATexture(
    QQuick3DSceneRenderer *self) {
  return self->m_prevTempAATexture;
}

//  writes the data member QRhiTexture *
//      QQuick3DSceneRenderer::m_prevTempAATexture
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer19m_prevTempAATexture(
    QQuick3DSceneRenderer *self,
    QRhiTexture *value) {
  self->m_prevTempAATexture = value;
}

//  reads the data member QRhiTextureRenderTarget *
//      QQuick3DSceneRenderer::m_temporalAARenderTarget
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_get_21QQuick3DSceneRenderer24m_temporalAARenderTarget(
    QQuick3DSceneRenderer *self) {
  return self->m_temporalAARenderTarget;
}

//  writes the data member QRhiTextureRenderTarget *
//      QQuick3DSceneRenderer::m_temporalAARenderTarget
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer24m_temporalAARenderTarget(
    QQuick3DSceneRenderer *self,
    QRhiTextureRenderTarget *value) {
  self->m_temporalAARenderTarget = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QQuick3DSceneRenderer::m_temporalAARenderPassDescriptor
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_21QQuick3DSceneRenderer32m_temporalAARenderPassDescriptor(
    QQuick3DSceneRenderer *self) {
  return self->m_temporalAARenderPassDescriptor;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QQuick3DSceneRenderer::m_temporalAARenderPassDescriptor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer32m_temporalAARenderPassDescriptor(
    QQuick3DSceneRenderer *self,
    QRhiRenderPassDescriptor *value) {
  self->m_temporalAARenderPassDescriptor = value;
}

//  reads the data member QRhiRenderBuffer *
//      QQuick3DSceneRenderer::m_depthStencilBuffer
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_21QQuick3DSceneRenderer20m_depthStencilBuffer(
    QQuick3DSceneRenderer *self) {
  return self->m_depthStencilBuffer;
}

//  writes the data member QRhiRenderBuffer *
//      QQuick3DSceneRenderer::m_depthStencilBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer20m_depthStencilBuffer(
    QQuick3DSceneRenderer *self,
    QRhiRenderBuffer *value) {
  self->m_depthStencilBuffer = value;
}

//  reads the data member QRhiTexture *
//      QQuick3DSceneRenderer::m_multiViewDepthStencilBuffer
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_21QQuick3DSceneRenderer29m_multiViewDepthStencilBuffer(
    QQuick3DSceneRenderer *self) {
  return self->m_multiViewDepthStencilBuffer;
}

//  writes the data member QRhiTexture *
//      QQuick3DSceneRenderer::m_multiViewDepthStencilBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer29m_multiViewDepthStencilBuffer(
    QQuick3DSceneRenderer *self,
    QRhiTexture *value) {
  self->m_multiViewDepthStencilBuffer = value;
}

//  reads the data member bool QQuick3DSceneRenderer::m_textureNeedsFlip
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DSceneRenderer18m_textureNeedsFlip(
    QQuick3DSceneRenderer *self) {
  return self->m_textureNeedsFlip;
}

//  writes the data member bool QQuick3DSceneRenderer::m_textureNeedsFlip
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer18m_textureNeedsFlip(
    QQuick3DSceneRenderer *self,
    bool value) {
  self->m_textureNeedsFlip = value;
}

//  reads the data member QSSGRenderLayer::Background
//      QQuick3DSceneRenderer::m_backgroundMode
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::Background ritual_get_21QQuick3DSceneRenderer16m_backgroundMode(
    QQuick3DSceneRenderer *self) {
  return self->m_backgroundMode;
}

//  writes the data member QSSGRenderLayer::Background
//      QQuick3DSceneRenderer::m_backgroundMode
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer16m_backgroundMode(
    QQuick3DSceneRenderer *self,
    QSSGRenderLayer::Background value) {
  self->m_backgroundMode = value;
}

//  reads the data member QColor QQuick3DSceneRenderer::m_userBackgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QQuick3DSceneRenderer21m_userBackgroundColor(
    QQuick3DSceneRenderer *self) {
  return &self->m_userBackgroundColor;
}

//  writes the data member QColor
//      QQuick3DSceneRenderer::m_userBackgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer21m_userBackgroundColor(
    QQuick3DSceneRenderer *self,
    const QColor *value) {
  self->m_userBackgroundColor = *value;
}

//  reads the data member QColor
//      QQuick3DSceneRenderer::m_linearBackgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QQuick3DSceneRenderer23m_linearBackgroundColor(
    QQuick3DSceneRenderer *self) {
  return &self->m_linearBackgroundColor;
}

//  writes the data member QColor
//      QQuick3DSceneRenderer::m_linearBackgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer23m_linearBackgroundColor(
    QQuick3DSceneRenderer *self,
    const QColor *value) {
  self->m_linearBackgroundColor = *value;
}

//  reads the data member QColor
//      QQuick3DSceneRenderer::m_tonemappedBackgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QQuick3DSceneRenderer27m_tonemappedBackgroundColor(
    QQuick3DSceneRenderer *self) {
  return &self->m_tonemappedBackgroundColor;
}

//  writes the data member QColor
//      QQuick3DSceneRenderer::m_tonemappedBackgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer27m_tonemappedBackgroundColor(
    QQuick3DSceneRenderer *self,
    const QColor *value) {
  self->m_tonemappedBackgroundColor = *value;
}

//  reads the data member int QQuick3DSceneRenderer::m_samples
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuick3DSceneRenderer9m_samples(
    QQuick3DSceneRenderer *self) {
  return self->m_samples;
}

//  writes the data member int QQuick3DSceneRenderer::m_samples
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer9m_samples(
    QQuick3DSceneRenderer *self,
    int value) {
  self->m_samples = value;
}

//  reads the data member QSSGRhiEffectSystem *
//      QQuick3DSceneRenderer::m_effectSystem
extern "C" Q_DECL_EXPORT
QSSGRhiEffectSystem *ritual_get_21QQuick3DSceneRenderer14m_effectSystem(
    QQuick3DSceneRenderer *self) {
  return self->m_effectSystem;
}

//  writes the data member QSSGRhiEffectSystem *
//      QQuick3DSceneRenderer::m_effectSystem
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer14m_effectSystem(
    QQuick3DSceneRenderer *self,
    QSSGRhiEffectSystem *value) {
  self->m_effectSystem = value;
}

//  reads the data member QSSGRenderNode *
//      QQuick3DSceneRenderer::m_sceneRootNode
extern "C" Q_DECL_EXPORT
QSSGRenderNode *ritual_get_21QQuick3DSceneRenderer15m_sceneRootNode(
    QQuick3DSceneRenderer *self) {
  return self->m_sceneRootNode;
}

//  writes the data member QSSGRenderNode *
//      QQuick3DSceneRenderer::m_sceneRootNode
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer15m_sceneRootNode(
    QQuick3DSceneRenderer *self,
    QSSGRenderNode *value) {
  self->m_sceneRootNode = value;
}

//  reads the data member QSSGRenderNode *
//      QQuick3DSceneRenderer::m_importSceneRootNode
extern "C" Q_DECL_EXPORT
QSSGRenderNode *ritual_get_21QQuick3DSceneRenderer21m_importSceneRootNode(
    QQuick3DSceneRenderer *self) {
  return self->m_importSceneRootNode;
}

//  writes the data member QSSGRenderNode *
//      QQuick3DSceneRenderer::m_importSceneRootNode
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer21m_importSceneRootNode(
    QQuick3DSceneRenderer *self,
    QSSGRenderNode *value) {
  self->m_importSceneRootNode = value;
}

//  reads the data member bool QQuick3DSceneRenderer::m_prepared
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DSceneRenderer10m_prepared(
    QQuick3DSceneRenderer *self) {
  return self->m_prepared;
}

//  writes the data member bool QQuick3DSceneRenderer::m_prepared
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer10m_prepared(
    QQuick3DSceneRenderer *self,
    bool value) {
  self->m_prepared = value;
}

//  reads the data member QSSGLightmapperOptions
//      QQuick3DSceneRenderer::lmOptions
extern "C" Q_DECL_EXPORT
QSSGLightmapperOptions *ritual_get_21QQuick3DSceneRenderer9lmOptions(
    QQuick3DSceneRenderer *self) {
  return &self->lmOptions;
}

//  writes the data member QSSGLightmapperOptions
//      QQuick3DSceneRenderer::lmOptions
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer9lmOptions(
    QQuick3DSceneRenderer *self,
    const QSSGLightmapperOptions *value) {
  self->lmOptions = *value;
}

//  reads the data member bool
//      QQuick3DSceneRenderer::m_lightmapBakingFromCmdRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DSceneRenderer32m_lightmapBakingFromCmdRequested(
    QQuick3DSceneRenderer *self) {
  return self->m_lightmapBakingFromCmdRequested;
}

//  writes the data member bool
//      QQuick3DSceneRenderer::m_lightmapBakingFromCmdRequested
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer32m_lightmapBakingFromCmdRequested(
    QQuick3DSceneRenderer *self,
    bool value) {
  self->m_lightmapBakingFromCmdRequested = value;
}

//  reads the data member bool
//      QQuick3DSceneRenderer::m_lightmapDenoisingFromCmdRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DSceneRenderer35m_lightmapDenoisingFromCmdRequested(
    QQuick3DSceneRenderer *self) {
  return self->m_lightmapDenoisingFromCmdRequested;
}

//  writes the data member bool
//      QQuick3DSceneRenderer::m_lightmapDenoisingFromCmdRequested
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer35m_lightmapDenoisingFromCmdRequested(
    QQuick3DSceneRenderer *self,
    bool value) {
  self->m_lightmapDenoisingFromCmdRequested = value;
}

//  reads the data member int QQuick3DSceneRenderer::m_requestedFramesCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuick3DSceneRenderer22m_requestedFramesCount(
    QQuick3DSceneRenderer *self) {
  return self->m_requestedFramesCount;
}

//  writes the data member int QQuick3DSceneRenderer::m_requestedFramesCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer22m_requestedFramesCount(
    QQuick3DSceneRenderer *self,
    int value) {
  self->m_requestedFramesCount = value;
}

//  reads the data member bool QQuick3DSceneRenderer::m_postProcessingStack
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DSceneRenderer21m_postProcessingStack(
    QQuick3DSceneRenderer *self) {
  return self->m_postProcessingStack;
}

//  writes the data member bool QQuick3DSceneRenderer::m_postProcessingStack
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer21m_postProcessingStack(
    QQuick3DSceneRenderer *self,
    bool value) {
  self->m_postProcessingStack = value;
}

//  reads the data member bool QQuick3DSceneRenderer::m_useFBO
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DSceneRenderer8m_useFBO(
    QQuick3DSceneRenderer *self) {
  return self->m_useFBO;
}

//  writes the data member bool QQuick3DSceneRenderer::m_useFBO
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer8m_useFBO(
    QQuick3DSceneRenderer *self,
    bool value) {
  self->m_useFBO = value;
}

//  reads the data member int QQuick3DSceneRenderer::profilingId
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuick3DSceneRenderer11profilingId(
    QQuick3DSceneRenderer *self) {
  return self->profilingId;
}

//  writes the data member int QQuick3DSceneRenderer::profilingId
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer11profilingId(
    QQuick3DSceneRenderer *self,
    int value) {
  self->profilingId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3D/private/qquick3dscenemanager_p.h>
#include <QtQuick3D/private/qquick3drenderstats_p.h>

//  reads the data member std::shared_ptr<QSSGRenderContextInterface>
//      QQuick3DSceneRenderer::m_sgContext
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderContextInterface> *ritual_get_21QQuick3DSceneRenderer11m_sgContext(
    QQuick3DSceneRenderer *self) {
  return new std::shared_ptr<QSSGRenderContextInterface>(self->m_sgContext);
}

//  writes the data member std::shared_ptr<QSSGRenderContextInterface>
//      QQuick3DSceneRenderer::m_sgContext
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer11m_sgContext(
    QQuick3DSceneRenderer *self,
    const std::shared_ptr<QSSGRenderContextInterface> *value) {
  self->m_sgContext = value ? *value : std::shared_ptr<QSSGRenderContextInterface>();
}

//  reads the data member QPointer<QQuick3DWindowAttachment>
//      QQuick3DSceneRenderer::winAttacment
extern "C" Q_DECL_EXPORT
QQuick3DWindowAttachment *ritual_get_21QQuick3DSceneRenderer12winAttacment(
    QQuick3DSceneRenderer *self) {
  return (self->winAttacment).data();
}

//  writes the data member QPointer<QQuick3DWindowAttachment>
//      QQuick3DSceneRenderer::winAttacment
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer12winAttacment(
    QQuick3DSceneRenderer *self,
    QQuick3DWindowAttachment *value) {
  self->winAttacment = QPointer<QQuick3DWindowAttachment>(value);
}

//  reads the data member QPointer<QQuick3DRenderStats>
//      QQuick3DSceneRenderer::m_renderStats
extern "C" Q_DECL_EXPORT
QQuick3DRenderStats *ritual_get_21QQuick3DSceneRenderer13m_renderStats(
    QQuick3DSceneRenderer *self) {
  return (self->m_renderStats).data();
}

//  writes the data member QPointer<QQuick3DRenderStats>
//      QQuick3DSceneRenderer::m_renderStats
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DSceneRenderer13m_renderStats(
    QQuick3DSceneRenderer *self,
    QQuick3DRenderStats *value) {
  self->m_renderStats = QPointer<QQuick3DRenderStats>(value);
}

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRenderContextInterface *ritual_get_QQuick3DSceneRenderer__ssp_QSSGRenderContextInterface(
    std::shared_ptr<QSSGRenderContextInterface> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderContextInterface> *ritual_share_QQuick3DSceneRenderer__ssp_QSSGRenderContextInterface(
    QSSGRenderContextInterface *self) {
  return new std::shared_ptr<QSSGRenderContextInterface>(self);
}

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DSceneRenderer__ssp_QSSGRenderContextInterface(
    std::shared_ptr<QSSGRenderContextInterface> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DSceneRenderer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DSceneRenderer() {
  return new QMetaType(QMetaType::fromType<QQuick3DSceneRenderer>());
}
