//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhivisualizer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrhivisualizer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::Pipeline()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline *ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCache8PipelineC1Ev() {
  return new QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline();
}

//  reads the data member QRhiGraphicsPipeline::Topology
//      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::topology
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::Topology ritual_get_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pipeline8topology(
    QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline *self) {
  return self->topology;
}

//  writes the data member QRhiGraphicsPipeline::Topology
//      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::topology
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pipeline8topology(
    QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline *self,
    QRhiGraphicsPipeline::Topology value) {
  self->topology = value;
}

//  reads the data member QRhiVertexInputAttribute::Format
//      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::format
extern "C" Q_DECL_EXPORT
QRhiVertexInputAttribute::Format ritual_get_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pipeline6format(
    QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline *self) {
  return self->format;
}

//  writes the data member QRhiVertexInputAttribute::Format
//      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::format
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pipeline6format(
    QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline *self,
    QRhiVertexInputAttribute::Format value) {
  self->format = value;
}

//  reads the data member quint32
//      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::stride
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pipeline6stride(
    QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline *self) {
  return self->stride;
}

//  writes the data member quint32
//      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::stride
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pipeline6stride(
    QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline *self,
    quint32 value) {
  self->stride = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::ps
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pipeline2ps(
    QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline *self) {
  return self->ps;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::ps
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pipeline2ps(
    QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline *self,
    QRhiGraphicsPipeline *value) {
  self->ps = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::~Pipeline()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCache8PipelineD1Ev(
    QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_RhiVisualizer_PipelineCache_Pipeline() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline>());
}
