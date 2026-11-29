//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformscreen_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/qpa/qplatformscreen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPlatformScreenPrivate::~QPlatformScreenPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPlatformScreenPrivateD1Ev(QPlatformScreenPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlatformScreenPrivate::QPlatformScreenPrivate()
extern "C" Q_DECL_EXPORT
QPlatformScreenPrivate *ritual_ZN22QPlatformScreenPrivateC1Ev() {
  return new QPlatformScreenPrivate();
}

//  QPlatformScreenPrivate::QPlatformScreenPrivate(const
//      QPlatformScreenPrivate &other)
extern "C" Q_DECL_EXPORT
QPlatformScreenPrivate *ritual_ZN22QPlatformScreenPrivateC1ERKS_(
    const QPlatformScreenPrivate *other) {
  return new QPlatformScreenPrivate(*other);
}
