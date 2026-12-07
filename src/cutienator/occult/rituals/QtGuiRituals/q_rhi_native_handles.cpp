//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiNativeHandles::~QRhiNativeHandles()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QRhiNativeHandlesD1Ev(QRhiNativeHandles *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiNativeHandles::QRhiNativeHandles()
extern "C" Q_DECL_EXPORT
QRhiNativeHandles *ritual_ZN17QRhiNativeHandlesC1Ev() {
  return new QRhiNativeHandles();
}

//  QRhiNativeHandles::QRhiNativeHandles(const QRhiNativeHandles &other)
extern "C" Q_DECL_EXPORT
QRhiNativeHandles *ritual_ZN17QRhiNativeHandlesC1ERKS_(
    const QRhiNativeHandles *other) {
  return new QRhiNativeHandles(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiNativeHandles, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiNativeHandles() {
  return new QMetaType(QMetaType::fromType<QRhiNativeHandles>());
}
