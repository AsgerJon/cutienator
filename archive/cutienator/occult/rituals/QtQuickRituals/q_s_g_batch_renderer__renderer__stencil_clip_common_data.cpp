//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshader.h>
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSGBatchRenderer::Renderer::StencilClipCommonData::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer8Renderer21StencilClipCommonData5resetEv(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self) {
  self->reset();
}

//  QSGBatchRenderer::Renderer::StencilClipCommonData::StencilClipCommonData(
//      )
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Renderer::StencilClipCommonData *ritual_ZN16QSGBatchRenderer8Renderer21StencilClipCommonDataC1Ev() {
  return new QSGBatchRenderer::Renderer::StencilClipCommonData();
}

//  reads the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::Renderer::StencilClipCommonData::replacePs
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData9replacePs(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self) {
  return self->replacePs;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::Renderer::StencilClipCommonData::replacePs
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData9replacePs(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self,
    QRhiGraphicsPipeline *value) {
  self->replacePs = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::Renderer::StencilClipCommonData::incrPs
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData6incrPs(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self) {
  return self->incrPs;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSGBatchRenderer::Renderer::StencilClipCommonData::incrPs
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData6incrPs(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self,
    QRhiGraphicsPipeline *value) {
  self->incrPs = value;
}

//  reads the data member QShader
//      QSGBatchRenderer::Renderer::StencilClipCommonData::vs
extern "C" Q_DECL_EXPORT
QShader *ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData2vs(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self) {
  return &self->vs;
}

//  writes the data member QShader
//      QSGBatchRenderer::Renderer::StencilClipCommonData::vs
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData2vs(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self,
    const QShader *value) {
  self->vs = *value;
}

//  reads the data member QShader
//      QSGBatchRenderer::Renderer::StencilClipCommonData::fs
extern "C" Q_DECL_EXPORT
QShader *ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData2fs(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self) {
  return &self->fs;
}

//  writes the data member QShader
//      QSGBatchRenderer::Renderer::StencilClipCommonData::fs
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData2fs(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self,
    const QShader *value) {
  self->fs = *value;
}

//  reads the data member QRhiVertexInputLayout
//      QSGBatchRenderer::Renderer::StencilClipCommonData::inputLayout
extern "C" Q_DECL_EXPORT
QRhiVertexInputLayout *ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData11inputLayout(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self) {
  return &self->inputLayout;
}

//  writes the data member QRhiVertexInputLayout
//      QSGBatchRenderer::Renderer::StencilClipCommonData::inputLayout
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData11inputLayout(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self,
    const QRhiVertexInputLayout *value) {
  self->inputLayout = *value;
}

//  reads the data member QRhiGraphicsPipeline::Topology
//      QSGBatchRenderer::Renderer::StencilClipCommonData::topology
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::Topology ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData8topology(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self) {
  return self->topology;
}

//  writes the data member QRhiGraphicsPipeline::Topology
//      QSGBatchRenderer::Renderer::StencilClipCommonData::topology
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData8topology(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self,
    QRhiGraphicsPipeline::Topology value) {
  self->topology = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGBatchRenderer::Renderer::StencilClipCommonData::~StencilClipCommonData
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer8Renderer21StencilClipCommonDataD1Ev(
    QSGBatchRenderer::Renderer::StencilClipCommonData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::Renderer::StencilClipCommonData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_Renderer_StencilClipCommonData() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::Renderer::StencilClipCommonData>());
}
