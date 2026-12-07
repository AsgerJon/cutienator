//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::StencilClipState::StencilClipState()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::StencilClipState *ritual_ZN16QSGBatchRenderer16StencilClipStateC1Ev() {
  return new QSGBatchRenderer::StencilClipState();
}

//  void QSGBatchRenderer::StencilClipState::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer16StencilClipState5resetEv(
    QSGBatchRenderer::StencilClipState *self) {
  self->reset();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool
//      QSGBatchRenderer::StencilClipState::updateStencilBuffer
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSGBatchRenderer16StencilClipState19updateStencilBuffer(
    QSGBatchRenderer::StencilClipState *self) {
  return self->updateStencilBuffer;
}

//  writes the data member bool
//      QSGBatchRenderer::StencilClipState::updateStencilBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState19updateStencilBuffer(
    QSGBatchRenderer::StencilClipState *self,
    bool value) {
  self->updateStencilBuffer = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSGBatchRenderer::StencilClipState::srb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_16QSGBatchRenderer16StencilClipState3srb(
    QSGBatchRenderer::StencilClipState *self) {
  return self->srb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSGBatchRenderer::StencilClipState::srb
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState3srb(
    QSGBatchRenderer::StencilClipState *self,
    QRhiShaderResourceBindings *value) {
  self->srb = value;
}

//  reads the data member QRhiBuffer *
//      QSGBatchRenderer::StencilClipState::vbuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_16QSGBatchRenderer16StencilClipState4vbuf(
    QSGBatchRenderer::StencilClipState *self) {
  return self->vbuf;
}

//  writes the data member QRhiBuffer *
//      QSGBatchRenderer::StencilClipState::vbuf
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState4vbuf(
    QSGBatchRenderer::StencilClipState *self,
    QRhiBuffer *value) {
  self->vbuf = value;
}

//  reads the data member QRhiBuffer *
//      QSGBatchRenderer::StencilClipState::ibuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_16QSGBatchRenderer16StencilClipState4ibuf(
    QSGBatchRenderer::StencilClipState *self) {
  return self->ibuf;
}

//  writes the data member QRhiBuffer *
//      QSGBatchRenderer::StencilClipState::ibuf
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState4ibuf(
    QSGBatchRenderer::StencilClipState *self,
    QRhiBuffer *value) {
  self->ibuf = value;
}

//  reads the data member QRhiBuffer *
//      QSGBatchRenderer::StencilClipState::ubuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_16QSGBatchRenderer16StencilClipState4ubuf(
    QSGBatchRenderer::StencilClipState *self) {
  return self->ubuf;
}

//  writes the data member QRhiBuffer *
//      QSGBatchRenderer::StencilClipState::ubuf
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState4ubuf(
    QSGBatchRenderer::StencilClipState *self,
    QRhiBuffer *value) {
  self->ubuf = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::StencilClipState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_StencilClipState() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::StencilClipState>());
}
