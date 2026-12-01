//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuickScene3D/6.12.0/Qt3DQuickScene3D/private/scene3drenderer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <Qt3DQuickScene3D/Qt3DQuickScene3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene3D/6.12.0/Qt3DQuickScene3D/private/scene3drenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene3D/private/scene3drenderer_p.h>
#include <Qt3DCore/qaspectengine.h>
#include <Qt3DRender/qrenderaspect.h>
#include <QtCore/qthread.h>
#include <QtGui/qopenglcontext.h>
#include <qopenglframebufferobject.h>
#include <QtQuick/qquickwindow.h>
#include <QtGui/rhi/qrhi.h>
#include <Qt3DRender/private/qrenderaspect_p.h>
#include <Qt3DRender/private/abstractrenderer_p.h>
#include <Qt3DCore/private/qaspectengine_p.h>
#include <Qt3DCore/private/qaspectmanager_p.h>
#include <Qt3DCore/private/qchangearbiter_p.h>
#include <Qt3DCore/private/qservicelocator_p.h>
#include <Qt3DQuickScene3D/private/scene3ditem_p.h>
#include <Qt3DQuickScene3D/private/scene3dlogging_p.h>
#include <Qt3DQuickScene3D/private/scene3dsgnode_p.h>
#include <QtQuick/private/qquickwindow_p.h>
#include <Qt3DQuickScene3D/private/scene3dsgnode_p.h>
#include <QtCore/qthread.h>
#include <Qt3DQuickScene3D/private/scene3dlogging_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 391, as _ZN10Qt3DRender15Scene3DRenderer11RHIRenderer10initializeEPS0_PNS_6Render16AbstractRendererE
namespace Qt3DRender {
inline void Scene3DRenderer::RHIRenderer::initialize(Scene3DRenderer *scene3DRenderer,
                                              Qt3DRender::Render::AbstractRenderer *renderer)
{
    QQuickWindow *window = scene3DRenderer->m_window;
    Q_ASSERT(window);
    Q_ASSERT(renderer->api() == API::RHI);

    // Retrieve RHI context
    QSGRendererInterface *rif = window->rendererInterface();
    const bool isRhi = QSGRendererInterface::isApiRhiBased(rif->graphicsApi());
    Q_ASSERT(isRhi);
    if (isRhi) {
        m_rhi = static_cast<QRhi *>(rif->getResource(window, QSGRendererInterface::RhiResource));
        if (!m_rhi)
            qFatal("No QRhi from QQuickWindow, this cannot happen");
        m_renderer = renderer;
        m_renderer->setRenderDriver(Qt3DRender::Render::AbstractRenderer::Scene3D);
        m_renderer->setRHIContext(m_rhi);
        m_renderer->initialize();
    }
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 510, as _ZN10Qt3DRender15Scene3DRenderer11RHIRenderer15beforeRenderingEPS0_
namespace Qt3DRender {
inline void Scene3DRenderer::RHIRenderer::beforeRendering(Scene3DRenderer *scene3DRenderer)
{
    // This is fired before QtQuick starts its RenderPass but after a RHI Command Buffer
    // has been created and after the RHI Frame has begun

    // This means the swap chain has been set up and that we only need to record commands

    // On the Qt3D side this also means we shouldn't be calling m_rhi->beginFrame/endFrame
    // and we should only be rendering using the provided swap chain

    // Therefore, if a QRenderSurfaceSelector is used in the FrameGraph to render to another surface,
    // this will not be supported with Scene3D/RHI


    QMutexLocker l(&scene3DRenderer->m_windowMutex);
    // Lock to ensure the window doesn't change while we are rendering
    if (!scene3DRenderer->m_window || !scene3DRenderer->m_shouldRender)
        return;
    // Reset flag for next frame
    scene3DRenderer->m_shouldRender = false;

    // TO DO: We need to check what we do about 3DViews and Composition Mode as those are not
    // directly applicable with RHI

    // Retrieve Command Buffer used by QtQuick
    QRhiCommandBuffer *cb = nullptr;
    QSGRendererInterface *rif = scene3DRenderer->m_window ->rendererInterface();
    QRhiSwapChain *swapchain = static_cast<QRhiSwapChain *>(rif->getResource(scene3DRenderer->m_window, QSGRendererInterface::RhiSwapchainResource));
    if (swapchain) {
        cb = swapchain->currentFrameCommandBuffer();
    } else {
        cb = static_cast<QRhiCommandBuffer *>(rif->getResource(scene3DRenderer->m_window, QSGRendererInterface::RhiRedirectCommandBuffer));
    }

    Q_ASSERT(cb);
    // Tell Qt3D renderer to use provided command buffer
    m_renderer->setRHICommandBuffer(cb);
    m_renderer->render(false);

    // Only show the node once Qt3D has rendered to it
    // Avoids showing garbage on the first frame
    if (scene3DRenderer->m_node)
        scene3DRenderer->m_node->show();
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 555, as _ZN10Qt3DRender15Scene3DRenderer11RHIRenderer25beforeRenderPassRecordingEPS0_
namespace Qt3DRender {
inline void Scene3DRenderer::RHIRenderer::beforeRenderPassRecording(Scene3DRenderer *scene3DRenderer)
{
    Q_UNUSED(scene3DRenderer);
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 560, as _ZN10Qt3DRender15Scene3DRenderer11RHIRenderer8shutdownEPS0_
namespace Qt3DRender {
inline void Scene3DRenderer::RHIRenderer::shutdown(Scene3DRenderer *scene3DRenderer)
{
    if (scene3DRenderer->m_renderAspect)
        m_renderer->shutdown();

    releaseRHIResources();
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 568, as _ZNK10Qt3DRender15Scene3DRenderer11RHIRenderer5isYUpEv
namespace Qt3DRender {
inline bool Scene3DRenderer::RHIRenderer::isYUp() const
{
    return m_rhi->isYUpInFramebuffer();
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3dsgnode.cpp, line 59, as _ZN10Qt3DRender13Scene3DSGNode4showEv
namespace Qt3DRender {
inline void Scene3DSGNode::show()
{
    m_material.show();
    m_opaqueMaterial.show();
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 573, as _ZN10Qt3DRender15Scene3DRenderer11RHIRenderer19releaseRHIResourcesEv
namespace Qt3DRender {
inline void Scene3DRenderer::RHIRenderer::releaseRHIResources()
{
    delete m_rhiRenderTarget;
    m_rhiRenderTarget = nullptr;

    delete m_rhiTexture;
    m_rhiTexture = nullptr;

    delete m_rhiDepthRenderBuffer;
    m_rhiDepthRenderBuffer = nullptr;

    delete m_rhiMSAARenderBuffer;
    m_rhiMSAARenderBuffer = nullptr;

    delete m_rhiColorRenderBuffer;
    m_rhiColorRenderBuffer = nullptr;

    delete m_rhiRenderTargetPassDescriptor;
    m_rhiRenderTargetPassDescriptor = nullptr;
}
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  void Qt3DRender::Scene3DRenderer::RHIRenderer::initialize(Scene3DRenderer
//      *scene3DRenderer, Qt3DRender::Render::AbstractRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer10initializeEPS0_PNS_6Render16AbstractRendererE(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer,
    Qt3DRender::Render::AbstractRenderer *renderer) {
  self->initialize(scene3DRenderer, renderer);
}

//  void Qt3DRender::Scene3DRenderer::RHIRenderer::beforeSynchronize(Scene3DR
//      enderer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer17beforeSynchronizeEPS0_(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->beforeSynchronize(scene3DRenderer);
}

//  void
//      Qt3DRender::Scene3DRenderer::RHIRenderer::beforeRendering(Scene3DRend
//      erer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer15beforeRenderingEPS0_(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->beforeRendering(scene3DRenderer);
}

//  void Qt3DRender::Scene3DRenderer::RHIRenderer::beforeRenderPassRecording(
//      Scene3DRenderer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer25beforeRenderPassRecordingEPS0_(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->beforeRenderPassRecording(scene3DRenderer);
}

//  void Qt3DRender::Scene3DRenderer::RHIRenderer::shutdown(Scene3DRenderer
//      *sceneRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer8shutdownEPS0_(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    Qt3DRender::Scene3DRenderer *sceneRenderer) {
  self->shutdown(sceneRenderer);
}

//  bool Qt3DRender::Scene3DRenderer::RHIRenderer::isYUp() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender15Scene3DRenderer11RHIRenderer5isYUpEv(
    const Qt3DRender::Scene3DRenderer::RHIRenderer *self) {
  return self->isYUp();
}

//  void Qt3DRender::Scene3DRenderer::RHIRenderer::releaseRHIResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer19releaseRHIResourcesEv(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self) {
  self->releaseRHIResources();
}

//  reads the data member QRhiTexture *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer12m_rhiTexture(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self) {
  return self->m_rhiTexture;
}

//  writes the data member QRhiTexture *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiTexture
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer12m_rhiTexture(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    QRhiTexture *value) {
  self->m_rhiTexture = value;
}

//  reads the data member QRhiRenderBuffer *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiColorRenderBuffer
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer22m_rhiColorRenderBuffer(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self) {
  return self->m_rhiColorRenderBuffer;
}

//  writes the data member QRhiRenderBuffer *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiColorRenderBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer22m_rhiColorRenderBuffer(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    QRhiRenderBuffer *value) {
  self->m_rhiColorRenderBuffer = value;
}

//  reads the data member QRhiRenderBuffer *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiMSAARenderBuffer
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer21m_rhiMSAARenderBuffer(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self) {
  return self->m_rhiMSAARenderBuffer;
}

//  writes the data member QRhiRenderBuffer *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiMSAARenderBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer21m_rhiMSAARenderBuffer(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    QRhiRenderBuffer *value) {
  self->m_rhiMSAARenderBuffer = value;
}

//  reads the data member QRhiRenderBuffer *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiDepthRenderBuffer
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer22m_rhiDepthRenderBuffer(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self) {
  return self->m_rhiDepthRenderBuffer;
}

//  writes the data member QRhiRenderBuffer *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiDepthRenderBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer22m_rhiDepthRenderBuffer(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    QRhiRenderBuffer *value) {
  self->m_rhiDepthRenderBuffer = value;
}

//  reads the data member QRhiTextureRenderTarget *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiRenderTarget
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer17m_rhiRenderTarget(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self) {
  return self->m_rhiRenderTarget;
}

//  writes the data member QRhiTextureRenderTarget *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiRenderTarget
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer17m_rhiRenderTarget(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    QRhiTextureRenderTarget *value) {
  self->m_rhiRenderTarget = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiRenderTargetPassDescri
//      ptor
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer31m_rhiRenderTargetPassDescriptor(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self) {
  return self->m_rhiRenderTargetPassDescriptor;
}

//  writes the data member QRhiRenderPassDescriptor *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhiRenderTargetPassDescri
//      ptor
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer31m_rhiRenderTargetPassDescriptor(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    QRhiRenderPassDescriptor *value) {
  self->m_rhiRenderTargetPassDescriptor = value;
}

//  reads the data member QRhi *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_10Qt3DRender15Scene3DRenderer11RHIRenderer5m_rhi(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self) {
  return self->m_rhi;
}

//  writes the data member QRhi *
//      Qt3DRender::Scene3DRenderer::RHIRenderer::m_rhi
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer11RHIRenderer5m_rhi(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    QRhi *value) {
  self->m_rhi = value;
}

//  void Qt3DRender::Scene3DRenderer::RHIRenderer::initialize(Scene3DRenderer
//      *scene3DRenderer, Qt3DRender::Render::AbstractRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer10initializeEPS0_PNS_6Render16AbstractRendererE(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer,
    Qt3DRender::Render::AbstractRenderer *renderer) {
  self->Qt3DRender::Scene3DRenderer::RHIRenderer::initialize(
      scene3DRenderer,
      renderer);
}

//  void
//      Qt3DRender::Scene3DRenderer::RHIRenderer::beforeRendering(Scene3DRend
//      erer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer15beforeRenderingEPS0_(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->Qt3DRender::Scene3DRenderer::RHIRenderer::beforeRendering(
      scene3DRenderer);
}

//  void Qt3DRender::Scene3DRenderer::RHIRenderer::beforeRenderPassRecording(
//      Scene3DRenderer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer25beforeRenderPassRecordingEPS0_(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->Qt3DRender::Scene3DRenderer::RHIRenderer::beforeRenderPassRecording(
      scene3DRenderer);
}

//  void Qt3DRender::Scene3DRenderer::RHIRenderer::shutdown(Scene3DRenderer
//      *sceneRenderer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender15Scene3DRenderer11RHIRenderer8shutdownEPS0_(
    Qt3DRender::Scene3DRenderer::RHIRenderer *self,
    Qt3DRender::Scene3DRenderer *sceneRenderer) {
  self->Qt3DRender::Scene3DRenderer::RHIRenderer::shutdown(sceneRenderer);
}

//  bool Qt3DRender::Scene3DRenderer::RHIRenderer::isYUp() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10Qt3DRender15Scene3DRenderer11RHIRenderer5isYUpEv(
    const Qt3DRender::Scene3DRenderer::RHIRenderer *self) {
  return self->Qt3DRender::Scene3DRenderer::RHIRenderer::isYUp();
}
