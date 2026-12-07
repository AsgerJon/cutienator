//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qorientationsensor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qorientationsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOrientationReadingPrivate::QOrientationReadingPrivate()
extern "C" Q_DECL_EXPORT
QOrientationReadingPrivate *ritual_ZN26QOrientationReadingPrivateC1Ev() {
  return new QOrientationReadingPrivate();
}

//  QOrientationReadingPrivate::~QOrientationReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QOrientationReadingPrivateD1Ev(
    QOrientationReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QOrientationReadingPrivate::QOrientationReadingPrivate(const
//      QOrientationReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QOrientationReadingPrivate *ritual_ZN26QOrientationReadingPrivateC1ERKS_(
    const QOrientationReadingPrivate *other) {
  return new QOrientationReadingPrivate(*other);
}

//  reads the data member int QOrientationReadingPrivate::orientation
extern "C" Q_DECL_EXPORT
int ritual_get_26QOrientationReadingPrivate11orientation(
    QOrientationReadingPrivate *self) {
  return self->orientation;
}

//  writes the data member int QOrientationReadingPrivate::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_26QOrientationReadingPrivate11orientation(
    QOrientationReadingPrivate *self,
    int value) {
  self->orientation = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOrientationReadingPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOrientationReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QOrientationReadingPrivate>());
}
