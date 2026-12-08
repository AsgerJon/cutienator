//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformwindow_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  QPlatformWindowPrivate::QPlatformWindowPrivate()
extern "C" Q_DECL_EXPORT
QPlatformWindowPrivate *ritual_ZN22QPlatformWindowPrivateC1Ev() {
  return new QPlatformWindowPrivate();
}

//  reads the data member QRect QPlatformWindowPrivate::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_22QPlatformWindowPrivate4rect(
    QPlatformWindowPrivate *self) {
  return &self->rect;
}

//  writes the data member QRect QPlatformWindowPrivate::rect
extern "C" Q_DECL_EXPORT
void ritual_set_22QPlatformWindowPrivate4rect(
    QPlatformWindowPrivate *self,
    const QRect *value) {
  self->rect = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformWindowPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformWindowPrivate() {
  return new QMetaType(QMetaType::fromType<QPlatformWindowPrivate>());
}
