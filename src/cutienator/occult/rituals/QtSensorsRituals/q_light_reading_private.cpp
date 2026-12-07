//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qlightsensor_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qlightsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLightReadingPrivate::QLightReadingPrivate()
extern "C" Q_DECL_EXPORT
QLightReadingPrivate *ritual_ZN20QLightReadingPrivateC1Ev() {
  return new QLightReadingPrivate();
}

//  QLightReadingPrivate::~QLightReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QLightReadingPrivateD1Ev(QLightReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLightReadingPrivate::QLightReadingPrivate(const QLightReadingPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QLightReadingPrivate *ritual_ZN20QLightReadingPrivateC1ERKS_(
    const QLightReadingPrivate *other) {
  return new QLightReadingPrivate(*other);
}

//  reads the data member qreal QLightReadingPrivate::lux
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QLightReadingPrivate3lux(QLightReadingPrivate *self) {
  return self->lux;
}

//  writes the data member qreal QLightReadingPrivate::lux
extern "C" Q_DECL_EXPORT
void ritual_set_20QLightReadingPrivate3lux(
    QLightReadingPrivate *self,
    qreal value) {
  self->lux = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLightReadingPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLightReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QLightReadingPrivate>());
}
