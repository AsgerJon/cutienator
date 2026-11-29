//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  GraphicsPipelineStateKey
//      QSGBatchRenderer::GraphicsPipelineStateKey::create(const
//      GraphicsState &state, const ShaderManagerShader *sms, const
//      QRhiRenderPassDescriptor *rpDesc, const QRhiShaderResourceBindings
//      *srb)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::GraphicsPipelineStateKey *ritual_ZN16QSGBatchRenderer24GraphicsPipelineStateKey6createERKNS_13GraphicsStateEPKNS_19ShaderManagerShaderEPK24QRhiRenderPassDescriptorPK26QRhiShaderResourceBindings(
    const QSGBatchRenderer::GraphicsState *state,
    const QSGBatchRenderer::ShaderManagerShader *sms,
    const QRhiRenderPassDescriptor *rpDesc,
    const QRhiShaderResourceBindings *srb) {
  return new QSGBatchRenderer::GraphicsPipelineStateKey(
      QSGBatchRenderer::GraphicsPipelineStateKey::create(
          *state,
          sms,
          rpDesc,
          srb));
}

//  QSGBatchRenderer::GraphicsPipelineStateKey::~GraphicsPipelineStateKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer24GraphicsPipelineStateKeyD1Ev(
    QSGBatchRenderer::GraphicsPipelineStateKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSGBatchRenderer::GraphicsPipelineStateKey::GraphicsPipelineStateKey()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::GraphicsPipelineStateKey *ritual_ZN16QSGBatchRenderer24GraphicsPipelineStateKeyC1Ev() {
  return new QSGBatchRenderer::GraphicsPipelineStateKey();
}

//  QSGBatchRenderer::GraphicsPipelineStateKey::GraphicsPipelineStateKey(cons
//      t QSGBatchRenderer::GraphicsPipelineStateKey &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::GraphicsPipelineStateKey *ritual_ZN16QSGBatchRenderer24GraphicsPipelineStateKeyC1ERKS0_(
    const QSGBatchRenderer::GraphicsPipelineStateKey *other) {
  return new QSGBatchRenderer::GraphicsPipelineStateKey(*other);
}

//  reads the data member GraphicsState
//      QSGBatchRenderer::GraphicsPipelineStateKey::state
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::GraphicsState *ritual_get_16QSGBatchRenderer24GraphicsPipelineStateKey5state(
    QSGBatchRenderer::GraphicsPipelineStateKey *self) {
  return &self->state;
}

//  writes the data member GraphicsState
//      QSGBatchRenderer::GraphicsPipelineStateKey::state
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer24GraphicsPipelineStateKey5state(
    QSGBatchRenderer::GraphicsPipelineStateKey *self,
    const QSGBatchRenderer::GraphicsState *value) {
  self->state = *value;
}

//  reads the data member const ShaderManagerShader *
//      QSGBatchRenderer::GraphicsPipelineStateKey::sms
extern "C" Q_DECL_EXPORT
const QSGBatchRenderer::ShaderManagerShader *ritual_get_16QSGBatchRenderer24GraphicsPipelineStateKey3sms(
    QSGBatchRenderer::GraphicsPipelineStateKey *self) {
  return self->sms;
}

//  writes the data member const ShaderManagerShader *
//      QSGBatchRenderer::GraphicsPipelineStateKey::sms
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer24GraphicsPipelineStateKey3sms(
    QSGBatchRenderer::GraphicsPipelineStateKey *self,
    const QSGBatchRenderer::ShaderManagerShader *value) {
  self->sms = value;
}

//  reads the data member QList<quint32>
//      QSGBatchRenderer::GraphicsPipelineStateKey::renderTargetDescription
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_16QSGBatchRenderer24GraphicsPipelineStateKey23renderTargetDescription(
    QSGBatchRenderer::GraphicsPipelineStateKey *self) {
  return &self->renderTargetDescription;
}

//  writes the data member QList<quint32>
//      QSGBatchRenderer::GraphicsPipelineStateKey::renderTargetDescription
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer24GraphicsPipelineStateKey23renderTargetDescription(
    QSGBatchRenderer::GraphicsPipelineStateKey *self,
    const QList<unsigned int> *value) {
  self->renderTargetDescription = *value;
}

//  reads the data member QList<quint32>
//      QSGBatchRenderer::GraphicsPipelineStateKey::srbLayoutDescription
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_16QSGBatchRenderer24GraphicsPipelineStateKey20srbLayoutDescription(
    QSGBatchRenderer::GraphicsPipelineStateKey *self) {
  return &self->srbLayoutDescription;
}

//  writes the data member QList<quint32>
//      QSGBatchRenderer::GraphicsPipelineStateKey::srbLayoutDescription
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer24GraphicsPipelineStateKey20srbLayoutDescription(
    QSGBatchRenderer::GraphicsPipelineStateKey *self,
    const QList<unsigned int> *value) {
  self->srbLayoutDescription = *value;
}
