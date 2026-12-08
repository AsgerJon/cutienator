//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::Renderer::PreparedRenderBatch::PreparedRenderBatch()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Renderer::PreparedRenderBatch *ritual_ZN16QSGBatchRenderer8Renderer19PreparedRenderBatchC1Ev() {
  return new QSGBatchRenderer::Renderer::PreparedRenderBatch();
}

//  reads the data member const Batch *
//      QSGBatchRenderer::Renderer::PreparedRenderBatch::batch
extern "C" Q_DECL_EXPORT
const QSGBatchRenderer::Batch *ritual_get_16QSGBatchRenderer8Renderer19PreparedRenderBatch5batch(
    QSGBatchRenderer::Renderer::PreparedRenderBatch *self) {
  return self->batch;
}

//  writes the data member const Batch *
//      QSGBatchRenderer::Renderer::PreparedRenderBatch::batch
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer19PreparedRenderBatch5batch(
    QSGBatchRenderer::Renderer::PreparedRenderBatch *self,
    const QSGBatchRenderer::Batch *value) {
  self->batch = value;
}

//  reads the data member ShaderManager::Shader *
//      QSGBatchRenderer::Renderer::PreparedRenderBatch::sms
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::ShaderManager::Shader *ritual_get_16QSGBatchRenderer8Renderer19PreparedRenderBatch3sms(
    QSGBatchRenderer::Renderer::PreparedRenderBatch *self) {
  return self->sms;
}

//  writes the data member ShaderManager::Shader *
//      QSGBatchRenderer::Renderer::PreparedRenderBatch::sms
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer19PreparedRenderBatch3sms(
    QSGBatchRenderer::Renderer::PreparedRenderBatch *self,
    QSGBatchRenderer::ShaderManager::Shader *value) {
  self->sms = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGBatchRenderer::Renderer::PreparedRenderBatch::~PreparedRenderBatch()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer8Renderer19PreparedRenderBatchD1Ev(
    QSGBatchRenderer::Renderer::PreparedRenderBatch *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::Renderer::PreparedRenderBatch, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_Renderer_PreparedRenderBatch() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::Renderer::PreparedRenderBatch>());
}
