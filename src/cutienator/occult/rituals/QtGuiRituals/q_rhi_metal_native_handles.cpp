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

//  QRhiMetalNativeHandles::~QRhiMetalNativeHandles()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRhiMetalNativeHandlesD1Ev(QRhiMetalNativeHandles *self) {
  delete self;
}

#endif  // QT_CONFIG(metal) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal) || defined(Q_QDOC)

//  QRhiMetalNativeHandles::QRhiMetalNativeHandles()
extern "C" Q_DECL_EXPORT
QRhiMetalNativeHandles *ritual_ZN22QRhiMetalNativeHandlesC1Ev() {
  return new QRhiMetalNativeHandles();
}

//  QRhiMetalNativeHandles::QRhiMetalNativeHandles(const
//      QRhiMetalNativeHandles &other)
extern "C" Q_DECL_EXPORT
QRhiMetalNativeHandles *ritual_ZN22QRhiMetalNativeHandlesC1ERKS_(
    const QRhiMetalNativeHandles *other) {
  return new QRhiMetalNativeHandles(*other);
}

//  reads the data member MTLDevice * QRhiMetalNativeHandles::dev
extern "C" Q_DECL_EXPORT
MTLDevice *ritual_get_22QRhiMetalNativeHandles3dev(
    QRhiMetalNativeHandles *self) {
  return self->dev;
}

//  writes the data member MTLDevice * QRhiMetalNativeHandles::dev
extern "C" Q_DECL_EXPORT
void ritual_set_22QRhiMetalNativeHandles3dev(
    QRhiMetalNativeHandles *self,
    MTLDevice *value) {
  self->dev = value;
}

//  reads the data member MTLCommandQueue * QRhiMetalNativeHandles::cmdQueue
extern "C" Q_DECL_EXPORT
MTLCommandQueue *ritual_get_22QRhiMetalNativeHandles8cmdQueue(
    QRhiMetalNativeHandles *self) {
  return self->cmdQueue;
}

//  writes the data member MTLCommandQueue * QRhiMetalNativeHandles::cmdQueue
extern "C" Q_DECL_EXPORT
void ritual_set_22QRhiMetalNativeHandles8cmdQueue(
    QRhiMetalNativeHandles *self,
    MTLCommandQueue *value) {
  self->cmdQueue = value;
}

#endif  // QT_CONFIG(metal) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal) || defined(Q_QDOC)

//  the QMetaType of QRhiMetalNativeHandles, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiMetalNativeHandles() {
  return new QMetaType(QMetaType::fromType<QRhiMetalNativeHandles>());
}

#endif  // QT_CONFIG(metal) || defined(Q_QDOC)
