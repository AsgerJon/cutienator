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

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgrhivisualizer.cpp, line 318, as _ZN16QSGBatchRenderer13RhiVisualizer13PipelineCache16releaseResourcesEv
namespace QSGBatchRenderer {
inline void RhiVisualizer::PipelineCache::releaseResources()
{
    for (int i = 0, ie = pipelines.size(); i != ie; ++i)
        delete pipelines.at(i).ps;

    pipelines.clear();
}
}  // namespace QSGBatchRenderer
//  -----------------------------------------------------------------------

//  QRhiGraphicsPipeline
//      *QSGBatchRenderer::RhiVisualizer::PipelineCache::pipeline(RhiVisualiz
//      er *visualizer, QRhi *rhi, QRhiShaderResourceBindings *srb,
//      QRhiRenderPassDescriptor *rpDesc, QRhiGraphicsPipeline::Topology
//      topology, QRhiVertexInputAttribute::Format vertexFormat, quint32
//      vertexStride, bool blendOneOne)
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCache8pipelineEPS0_P4QRhiP26QRhiShaderResourceBindingsP24QRhiRenderPassDescriptorN20QRhiGraphicsPipeline8TopologyEN24QRhiVertexInputAttribute6FormatEjb(
    QSGBatchRenderer::RhiVisualizer::PipelineCache *self,
    QSGBatchRenderer::RhiVisualizer *visualizer,
    QRhi *rhi,
    QRhiShaderResourceBindings *srb,
    QRhiRenderPassDescriptor *rpDesc,
    QRhiGraphicsPipeline::Topology topology,
    QRhiVertexInputAttribute::Format vertexFormat,
    quint32 vertexStride,
    bool blendOneOne) {
  return self->pipeline(
      visualizer,
      rhi,
      srb,
      rpDesc,
      topology,
      vertexFormat,
      vertexStride,
      blendOneOne);
}

//  void QSGBatchRenderer::RhiVisualizer::PipelineCache::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCache16releaseResourcesEv(
    QSGBatchRenderer::RhiVisualizer::PipelineCache *self) {
  self->releaseResources();
}

//  QSGBatchRenderer::RhiVisualizer::PipelineCache::PipelineCache()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RhiVisualizer::PipelineCache *ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCacheC1Ev() {
  return new QSGBatchRenderer::RhiVisualizer::PipelineCache();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGBatchRenderer::RhiVisualizer::PipelineCache::~PipelineCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCacheD1Ev(
    QSGBatchRenderer::RhiVisualizer::PipelineCache *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::RhiVisualizer::PipelineCache, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_RhiVisualizer_PipelineCache() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::RhiVisualizer::PipelineCache>());
}
