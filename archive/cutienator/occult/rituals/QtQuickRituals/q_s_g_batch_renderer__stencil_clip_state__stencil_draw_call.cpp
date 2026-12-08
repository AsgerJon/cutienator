//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::StencilClipState::StencilDrawCall::~StencilDrawCall()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer16StencilClipState15StencilDrawCallD1Ev(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGBatchRenderer::StencilClipState::StencilDrawCall::StencilDrawCall()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::StencilClipState::StencilDrawCall *ritual_ZN16QSGBatchRenderer16StencilClipState15StencilDrawCallC1Ev() {
  return new QSGBatchRenderer::StencilClipState::StencilDrawCall();
}

//  QSGBatchRenderer::StencilClipState::StencilDrawCall::StencilDrawCall(cons
//      t QSGBatchRenderer::StencilClipState::StencilDrawCall &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::StencilClipState::StencilDrawCall *ritual_ZN16QSGBatchRenderer16StencilClipState15StencilDrawCallC1ERKS1_(
    const QSGBatchRenderer::StencilClipState::StencilDrawCall *other) {
  return new QSGBatchRenderer::StencilClipState::StencilDrawCall(*other);
}

//  reads the data member int
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::stencilRef
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall10stencilRef(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self) {
  return self->stencilRef;
}

//  writes the data member int
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::stencilRef
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall10stencilRef(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self,
    int value) {
  self->stencilRef = value;
}

//  reads the data member int
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::vertexCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall11vertexCount(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self) {
  return self->vertexCount;
}

//  writes the data member int
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::vertexCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall11vertexCount(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self,
    int value) {
  self->vertexCount = value;
}

//  reads the data member int
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall10indexCount(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self) {
  return self->indexCount;
}

//  writes the data member int
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall10indexCount(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self,
    int value) {
  self->indexCount = value;
}

//  reads the data member QRhiCommandBuffer::IndexFormat
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexFormat
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer::IndexFormat ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall11indexFormat(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self) {
  return self->indexFormat;
}

//  writes the data member QRhiCommandBuffer::IndexFormat
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::indexFormat
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall11indexFormat(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self,
    QRhiCommandBuffer::IndexFormat value) {
  self->indexFormat = value;
}

//  reads the data member quint32
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::vbufOffset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall10vbufOffset(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self) {
  return self->vbufOffset;
}

//  writes the data member quint32
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::vbufOffset
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall10vbufOffset(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self,
    quint32 value) {
  self->vbufOffset = value;
}

//  reads the data member quint32
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::ibufOffset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall10ibufOffset(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self) {
  return self->ibufOffset;
}

//  writes the data member quint32
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::ibufOffset
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall10ibufOffset(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self,
    quint32 value) {
  self->ibufOffset = value;
}

//  reads the data member quint32
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::ubufOffset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QSGBatchRenderer16StencilClipState15StencilDrawCall10ubufOffset(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self) {
  return self->ubufOffset;
}

//  writes the data member quint32
//      QSGBatchRenderer::StencilClipState::StencilDrawCall::ubufOffset
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer16StencilClipState15StencilDrawCall10ubufOffset(
    QSGBatchRenderer::StencilClipState::StencilDrawCall *self,
    quint32 value) {
  self->ubufOffset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::StencilClipState::StencilDrawCall, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_StencilClipState_StencilDrawCall() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::StencilClipState::StencilDrawCall>());
}
