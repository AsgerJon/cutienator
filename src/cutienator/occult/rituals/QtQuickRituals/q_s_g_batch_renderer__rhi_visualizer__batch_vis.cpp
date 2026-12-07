//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhivisualizer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrhivisualizer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 561, as _ZN16QSGBatchRenderer13RhiVisualizer8BatchVis16releaseResourcesEv
namespace QSGBatchRenderer {
inline void RhiVisualizer::BatchVis::releaseResources()
{
    delete srb;
    srb = nullptr;

    delete ubuf;
    ubuf = nullptr;
}
}  // namespace QSGBatchRenderer

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 570, as _ZN16QSGBatchRenderer13RhiVisualizer8BatchVis6renderEP17QRhiCommandBuffer
namespace QSGBatchRenderer {
inline void RhiVisualizer::BatchVis::render(QRhiCommandBuffer *cb)
{
    visualizer->recordDrawCalls(drawCalls, cb, srb);
}
}  // namespace QSGBatchRenderer
//  -----------------------------------------------------------------------

//  void QSGBatchRenderer::RhiVisualizer::BatchVis::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer8BatchVis16releaseResourcesEv(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self) {
  self->releaseResources();
}

//  void QSGBatchRenderer::RhiVisualizer::BatchVis::render(QRhiCommandBuffer
//      *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer8BatchVis6renderEP17QRhiCommandBuffer(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self,
    QRhiCommandBuffer *cb) {
  self->render(cb);
}

//  QSGBatchRenderer::RhiVisualizer::BatchVis::BatchVis()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RhiVisualizer::BatchVis *ritual_ZN16QSGBatchRenderer13RhiVisualizer8BatchVisC1Ev() {
  return new QSGBatchRenderer::RhiVisualizer::BatchVis();
}

//  reads the data member RhiVisualizer *
//      QSGBatchRenderer::RhiVisualizer::BatchVis::visualizer
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RhiVisualizer *ritual_get_16QSGBatchRenderer13RhiVisualizer8BatchVis10visualizer(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self) {
  return self->visualizer;
}

//  writes the data member RhiVisualizer *
//      QSGBatchRenderer::RhiVisualizer::BatchVis::visualizer
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer8BatchVis10visualizer(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self,
    QSGBatchRenderer::RhiVisualizer *value) {
  self->visualizer = value;
}

//  reads the data member bool
//      QSGBatchRenderer::RhiVisualizer::BatchVis::forceUintIndex
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSGBatchRenderer13RhiVisualizer8BatchVis14forceUintIndex(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self) {
  return self->forceUintIndex;
}

//  writes the data member bool
//      QSGBatchRenderer::RhiVisualizer::BatchVis::forceUintIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer8BatchVis14forceUintIndex(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self,
    bool value) {
  self->forceUintIndex = value;
}

//  reads the data member QList<DrawCall>
//      QSGBatchRenderer::RhiVisualizer::BatchVis::drawCalls
extern "C" Q_DECL_EXPORT
QList<QSGBatchRenderer::RhiVisualizer::DrawCall> *ritual_get_16QSGBatchRenderer13RhiVisualizer8BatchVis9drawCalls(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self) {
  return &self->drawCalls;
}

//  writes the data member QList<DrawCall>
//      QSGBatchRenderer::RhiVisualizer::BatchVis::drawCalls
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer8BatchVis9drawCalls(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self,
    const QList<QSGBatchRenderer::RhiVisualizer::DrawCall> *value) {
  self->drawCalls = *value;
}

//  reads the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::BatchVis::ubuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_16QSGBatchRenderer13RhiVisualizer8BatchVis4ubuf(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self) {
  return self->ubuf;
}

//  writes the data member QRhiBuffer *
//      QSGBatchRenderer::RhiVisualizer::BatchVis::ubuf
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer8BatchVis4ubuf(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self,
    QRhiBuffer *value) {
  self->ubuf = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSGBatchRenderer::RhiVisualizer::BatchVis::srb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_16QSGBatchRenderer13RhiVisualizer8BatchVis3srb(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self) {
  return self->srb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSGBatchRenderer::RhiVisualizer::BatchVis::srb
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer8BatchVis3srb(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self,
    QRhiShaderResourceBindings *value) {
  self->srb = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGBatchRenderer::RhiVisualizer::BatchVis::~BatchVis()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer8BatchVisD1Ev(
    QSGBatchRenderer::RhiVisualizer::BatchVis *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::RhiVisualizer::BatchVis, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_RhiVisualizer_BatchVis() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::RhiVisualizer::BatchVis>());
}
