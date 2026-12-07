//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformscreen_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformscreen_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qscreen.h>

//  reads the data member QPointer<QScreen> QPlatformScreenPrivate::screen
extern "C" Q_DECL_EXPORT
QScreen *ritual_get_22QPlatformScreenPrivate6screen(
    QPlatformScreenPrivate *self) {
  return (self->screen).data();
}

//  writes the data member QPointer<QScreen> QPlatformScreenPrivate::screen
extern "C" Q_DECL_EXPORT
void ritual_set_22QPlatformScreenPrivate6screen(
    QPlatformScreenPrivate *self,
    QScreen *value) {
  self->screen = QPointer<QScreen>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformScreenPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformScreenPrivate() {
  return new QMetaType(QMetaType::fromType<QPlatformScreenPrivate>());
}
