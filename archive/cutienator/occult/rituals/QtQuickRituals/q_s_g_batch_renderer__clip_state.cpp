//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSGBatchRenderer::ClipState::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer9ClipState5resetEv(
    QSGBatchRenderer::ClipState *self) {
  self->reset();
}

//  QSGBatchRenderer::ClipState::~ClipState()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer9ClipStateD1Ev(
    QSGBatchRenderer::ClipState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/rhi/qrhi.h>

//  QSGBatchRenderer::ClipState::ClipState()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::ClipState *ritual_ZN16QSGBatchRenderer9ClipStateC1Ev() {
  return new QSGBatchRenderer::ClipState();
}

//  QSGBatchRenderer::ClipState::ClipState(const QSGBatchRenderer::ClipState
//      &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::ClipState *ritual_ZN16QSGBatchRenderer9ClipStateC1ERKS0_(
    const QSGBatchRenderer::ClipState *other) {
  return new QSGBatchRenderer::ClipState(*other);
}

//  reads the data member const QSGClipNode *
//      QSGBatchRenderer::ClipState::clipList
extern "C" Q_DECL_EXPORT
const QSGClipNode *ritual_get_16QSGBatchRenderer9ClipState8clipList(
    QSGBatchRenderer::ClipState *self) {
  return self->clipList;
}

//  writes the data member const QSGClipNode *
//      QSGBatchRenderer::ClipState::clipList
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer9ClipState8clipList(
    QSGBatchRenderer::ClipState *self,
    const QSGClipNode *value) {
  self->clipList = value;
}

//  reads the data member ClipType QSGBatchRenderer::ClipState::type
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer9ClipState4type(
    QSGBatchRenderer::ClipState *self) {
  return static_cast<int>(self->type.toInt());
}

//  writes the data member ClipType QSGBatchRenderer::ClipState::type
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer9ClipState4type(
    QSGBatchRenderer::ClipState *self,
    int value) {
  self->type = QFlags<QSGBatchRenderer::ClipState::ClipTypeBit>::fromInt(value);
}

//  reads the data member QRhiScissor QSGBatchRenderer::ClipState::scissor
extern "C" Q_DECL_EXPORT
QRhiScissor *ritual_get_16QSGBatchRenderer9ClipState7scissor(
    QSGBatchRenderer::ClipState *self) {
  return &self->scissor;
}

//  writes the data member QRhiScissor QSGBatchRenderer::ClipState::scissor
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer9ClipState7scissor(
    QSGBatchRenderer::ClipState *self,
    const QRhiScissor *value) {
  self->scissor = *value;
}

//  reads the data member int QSGBatchRenderer::ClipState::stencilRef
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer9ClipState10stencilRef(
    QSGBatchRenderer::ClipState *self) {
  return self->stencilRef;
}

//  writes the data member int QSGBatchRenderer::ClipState::stencilRef
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer9ClipState10stencilRef(
    QSGBatchRenderer::ClipState *self,
    int value) {
  self->stencilRef = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::ClipState, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_ClipState() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::ClipState>());
}
