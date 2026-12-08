//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(metal) || defined(Q_QDOC)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi_platform.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiMetalCommandBufferNativeHandles::~QRhiMetalCommandBufferNativeHandles
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QRhiMetalCommandBufferNativeHandlesD1Ev(
    QRhiMetalCommandBufferNativeHandles *self) {
  delete self;
}

#endif  // QT_CONFIG(metal) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal) || defined(Q_QDOC)

//  QRhiMetalCommandBufferNativeHandles::QRhiMetalCommandBufferNativeHandles(
//      )
extern "C" Q_DECL_EXPORT
QRhiMetalCommandBufferNativeHandles *ritual_ZN35QRhiMetalCommandBufferNativeHandlesC1Ev() {
  return new QRhiMetalCommandBufferNativeHandles();
}

//  QRhiMetalCommandBufferNativeHandles::QRhiMetalCommandBufferNativeHandles(
//      const QRhiMetalCommandBufferNativeHandles &other)
extern "C" Q_DECL_EXPORT
QRhiMetalCommandBufferNativeHandles *ritual_ZN35QRhiMetalCommandBufferNativeHandlesC1ERKS_(
    const QRhiMetalCommandBufferNativeHandles *other) {
  return new QRhiMetalCommandBufferNativeHandles(*other);
}

//  reads the data member MTLCommandBuffer *
//      QRhiMetalCommandBufferNativeHandles::commandBuffer
extern "C" Q_DECL_EXPORT
MTLCommandBuffer *ritual_get_35QRhiMetalCommandBufferNativeHandles13commandBuffer(
    QRhiMetalCommandBufferNativeHandles *self) {
  return self->commandBuffer;
}

//  writes the data member MTLCommandBuffer *
//      QRhiMetalCommandBufferNativeHandles::commandBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_35QRhiMetalCommandBufferNativeHandles13commandBuffer(
    QRhiMetalCommandBufferNativeHandles *self,
    MTLCommandBuffer *value) {
  self->commandBuffer = value;
}

//  reads the data member MTLRenderCommandEncoder *
//      QRhiMetalCommandBufferNativeHandles::encoder
extern "C" Q_DECL_EXPORT
MTLRenderCommandEncoder *ritual_get_35QRhiMetalCommandBufferNativeHandles7encoder(
    QRhiMetalCommandBufferNativeHandles *self) {
  return self->encoder;
}

//  writes the data member MTLRenderCommandEncoder *
//      QRhiMetalCommandBufferNativeHandles::encoder
extern "C" Q_DECL_EXPORT
void ritual_set_35QRhiMetalCommandBufferNativeHandles7encoder(
    QRhiMetalCommandBufferNativeHandles *self,
    MTLRenderCommandEncoder *value) {
  self->encoder = value;
}

#endif  // QT_CONFIG(metal) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal) || defined(Q_QDOC)

//  the QMetaType of QRhiMetalCommandBufferNativeHandles, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiMetalCommandBufferNativeHandles() {
  return new QMetaType(QMetaType::fromType<QRhiMetalCommandBufferNativeHandles>());
}

#endif  // QT_CONFIG(metal) || defined(Q_QDOC)
