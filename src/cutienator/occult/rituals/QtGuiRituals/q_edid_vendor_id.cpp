//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qedidvendortable_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qedidvendortable_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QEdidVendorId::~QEdidVendorId()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QEdidVendorIdD1Ev(QEdidVendorId *self) {
  delete self;
}

#endif  // (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))

//  QEdidVendorId::QEdidVendorId(const QEdidVendorId &other)
extern "C" Q_DECL_EXPORT
QEdidVendorId *ritual_ZN13QEdidVendorIdC1ERKS_(const QEdidVendorId *other) {
  return new QEdidVendorId(*other);
}

#endif  // (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))
