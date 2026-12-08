//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qelapsedtimer.h>

//  QSGBatchRenderer::Renderer::RenderPassContext::RenderPassContext()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Renderer::RenderPassContext *ritual_ZN16QSGBatchRenderer8Renderer17RenderPassContextC1Ev() {
  return new QSGBatchRenderer::Renderer::RenderPassContext();
}

//  reads the data member bool
//      QSGBatchRenderer::Renderer::RenderPassContext::valid
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext5valid(
    QSGBatchRenderer::Renderer::RenderPassContext *self) {
  return self->valid;
}

//  writes the data member bool
//      QSGBatchRenderer::Renderer::RenderPassContext::valid
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext5valid(
    QSGBatchRenderer::Renderer::RenderPassContext *self,
    bool value) {
  self->valid = value;
}

//  reads the data member QElapsedTimer
//      QSGBatchRenderer::Renderer::RenderPassContext::timer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext5timer(
    QSGBatchRenderer::Renderer::RenderPassContext *self) {
  return &self->timer;
}

//  writes the data member QElapsedTimer
//      QSGBatchRenderer::Renderer::RenderPassContext::timer
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext5timer(
    QSGBatchRenderer::Renderer::RenderPassContext *self,
    const QElapsedTimer *value) {
  self->timer = *value;
}

//  reads the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timeRenderLists
extern "C" Q_DECL_EXPORT
quint64 ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext15timeRenderLists(
    QSGBatchRenderer::Renderer::RenderPassContext *self) {
  return self->timeRenderLists;
}

//  writes the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timeRenderLists
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext15timeRenderLists(
    QSGBatchRenderer::Renderer::RenderPassContext *self,
    quint64 value) {
  self->timeRenderLists = value;
}

//  reads the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareOpaque
extern "C" Q_DECL_EXPORT
quint64 ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext17timePrepareOpaque(
    QSGBatchRenderer::Renderer::RenderPassContext *self) {
  return self->timePrepareOpaque;
}

//  writes the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareOpaque
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext17timePrepareOpaque(
    QSGBatchRenderer::Renderer::RenderPassContext *self,
    quint64 value) {
  self->timePrepareOpaque = value;
}

//  reads the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareAlpha
extern "C" Q_DECL_EXPORT
quint64 ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext16timePrepareAlpha(
    QSGBatchRenderer::Renderer::RenderPassContext *self) {
  return self->timePrepareAlpha;
}

//  writes the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext16timePrepareAlpha(
    QSGBatchRenderer::Renderer::RenderPassContext *self,
    quint64 value) {
  self->timePrepareAlpha = value;
}

//  reads the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timeSorting
extern "C" Q_DECL_EXPORT
quint64 ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext11timeSorting(
    QSGBatchRenderer::Renderer::RenderPassContext *self) {
  return self->timeSorting;
}

//  writes the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timeSorting
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext11timeSorting(
    QSGBatchRenderer::Renderer::RenderPassContext *self,
    quint64 value) {
  self->timeSorting = value;
}

//  reads the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadOpaque
extern "C" Q_DECL_EXPORT
quint64 ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext16timeUploadOpaque(
    QSGBatchRenderer::Renderer::RenderPassContext *self) {
  return self->timeUploadOpaque;
}

//  writes the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadOpaque
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext16timeUploadOpaque(
    QSGBatchRenderer::Renderer::RenderPassContext *self,
    quint64 value) {
  self->timeUploadOpaque = value;
}

//  reads the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadAlpha
extern "C" Q_DECL_EXPORT
quint64 ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext15timeUploadAlpha(
    QSGBatchRenderer::Renderer::RenderPassContext *self) {
  return self->timeUploadAlpha;
}

//  writes the data member quint64
//      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext15timeUploadAlpha(
    QSGBatchRenderer::Renderer::RenderPassContext *self,
    quint64 value) {
  self->timeUploadAlpha = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGBatchRenderer::Renderer::RenderPassContext::~RenderPassContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer8Renderer17RenderPassContextD1Ev(
    QSGBatchRenderer::Renderer::RenderPassContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::Renderer::RenderPassContext, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_Renderer_RenderPassContext() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::Renderer::RenderPassContext>());
}
