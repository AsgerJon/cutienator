//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qrhi_platform.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiNullNativeHandles::~QRhiNullNativeHandles()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRhiNullNativeHandlesD1Ev(QRhiNullNativeHandles *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiNullNativeHandles::QRhiNullNativeHandles()
extern "C" Q_DECL_EXPORT
QRhiNullNativeHandles *ritual_ZN21QRhiNullNativeHandlesC1Ev() {
  return new QRhiNullNativeHandles();
}

//  QRhiNullNativeHandles::QRhiNullNativeHandles(const QRhiNullNativeHandles
//      &other)
extern "C" Q_DECL_EXPORT
QRhiNullNativeHandles *ritual_ZN21QRhiNullNativeHandlesC1ERKS_(
    const QRhiNullNativeHandles *other) {
  return new QRhiNullNativeHandles(*other);
}
