//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhivisualizer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrhivisualizer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrhivisualizer_p.h>
#include <QtCore/qmath.h>
#include <QtQuick/private/qsgmaterialshader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 150, as local:qsgrhivisualizer.cpp:ubufVisibility
namespace QSGBatchRenderer {
const QRhiShaderResourceBinding::StageFlags ubufVisibility =
        QRhiShaderResourceBinding::VertexStage | QRhiShaderResourceBinding::FragmentStage;
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 153, as _ZN16QSGBatchRenderer13RhiVisualizer4Fade7prepareEPS0_P4QRhiP23QRhiResourceUpdateBatchP24QRhiRenderPassDescriptor
namespace QSGBatchRenderer {
inline void RhiVisualizer::Fade::prepare(RhiVisualizer *visualizer,
                                  QRhi *rhi, QRhiResourceUpdateBatch *u, QRhiRenderPassDescriptor *rpDesc)
{
    this->visualizer = visualizer;

    if (!vbuf) {
        float v[] = { -1, 1,   1, 1,   -1, -1,   1, -1 };
        vbuf = rhi->newBuffer(QRhiBuffer::Immutable, QRhiBuffer::VertexBuffer, sizeof(v));
        if (!vbuf->create())
            return;
        u->uploadStaticBuffer(vbuf, v);
    }

    if (!ubuf) {
        ubuf = rhi->newBuffer(QRhiBuffer::Dynamic, QRhiBuffer::UniformBuffer, DrawCall::UBUF_SIZE);
        if (!ubuf->create())
            return;
        float bgOpacity = 0.8f;
        if (visualizer->m_visualizeMode == Visualizer::VisualizeBatches)
            bgOpacity = 1.0;
        QMatrix4x4 ident;
        u->updateDynamicBuffer(ubuf, 0, 64, ident.constData()); // matrix
        u->updateDynamicBuffer(ubuf, 64, 64, ident.constData()); // rotation
        float color[4] = { 0.0f, 0.0f, 0.0f, bgOpacity };
        u->updateDynamicBuffer(ubuf, 128, 16, color);
        float pattern = 0.0f;
        u->updateDynamicBuffer(ubuf, 144, 4, &pattern);
        qint32 projection = 0;
        u->updateDynamicBuffer(ubuf, 148, 4, &projection);
    }

    if (!srb) {
        srb = rhi->newShaderResourceBindings();
        srb->setBindings({ QRhiShaderResourceBinding::uniformBuffer(0, ubufVisibility, ubuf) });
        if (!srb->create())
            return;
    }

    if (!ps) {
        ps = rhi->newGraphicsPipeline();
        ps->setTopology(QRhiGraphicsPipeline::TriangleStrip);
        QRhiGraphicsPipeline::TargetBlend blend; // defaults to premul alpha, just what we need
        blend.enable = true;
        ps->setTargetBlends({ blend });
        ps->setShaderStages({ { QRhiShaderStage::Vertex, visualizer->m_vs },
                              { QRhiShaderStage::Fragment, visualizer->m_fs } });
        QRhiVertexInputLayout inputLayout;
        inputLayout.setBindings({ { 2 * sizeof(float) } });
        inputLayout.setAttributes({ { 0, 0, QRhiVertexInputAttribute::Float2, 0 } });
        ps->setVertexInputLayout(inputLayout);
        ps->setShaderResourceBindings(srb);
        ps->setRenderPassDescriptor(rpDesc);
        if (!ps->create())
            return;
    }
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 210, as _ZN16QSGBatchRenderer13RhiVisualizer4Fade16releaseResourcesEv
namespace QSGBatchRenderer {
inline void RhiVisualizer::Fade::releaseResources()
{
    delete ps;
    ps = nullptr;

    delete srb;
    srb = nullptr;

    delete ubuf;
    ubuf = nullptr;

    delete vbuf;
    vbuf = nullptr;
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 225, as _ZN16QSGBatchRenderer13RhiVisualizer4Fade6renderEP17QRhiCommandBuffer
namespace QSGBatchRenderer {
inline void RhiVisualizer::Fade::render(QRhiCommandBuffer *cb)
{
    cb->setGraphicsPipeline(ps);
    cb->setViewport(visualizer->m_renderer->m_pstate.viewport);
    cb->setShaderResources();
    QRhiCommandBuffer::VertexInput vb(vbuf, 0);
    cb->setVertexInput(0, 1, &vb);
    cb->draw(4);
}
}  // namespace QSGBatchRenderer
//  -----------------------------------------------------------------------

//  void QSGBatchRenderer::RhiVisualizer::Fade::prepare(RhiVisualizer
//      *visualizer, QRhi *rhi, QRhiResourceUpdateBatch *u,
//      QRhiRenderPassDescriptor *rpDesc)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer4Fade7prepareEPS0_P4QRhiP23QRhiResourceUpdateBatchP24QRhiRenderPassDescriptor(
    QSGBatchRenderer::RhiVisualizer::Fade *self,
    QSGBatchRenderer::RhiVisualizer *visualizer,
    QRhi *rhi,
    QRhiResourceUpdateBatch *u,
    QRhiRenderPassDescriptor *rpDesc) {
  self->prepare(visualizer, rhi, u, rpDesc);
}

//  void QSGBatchRenderer::RhiVisualizer::Fade::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer4Fade16releaseResourcesEv(
    QSGBatchRenderer::RhiVisualizer::Fade *self) {
  self->releaseResources();
}

//  void QSGBatchRenderer::RhiVisualizer::Fade::render(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer4Fade6renderEP17QRhiCommandBuffer(
    QSGBatchRenderer::RhiVisualizer::Fade *self,
    QRhiCommandBuffer *cb) {
  self->render(cb);
}

//  QSGBatchRenderer::RhiVisualizer::Fade::Fade()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RhiVisualizer::Fade *ritual_ZN16QSGBatchRenderer13RhiVisualizer4FadeC1Ev() {
  return new QSGBatchRenderer::RhiVisualizer::Fade();
}

//  reads the data member RhiVisualizer *
//      QSGBatchRenderer::RhiVisualizer::Fade::visualizer
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RhiVisualizer *ritual_get_16QSGBatchRenderer13RhiVisualizer4Fade10visualizer(
    QSGBatchRenderer::RhiVisualizer::Fade *self) {
  return self->visualizer;
}

//  writes the data member RhiVisualizer *
//      QSGBatchRenderer::RhiVisualizer::Fade::visualizer
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer4Fade10visualizer(
    QSGBatchRenderer::RhiVisualizer::Fade *self,
    QSGBatchRenderer::RhiVisualizer *value) {
  self->visualizer = value;
}

//  reads the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::Fade::vbuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_16QSGBatchRenderer13RhiVisualizer4Fade4vbuf(
    QSGBatchRenderer::RhiVisualizer::Fade *self) {
  return self->vbuf;
}

