//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qedidvendortable_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qedidvendortable_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))

//  the QMetaType of QEdidVendorId, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEdidVendorId() {
  return new QMetaType(QMetaType::fromType<QEdidVendorId>());
}

#endif  // (QT_CONFIG(eglfs) || QT_CONFIG(xcb) || QT_CONFIG(direct2d) || defined(Q_OS_WIN))
