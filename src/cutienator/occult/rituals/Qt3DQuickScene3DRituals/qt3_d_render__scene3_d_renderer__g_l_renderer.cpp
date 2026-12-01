//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuickScene3D/6.12.0/Qt3DQuickScene3D/private/scene3drenderer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <Qt3DQuickScene3D/Qt3DQuickScene3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene3D/6.12.0/Qt3DQuickScene3D/private/scene3drenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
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

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 31, as local:scene3drenderer.cpp:ContextSaver
namespace Qt3DRender {
class ContextSaver
{
public:
    explicit ContextSaver(QOpenGLContext *context = QOpenGLContext::currentContext())
        : m_context(context),
          m_surface(context ? context->surface() : nullptr)
    {
    }

    ~ContextSaver()
    {
        if (m_context && m_context->surface() != m_surface)
            m_context->makeCurrent(m_surface);
    }

    QOpenGLContext *context() const { return m_context; }
    QSurface *surface() const { return m_surface; }

private:
    QOpenGLContext * const m_context;
    QSurface * const m_surface;
};
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 231, as _ZN10Qt3DRender15Scene3DRenderer10GLRenderer10initializeEPS0_PNS_6Render16AbstractRendererE
namespace Qt3DRender {
inline void Scene3DRenderer::GLRenderer::initialize(Scene3DRenderer *scene3DRenderer,
                                             Qt3DRender::Render::AbstractRenderer *renderer)
{
    Q_UNUSED(scene3DRenderer);
    Q_ASSERT(QOpenGLContext::currentContext());
    m_renderer = renderer;
    ContextSaver saver;
    Q_ASSERT(renderer->api() == API::OpenGL);

    m_renderer->setRenderDriver(Qt3DRender::Render::AbstractRenderer::Scene3D);
    m_renderer->setOpenGLContext(saver.context());
    m_renderer->initialize();
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 318, as _ZN10Qt3DRender15Scene3DRenderer10GLRenderer15beforeRenderingEPS0_
namespace Qt3DRender {
inline void Scene3DRenderer::GLRenderer::beforeRendering(Scene3DRenderer *scene3DRenderer)
{
    Q_UNUSED(scene3DRenderer);
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 323, as _ZN10Qt3DRender15Scene3DRenderer10GLRenderer25beforeRenderPassRecordingEPS0_
namespace Qt3DRender {
inline void Scene3DRenderer::GLRenderer::beforeRenderPassRecording(Scene3DRenderer *scene3DRenderer)
{
    // When this is fired, beforeRendering was fired and the RenderPass for QtQuick was
    // started -> meaning the window was cleared but actual draw commands have yet to be
    // recorded.
    // When using the GL Renderer and FBO, that's the state we want to be in.

    QMutexLocker l(&scene3DRenderer->m_windowMutex);
    // Lock to ensure the window doesn't change while we are rendering
    if (!scene3DRenderer->m_window || !scene3DRenderer->m_shouldRender)
        return;
    // Reset flag for next frame
    scene3DRenderer->m_shouldRender = false;
    ContextSaver saver;

    // Create and bind FBO if using the FBO compositing mode
    const bool usesFBO = scene3DRenderer->m_compositingMode == Scene3DItem::FBO;
    if (usesFBO) {
        // Bind FBO
        if (m_multisample) //Only try to use MSAA when available
            m_multisampledFBO->bind();
        else
            m_finalFBO->bind();
    }

    // Render Qt3D Scene
    // Qt3D takes care of resetting the GL state to default values
    m_renderer->render(usesFBO);

    // We may have called doneCurrent() so restore the context if the rendering surface was changed
    // Note: keep in mind that the ContextSave also restores the surface when destroyed
    if (saver.context()->surface() != saver.surface())
        saver.context()->makeCurrent(saver.surface());

    if (usesFBO) {
        if (m_multisample) {
            // Blit multisampled FBO with non multisampled FBO with texture attachment
            const QRect dstRect(QPoint(0, 0), m_finalFBO->size());
            const QRect srcRect(QPoint(0, 0), m_multisampledFBO->size());
            QOpenGLFramebufferObject::blitFramebuffer(m_finalFBO.data(), dstRect,
                                                      m_multisampledFBO.data(), srcRect,
                                                      GL_COLOR_BUFFER_BIT,
                                                      GL_NEAREST,
                                                      0, 0,
                                                      QOpenGLFramebufferObject::DontRestoreFramebufferBinding);
        }

        // Restore QtQuick FBO
        QOpenGLFramebufferObject::bindDefault();

        // Only show the node once Qt3D has rendered to it
        // Avoids showing garbage on the first frame
        if (scene3DRenderer->m_node)
            scene3DRenderer->m_node->show();
    }
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 380, as _ZN10Qt3DRender15Scene3DRenderer10GLRenderer8shutdownEPS0_
namespace Qt3DRender {
inline void Scene3DRenderer::GLRenderer::shutdown(Scene3DRenderer *sceneRenderer)
{
    // Shutdown the Renderer Aspect while the OpenGL context
    // is still valid
    if (sceneRenderer->m_renderAspect)
        m_renderer->shutdown();

    m_finalFBO.reset();
    m_multisampledFBO.reset();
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

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 213, as _ZN10Qt3DRender15Scene3DRenderer10GLRenderer35createMultisampledFramebufferObjectERK5QSize
namespace Qt3DRender {
inline QOpenGLFramebufferObject *Scene3DRenderer::GLRenderer::createMultisampledFramebufferObject(const QSize &size)
{
    QOpenGLFramebufferObjectFormat format;
    format.setAttachment(QOpenGLFramebufferObject::CombinedDepthStencil);
    int samples = QSurfaceFormat::defaultFormat().samples();
    if (samples == -1)
        samples = 4;
    format.setSamples(samples);
    return new QOpenGLFramebufferObject(size, format);
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 224, as _ZN10Qt3DRender15Scene3DRenderer10GLRenderer23createFramebufferObjectERK5QSize
namespace Qt3DRender {
inline QOpenGLFramebufferObject *Scene3DRenderer::GLRenderer::createFramebufferObject(const QSize &size)
{
    QOpenGLFramebufferObjectFormat format;
    format.setAttachment(QOpenGLFramebufferObject::Depth);
    return new QOpenGLFramebufferObject(size, format);
}
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  QOpenGLFramebufferObject *Qt3DRender::Scene3DRenderer::GLRenderer::create
//      MultisampledFramebufferObject(const QSize &size)
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObject *ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer35createMultisampledFramebufferObjectERK5QSize(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    const QSize *size) {
  return self->createMultisampledFramebufferObject(*size);
}

//  QOpenGLFramebufferObject
//      *Qt3DRender::Scene3DRenderer::GLRenderer::createFramebufferObject(con
//      st QSize &size)
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObject *ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer23createFramebufferObjectERK5QSize(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    const QSize *size) {
  return self->createFramebufferObject(*size);
}

//  void Qt3DRender::Scene3DRenderer::GLRenderer::initialize(Scene3DRenderer
//      *scene3DRenderer, Qt3DRender::Render::AbstractRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer10initializeEPS0_PNS_6Render16AbstractRendererE(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer,
    Qt3DRender::Render::AbstractRenderer *renderer) {
  self->initialize(scene3DRenderer, renderer);
}

//  void Qt3DRender::Scene3DRenderer::GLRenderer::beforeSynchronize(Scene3DRe
//      nderer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer17beforeSynchronizeEPS0_(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->beforeSynchronize(scene3DRenderer);
}

//  void
//      Qt3DRender::Scene3DRenderer::GLRenderer::beforeRendering(Scene3DRende
//      rer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer15beforeRenderingEPS0_(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->beforeRendering(scene3DRenderer);
}

//  void Qt3DRender::Scene3DRenderer::GLRenderer::beforeRenderPassRecording(S
//      cene3DRenderer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer25beforeRenderPassRecordingEPS0_(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->beforeRenderPassRecording(scene3DRenderer);
}

//  void Qt3DRender::Scene3DRenderer::GLRenderer::shutdown(Scene3DRenderer
//      *sceneRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer10GLRenderer8shutdownEPS0_(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    Qt3DRender::Scene3DRenderer *sceneRenderer) {
  self->shutdown(sceneRenderer);
}

//  bool Qt3DRender::Scene3DRenderer::GLRenderer::isYUp() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender15Scene3DRenderer10GLRenderer5isYUpEv(
    const Qt3DRender::Scene3DRenderer::GLRenderer *self) {
  return self->isYUp();
}

//  reads the data member bool
//      Qt3DRender::Scene3DRenderer::GLRenderer::m_multisample
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender15Scene3DRenderer10GLRenderer13m_multisample(
    Qt3DRender::Scene3DRenderer::GLRenderer *self) {
  return self->m_multisample;
}

//  writes the data member bool
//      Qt3DRender::Scene3DRenderer::GLRenderer::m_multisample
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer10GLRenderer13m_multisample(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    bool value) {
  self->m_multisample = value;
}

//  reads the data member quint32
//      Qt3DRender::Scene3DRenderer::GLRenderer::m_textureId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_10Qt3DRender15Scene3DRenderer10GLRenderer11m_textureId(
    Qt3DRender::Scene3DRenderer::GLRenderer *self) {
  return self->m_textureId;
}

//  writes the data member quint32
//      Qt3DRender::Scene3DRenderer::GLRenderer::m_textureId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer10GLRenderer11m_textureId(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    quint32 value) {
  self->m_textureId = value;
}

//  void Qt3DRender::Scene3DRenderer::GLRenderer::initialize(Scene3DRenderer
//      *scene3DRenderer, Qt3DRender::Render::AbstractRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender15Scene3DRenderer10GLRenderer10initializeEPS0_PNS_6Render16AbstractRendererE(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer,
    Qt3DRender::Render::AbstractRenderer *renderer) {
  self->Qt3DRender::Scene3DRenderer::GLRenderer::initialize(
      scene3DRenderer,
      renderer);
}

//  void
//      Qt3DRender::Scene3DRenderer::GLRenderer::beforeRendering(Scene3DRende
//      rer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender15Scene3DRenderer10GLRenderer15beforeRenderingEPS0_(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->Qt3DRender::Scene3DRenderer::GLRenderer::beforeRendering(
      scene3DRenderer);
}

//  void Qt3DRender::Scene3DRenderer::GLRenderer::beforeRenderPassRecording(S
//      cene3DRenderer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender15Scene3DRenderer10GLRenderer25beforeRenderPassRecordingEPS0_(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->Qt3DRender::Scene3DRenderer::GLRenderer::beforeRenderPassRecording(
      scene3DRenderer);
}

//  void Qt3DRender::Scene3DRenderer::GLRenderer::shutdown(Scene3DRenderer
//      *sceneRenderer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender15Scene3DRenderer10GLRenderer8shutdownEPS0_(
    Qt3DRender::Scene3DRenderer::GLRenderer *self,
    Qt3DRender::Scene3DRenderer *sceneRenderer) {
  self->Qt3DRender::Scene3DRenderer::GLRenderer::shutdown(sceneRenderer);
}

//  bool Qt3DRender::Scene3DRenderer::GLRenderer::isYUp() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10Qt3DRender15Scene3DRenderer10GLRenderer5isYUpEv(
    const Qt3DRender::Scene3DRenderer::GLRenderer *self) {
  return self->Qt3DRender::Scene3DRenderer::GLRenderer::isYUp();
}