//  writes the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::Fade::vbuf
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer4Fade4vbuf(
    QSGBatchRenderer::RhiVisualizer::Fade *self,
    QRhiBuffer *value) {
  self->vbuf = value;
}

//  reads the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::Fade::ubuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_16QSGBatchRenderer13RhiVisualizer4Fade4ubuf(
    QSGBatchRenderer::RhiVisualizer::Fade *self) {
  return self->ubuf;
}

//  writes the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::Fade::ubuf
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer4Fade4ubuf(
    QSGBatchRenderer::RhiVisualizer::Fade *self,
    QRhiBuffer *value) {
  self->ubuf = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::RhiVisualizer::Fade::ps
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_16QSGBatchRenderer13RhiVisualizer4Fade2ps(
    QSGBatchRenderer::RhiVisualizer::Fade *self) {
  return self->ps;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::RhiVisualizer::Fade::ps
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer4Fade2ps(
    QSGBatchRenderer::RhiVisualizer::Fade *self,
    QRhiGraphicsPipeline *value) {
  self->ps = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSGBatchRenderer::RhiVisualizer::Fade::srb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_16QSGBatchRenderer13RhiVisualizer4Fade3srb(
    QSGBatchRenderer::RhiVisualizer::Fade *self) {
  return self->srb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSGBatchRenderer::RhiVisualizer::Fade::srb
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer4Fade3srb(
    QSGBatchRenderer::RhiVisualizer::Fade *self,
    QRhiShaderResourceBindings *value) {
  self->srb = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGBatchRenderer::RhiVisualizer::Fade::~Fade()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer4FadeD1Ev(
    QSGBatchRenderer::RhiVisualizer::Fade *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::RhiVisualizer::Fade, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_RhiVisualizer_Fade() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::RhiVisualizer::Fade>());
}
