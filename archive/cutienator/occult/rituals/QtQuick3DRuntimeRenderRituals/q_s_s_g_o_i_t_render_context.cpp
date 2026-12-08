//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSSGOITRenderContext::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGOITRenderContext5resetEv(QSSGOITRenderContext *self) {
  self->reset();
}

//  QSSGOITRenderContext::~QSSGOITRenderContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGOITRenderContextD1Ev(QSSGOITRenderContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGOITRenderContext::QSSGOITRenderContext()
extern "C" Q_DECL_EXPORT
QSSGOITRenderContext *ritual_ZN20QSSGOITRenderContextC1Ev() {
  return new QSSGOITRenderContext();
}

//  QSSGOITRenderContext::QSSGOITRenderContext(const QSSGOITRenderContext
//      &other)
extern "C" Q_DECL_EXPORT
QSSGOITRenderContext *ritual_ZN20QSSGOITRenderContextC1ERKS_(
    const QSSGOITRenderContext *other) {
  return new QSSGOITRenderContext(*other);
}

//  reads the data member QRhiTextureRenderTarget *
//      QSSGOITRenderContext::oitRenderTarget
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_get_20QSSGOITRenderContext15oitRenderTarget(
    QSSGOITRenderContext *self) {
  return self->oitRenderTarget;
}

//  writes the data member QRhiTextureRenderTarget *
//      QSSGOITRenderContext::oitRenderTarget
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGOITRenderContext15oitRenderTarget(
    QSSGOITRenderContext *self,
    QRhiTextureRenderTarget *value) {
  self->oitRenderTarget = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QSSGOITRenderContext::renderPassDescriptor
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_20QSSGOITRenderContext20renderPassDescriptor(
    QSSGOITRenderContext *self) {
  return self->renderPassDescriptor;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QSSGOITRenderContext::renderPassDescriptor
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGOITRenderContext20renderPassDescriptor(
    QSSGOITRenderContext *self,
    QRhiRenderPassDescriptor *value) {
  self->renderPassDescriptor = value;
}

//  reads the data member QRhiTexture * QSSGOITRenderContext::copyTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_20QSSGOITRenderContext11copyTexture(
    QSSGOITRenderContext *self) {
  return self->copyTexture;
}

//  writes the data member QRhiTexture * QSSGOITRenderContext::copyTexture
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGOITRenderContext11copyTexture(
    QSSGOITRenderContext *self,
    QRhiTexture *value) {
  self->copyTexture = value;
}

//  reads the data member QRhiBuffer * QSSGOITRenderContext::aBuffer
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_20QSSGOITRenderContext7aBuffer(
    QSSGOITRenderContext *self) {
  return self->aBuffer;
}

//  writes the data member QRhiBuffer * QSSGOITRenderContext::aBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGOITRenderContext7aBuffer(
    QSSGOITRenderContext *self,
    QRhiBuffer *value) {
  self->aBuffer = value;
}

//  reads the data member QRhiBuffer * QSSGOITRenderContext::auxBuffer
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_20QSSGOITRenderContext9auxBuffer(
    QSSGOITRenderContext *self) {
  return self->auxBuffer;
}

//  writes the data member QRhiBuffer * QSSGOITRenderContext::auxBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGOITRenderContext9auxBuffer(
    QSSGOITRenderContext *self,
    QRhiBuffer *value) {
  self->auxBuffer = value;
}

//  reads the data member QRhiBuffer * QSSGOITRenderContext::counterBuffer
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_20QSSGOITRenderContext13counterBuffer(
    QSSGOITRenderContext *self) {
  return self->counterBuffer;
}

//  writes the data member QRhiBuffer * QSSGOITRenderContext::counterBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGOITRenderContext13counterBuffer(
    QSSGOITRenderContext *self,
    QRhiBuffer *value) {
  self->counterBuffer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGOITRenderContext, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGOITRenderContext() {
  return new QMetaType(QMetaType::fromType<QSSGOITRenderContext>());
}
