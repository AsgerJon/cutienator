//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenerenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/6.12.0/QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenerenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 68, as local:qquick3dscenerenderer.cpp:dumpRenderTimes
static bool dumpRenderTimes()
{
    static bool val = (qEnvironmentVariableIntValue("QT_QUICK3D_DUMP_RENDERTIMES") > 0);
    return val;
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 143, as local:qquick3dscenerenderer.cpp:requestFullUpdate
static void requestFullUpdate(QQuickWindow *window)
{
    if (QThread::currentThread() == QCoreApplication::instance()->thread())
        window->update();
    else
        QCoreApplication::postEvent(window, new QEvent(QEvent::Type(QQuickWindowPrivate::FullUpdateRequest)));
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

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 151, as _ZN23SGFramebufferObjectNode6renderEv
inline void SGFramebufferObjectNode::render()
{
    if (renderPending) {
        if (renderer->renderStats())
            renderer->renderStats()->startRender();

        renderPending = false;

        if (renderer->m_sgContext->rhiContext()->isValid()) {
            QRhiTexture *rhiTexture = renderer->renderToRhiTexture(window);
            bool needsNewWrapper = false;
            if (!texture() || (texture()->textureSize() != renderer->surfaceSize()
                               || texture()->rhiTexture() != rhiTexture))
            {
                needsNewWrapper = true;
            }
            if (needsNewWrapper) {
                delete texture();
                QSGPlainTexture *t = new QSGPlainTexture;
                t->setOwnsTexture(false);
                t->setHasAlphaChannel(true);
                t->setTexture(rhiTexture);
                t->setTextureSize(renderer->surfaceSize());
                setTexture(t);
            }
        }

        markDirty(QSGNode::DirtyMaterial);
        emit textureChanged();

        if (renderer->renderStats())
            renderer->renderStats()->endRender(dumpRenderTimes());

        if (renderer->m_requestedFramesCount > 0) {
            scheduleRender();
            requestFullUpdate(window);
            renderer->m_requestedFramesCount--;
        }
    }
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1577, as _ZN21QQuick3DSceneRenderer19removeNodeFromLayerEP14QSSGRenderNode
inline void QQuick3DSceneRenderer::removeNodeFromLayer(QSSGRenderNode *node)
{
    if (!m_layer)
        return;

    m_layer->removeChild(*node);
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

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 1383, as _ZN21QQuick3DSceneRenderer11renderStatsEv
inline QQuick3DRenderStats *QQuick3DSceneRenderer::renderStats()
{
    return m_renderStats;
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 118, as _ZN23SGFramebufferObjectNodeD1Ev
inline SGFramebufferObjectNode::~SGFramebufferObjectNode()
{
    delete renderer;
    delete texture();
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 124, as _ZN23SGFramebufferObjectNode14scheduleRenderEv
inline void SGFramebufferObjectNode::scheduleRender()
{
    renderPending = true;
    markDirty(DirtyMaterial);
}

//  from ../qtquick3d/src/quick3d/qquick3dscenerenderer.cpp, line 130, as _ZNK23SGFramebufferObjectNode7textureEv
inline QSGTexture *SGFramebufferObjectNode::texture() const
{
    return QSGSimpleTextureNode::texture();
}
//  -----------------------------------------------------------------------

//  SGFramebufferObjectNode::~SGFramebufferObjectNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN23SGFramebufferObjectNodeD1Ev(SGFramebufferObjectNode *self) {
  delete self;
}

//  void SGFramebufferObjectNode::scheduleRender()
extern "C" Q_DECL_EXPORT
void ritual_ZN23SGFramebufferObjectNode14scheduleRenderEv(
    SGFramebufferObjectNode *self) {
  self->scheduleRender();
}

//  QSGTexture *SGFramebufferObjectNode::texture() const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZNK23SGFramebufferObjectNode7textureEv(
    const SGFramebufferObjectNode *self) {
  return self->texture();
}

//  SGFramebufferObjectNode as the QSGSimpleTextureNode it is built on
extern "C" Q_DECL_EXPORT
QSGSimpleTextureNode *ritual_cast_SGFramebufferObjectNode_QSGSimpleTextureNode(
    SGFramebufferObjectNode *self) {
  return static_cast<QSGSimpleTextureNode *>(self);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickWindow * SGFramebufferObjectNode::window
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_23SGFramebufferObjectNode6window(
    SGFramebufferObjectNode *self) {
  return self->window;
}

//  writes the data member QQuickWindow * SGFramebufferObjectNode::window
extern "C" Q_DECL_EXPORT
void ritual_set_23SGFramebufferObjectNode6window(
    SGFramebufferObjectNode *self,
    QQuickWindow *value) {
  self->window = value;
}

//  reads the data member QQuick3DSceneRenderer *
//      SGFramebufferObjectNode::renderer
extern "C" Q_DECL_EXPORT
QQuick3DSceneRenderer *ritual_get_23SGFramebufferObjectNode8renderer(
    SGFramebufferObjectNode *self) {
  return self->renderer;
}

//  writes the data member QQuick3DSceneRenderer *
//      SGFramebufferObjectNode::renderer
extern "C" Q_DECL_EXPORT
void ritual_set_23SGFramebufferObjectNode8renderer(
    SGFramebufferObjectNode *self,
    QQuick3DSceneRenderer *value) {
  self->renderer = value;
}

//  reads the data member QQuick3DViewport *
//      SGFramebufferObjectNode::quickFbo
extern "C" Q_DECL_EXPORT
QQuick3DViewport *ritual_get_23SGFramebufferObjectNode8quickFbo(
    SGFramebufferObjectNode *self) {
  return self->quickFbo;
}

//  writes the data member QQuick3DViewport *
//      SGFramebufferObjectNode::quickFbo
extern "C" Q_DECL_EXPORT
void ritual_set_23SGFramebufferObjectNode8quickFbo(
    SGFramebufferObjectNode *self,
    QQuick3DViewport *value) {
  self->quickFbo = value;
}

//  reads the data member bool SGFramebufferObjectNode::renderPending
extern "C" Q_DECL_EXPORT
bool ritual_get_23SGFramebufferObjectNode13renderPending(
    SGFramebufferObjectNode *self) {
  return self->renderPending;
}

//  writes the data member bool SGFramebufferObjectNode::renderPending
extern "C" Q_DECL_EXPORT
void ritual_set_23SGFramebufferObjectNode13renderPending(
    SGFramebufferObjectNode *self,
    bool value) {
  self->renderPending = value;
}

//  reads the data member bool SGFramebufferObjectNode::invalidatePending
extern "C" Q_DECL_EXPORT
bool ritual_get_23SGFramebufferObjectNode17invalidatePending(
    SGFramebufferObjectNode *self) {
  return self->invalidatePending;
}

//  writes the data member bool SGFramebufferObjectNode::invalidatePending
extern "C" Q_DECL_EXPORT
void ritual_set_23SGFramebufferObjectNode17invalidatePending(
    SGFramebufferObjectNode *self,
    bool value) {
  self->invalidatePending = value;
}

//  reads the data member qreal SGFramebufferObjectNode::devicePixelRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_23SGFramebufferObjectNode16devicePixelRatio(
    SGFramebufferObjectNode *self) {
  return self->devicePixelRatio;
}

//  writes the data member qreal SGFramebufferObjectNode::devicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_23SGFramebufferObjectNode16devicePixelRatio(
    SGFramebufferObjectNode *self,
    qreal value) {
  self->devicePixelRatio = value;
}
