//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhivisualizer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrhivisualizer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qlist.h>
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

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 251, as local:qsgrhivisualizer.cpp:aligned
namespace QSGBatchRenderer {
static inline uint aligned(uint v, uint byteAlign)
{
    return (v + byteAlign - 1) & ~(byteAlign - 1);
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 256, as local:qsgrhivisualizer.cpp:ensureBuffer
namespace QSGBatchRenderer {
static bool ensureBuffer(QRhi *rhi, QRhiBuffer **buf, QRhiBuffer::UsageFlags usage, quint32 newSize)
{
    if (!*buf) {
        *buf = rhi->newBuffer(QRhiBuffer::Dynamic, usage, newSize);
        if (!(*buf)->create())
            return false;
    } else if ((*buf)->size() < newSize) {
        (*buf)->setSize(newSize);
        if (!(*buf)->create())
            return false;
    }
    return true;
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 125, as _ZN16QSGBatchRenderer13RhiVisualizer15recordDrawCallsERK5QListINS0_8DrawCallEEP17QRhiCommandBufferP26QRhiShaderResourceBindingsb
namespace QSGBatchRenderer {
inline void RhiVisualizer::recordDrawCalls(const QList<DrawCall> &drawCalls,
                                    QRhiCommandBuffer *cb,
                                    QRhiShaderResourceBindings *srb,
                                    bool blendOneOne)
{
    for (const DrawCall &dc : drawCalls) {
        QRhiGraphicsPipeline *ps = m_pipelines.pipeline(this, m_renderer->m_rhi, srb, m_renderer->renderTarget().rpDesc,
                                                        dc.vertex.topology, dc.vertex.format, dc.vertex.stride,
                                                        blendOneOne);
        if (!ps)
            continue;
        cb->setGraphicsPipeline(ps); // no-op if same as the last one
        QRhiCommandBuffer::DynamicOffset dynofs(0, dc.buf.ubufOffset);
        cb->setShaderResources(srb, 1, &dynofs);
        QRhiCommandBuffer::VertexInput vb(dc.buf.vbuf, dc.buf.vbufOffset);
        if (dc.index.count) {
            cb->setVertexInput(0, 1, &vb, dc.buf.ibuf, dc.buf.ibufOffset, dc.index.format);
            cb->drawIndexed(dc.index.count);
        } else {
            cb->setVertexInput(0, 1, &vb);
            cb->draw(dc.vertex.count);
        }
    }
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 270, as _ZN16QSGBatchRenderer13RhiVisualizer13PipelineCache8pipelineEPS0_P4QRhiP26QRhiShaderResourceBindingsP24QRhiRenderPassDescriptorN20QRhiGraphicsPipeline8TopologyEN24QRhiVertexInputAttribute6FormatEjb
namespace QSGBatchRenderer {
inline QRhiGraphicsPipeline *RhiVisualizer::PipelineCache::pipeline(RhiVisualizer *visualizer,
                                                             QRhi *rhi,
                                                             QRhiShaderResourceBindings *srb,
                                                             QRhiRenderPassDescriptor *rpDesc,
                                                             QRhiGraphicsPipeline::Topology topology,
                                                             QRhiVertexInputAttribute::Format vertexFormat,
                                                             quint32 vertexStride,
                                                             bool blendOneOne)
{
    for (int i = 0, ie = pipelines.size(); i != ie; ++i) {
        const Pipeline &p(pipelines.at(i));
        if (p.topology == topology && p.format == vertexFormat && p.stride == vertexStride)
            return p.ps;
    }

    QRhiGraphicsPipeline *ps = rhi->newGraphicsPipeline();
    ps->setTopology(topology);
    QRhiGraphicsPipeline::TargetBlend blend; // premul alpha
    blend.enable = true;
    if (blendOneOne) {
        // only for visualizing overdraw, other modes use premul alpha
        blend.srcColor = QRhiGraphicsPipeline::One;
        blend.dstColor = QRhiGraphicsPipeline::One;
        blend.srcAlpha = QRhiGraphicsPipeline::One;
        blend.dstAlpha = QRhiGraphicsPipeline::One;
    }
    ps->setTargetBlends({ blend });
    ps->setShaderStages({ { QRhiShaderStage::Vertex, visualizer->m_vs },
                          { QRhiShaderStage::Fragment, visualizer->m_fs } });
    QRhiVertexInputLayout inputLayout;
    inputLayout.setBindings({ { vertexStride } });
    inputLayout.setAttributes({ { 0, 0, vertexFormat, 0 } });
    ps->setVertexInputLayout(inputLayout);
    ps->setShaderResourceBindings(srb);
    ps->setRenderPassDescriptor(rpDesc);
    if (!ps->create())
        return nullptr;

    Pipeline p;
    p.topology = topology;
    p.format = vertexFormat;
    p.stride = vertexStride;
    p.ps = ps;
    pipelines.append(p);

    return ps;
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 851, as _ZN16QSGBatchRenderer13RhiVisualizer11OverdrawVis16releaseResourcesEv
namespace QSGBatchRenderer {
inline void RhiVisualizer::OverdrawVis::releaseResources()
{
    delete srb;
    srb = nullptr;

    delete ubuf;
    ubuf = nullptr;

    delete ibuf;
    ibuf = nullptr;

    delete vbuf;
    vbuf = nullptr;

    delete box.ps;
    box.ps = nullptr;

    delete box.srb;
    box.srb = nullptr;

    delete box.ubuf;
    box.ubuf = nullptr;

    delete box.vbuf;
    box.vbuf = nullptr;
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 878, as _ZN16QSGBatchRenderer13RhiVisualizer11OverdrawVis6renderEP17QRhiCommandBuffer
namespace QSGBatchRenderer {
inline void RhiVisualizer::OverdrawVis::render(QRhiCommandBuffer *cb)
{
    cb->setGraphicsPipeline(box.ps);
    cb->setShaderResources();
    QRhiCommandBuffer::VertexInput vb(box.vbuf, 0);
    cb->setVertexInput(0, 1, &vb);
    cb->draw(24);

    visualizer->recordDrawCalls(drawCalls, cb, srb, true);
}
}  // namespace QSGBatchRenderer
//  -----------------------------------------------------------------------

//  void QSGBatchRenderer::RhiVisualizer::OverdrawVis::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer11OverdrawVis16releaseResourcesEv(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self) {
  self->releaseResources();
}

//  void
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::render(QRhiCommandBuffe
//      r *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer11OverdrawVis6renderEP17QRhiCommandBuffer(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self,
    QRhiCommandBuffer *cb) {
  self->render(cb);
}

//  QSGBatchRenderer::RhiVisualizer::OverdrawVis::OverdrawVis()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RhiVisualizer::OverdrawVis *ritual_ZN16QSGBatchRenderer13RhiVisualizer11OverdrawVisC1Ev() {
  return new QSGBatchRenderer::RhiVisualizer::OverdrawVis();
}

//  reads the data member RhiVisualizer *
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::visualizer
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RhiVisualizer *ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis10visualizer(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self) {
  return self->visualizer;
}

//  writes the data member RhiVisualizer *
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::visualizer
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis10visualizer(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self,
    QSGBatchRenderer::RhiVisualizer *value) {
  self->visualizer = value;
}

//  reads the data member QList<DrawCall>
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::drawCalls
extern "C" Q_DECL_EXPORT
QList<QSGBatchRenderer::RhiVisualizer::DrawCall> *ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis9drawCalls(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self) {
  return &self->drawCalls;
}

//  writes the data member QList<DrawCall>
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::drawCalls
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis9drawCalls(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self,
    const QList<QSGBatchRenderer::RhiVisualizer::DrawCall> *value) {
  self->drawCalls = *value;
}

//  reads the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::vbuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4vbuf(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self) {
  return self->vbuf;
}

//  writes the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::vbuf
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4vbuf(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self,
    QRhiBuffer *value) {
  self->vbuf = value;
}

//  reads the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ibuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4ibuf(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self) {
  return self->ibuf;
}

//  writes the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ibuf
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4ibuf(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self,
    QRhiBuffer *value) {
  self->ibuf = value;
}

//  reads the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ubuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4ubuf(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self) {
  return self->ubuf;
}

//  writes the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ubuf
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4ubuf(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self,
    QRhiBuffer *value) {
  self->ubuf = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::srb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis3srb(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self) {
  return self->srb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::srb
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis3srb(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self,
    QRhiShaderResourceBindings *value) {
  self->srb = value;
}

//  reads the data member float
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::step
extern "C" Q_DECL_EXPORT
float ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4step(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self) {
  return self->step;
}

//  writes the data member float
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::step
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4step(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self,
    float value) {
  self->step = value;
}

//  reads the data member QMatrix4x4
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::rotation
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis8rotation(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self) {
  return &self->rotation;
}

//  writes the data member QMatrix4x4
//      QSGBatchRenderer::RhiVisualizer::OverdrawVis::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis8rotation(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self,
    const QMatrix4x4 *value) {
  self->rotation = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGBatchRenderer::RhiVisualizer::OverdrawVis::~OverdrawVis()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer11OverdrawVisD1Ev(
    QSGBatchRenderer::RhiVisualizer::OverdrawVis *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::RhiVisualizer::OverdrawVis, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_RhiVisualizer_OverdrawVis() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::RhiVisualizer::OverdrawVis>());
}
