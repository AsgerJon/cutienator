//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::RenderPassState::~RenderPassState()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer15RenderPassStateD1Ev(
    QSGBatchRenderer::RenderPassState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/rhi/qrhi.h>
#include <QtGui/qcolor.h>

//  QSGBatchRenderer::RenderPassState::RenderPassState()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RenderPassState *ritual_ZN16QSGBatchRenderer15RenderPassStateC1Ev() {
  return new QSGBatchRenderer::RenderPassState();
}

//  QSGBatchRenderer::RenderPassState::RenderPassState(const
//      QSGBatchRenderer::RenderPassState &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RenderPassState *ritual_ZN16QSGBatchRenderer15RenderPassStateC1ERKS0_(
    const QSGBatchRenderer::RenderPassState *other) {
  return new QSGBatchRenderer::RenderPassState(*other);
}

//  reads the data member QRhiViewport
//      QSGBatchRenderer::RenderPassState::viewport
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_get_16QSGBatchRenderer15RenderPassState8viewport(
    QSGBatchRenderer::RenderPassState *self) {
  return &self->viewport;
}

//  writes the data member QRhiViewport
//      QSGBatchRenderer::RenderPassState::viewport
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer15RenderPassState8viewport(
    QSGBatchRenderer::RenderPassState *self,
    const QRhiViewport *value) {
  self->viewport = *value;
}

//  reads the data member QColor
//      QSGBatchRenderer::RenderPassState::clearColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_16QSGBatchRenderer15RenderPassState10clearColor(
    QSGBatchRenderer::RenderPassState *self) {
  return &self->clearColor;
}

//  writes the data member QColor
//      QSGBatchRenderer::RenderPassState::clearColor
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer15RenderPassState10clearColor(
    QSGBatchRenderer::RenderPassState *self,
    const QColor *value) {
  self->clearColor = *value;
}

//  reads the data member QRhiDepthStencilClearValue
//      QSGBatchRenderer::RenderPassState::dsClear
extern "C" Q_DECL_EXPORT
QRhiDepthStencilClearValue *ritual_get_16QSGBatchRenderer15RenderPassState7dsClear(
    QSGBatchRenderer::RenderPassState *self) {
  return &self->dsClear;
}

//  writes the data member QRhiDepthStencilClearValue
//      QSGBatchRenderer::RenderPassState::dsClear
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer15RenderPassState7dsClear(
    QSGBatchRenderer::RenderPassState *self,
    const QRhiDepthStencilClearValue *value) {
  self->dsClear = *value;
}

//  reads the data member bool QSGBatchRenderer::RenderPassState::viewportSet
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSGBatchRenderer15RenderPassState11viewportSet(
    QSGBatchRenderer::RenderPassState *self) {
  return self->viewportSet;
}

//  writes the data member bool
//      QSGBatchRenderer::RenderPassState::viewportSet
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer15RenderPassState11viewportSet(
    QSGBatchRenderer::RenderPassState *self,
    bool value) {
  self->viewportSet = value;
}

//  reads the data member bool QSGBatchRenderer::RenderPassState::scissorSet
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSGBatchRenderer15RenderPassState10scissorSet(
    QSGBatchRenderer::RenderPassState *self) {
  return self->scissorSet;
}

//  writes the data member bool QSGBatchRenderer::RenderPassState::scissorSet
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer15RenderPassState10scissorSet(
    QSGBatchRenderer::RenderPassState *self,
    bool value) {
  self->scissorSet = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::RenderPassState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_RenderPassState() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::RenderPassState>());
}
