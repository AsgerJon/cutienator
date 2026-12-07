//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qaccelerometer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qaccelerometer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAccelerometerReadingPrivate::QAccelerometerReadingPrivate()
extern "C" Q_DECL_EXPORT
QAccelerometerReadingPrivate *ritual_ZN28QAccelerometerReadingPrivateC1Ev() {
  return new QAccelerometerReadingPrivate();
}

//  QAccelerometerReadingPrivate::~QAccelerometerReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QAccelerometerReadingPrivateD1Ev(
    QAccelerometerReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAccelerometerReadingPrivate::QAccelerometerReadingPrivate(const
//      QAccelerometerReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QAccelerometerReadingPrivate *ritual_ZN28QAccelerometerReadingPrivateC1ERKS_(
    const QAccelerometerReadingPrivate *other) {
  return new QAccelerometerReadingPrivate(*other);
}

//  reads the data member qreal QAccelerometerReadingPrivate::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_28QAccelerometerReadingPrivate1x(
    QAccelerometerReadingPrivate *self) {
  return self->x;
}

//  writes the data member qreal QAccelerometerReadingPrivate::x
extern "C" Q_DECL_EXPORT
void ritual_set_28QAccelerometerReadingPrivate1x(
    QAccelerometerReadingPrivate *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal QAccelerometerReadingPrivate::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_28QAccelerometerReadingPrivate1y(
    QAccelerometerReadingPrivate *self) {
  return self->y;
}

//  writes the data member qreal QAccelerometerReadingPrivate::y
extern "C" Q_DECL_EXPORT
void ritual_set_28QAccelerometerReadingPrivate1y(
    QAccelerometerReadingPrivate *self,
    qreal value) {
  self->y = value;
}

//  reads the data member qreal QAccelerometerReadingPrivate::z
extern "C" Q_DECL_EXPORT
qreal ritual_get_28QAccelerometerReadingPrivate1z(
    QAccelerometerReadingPrivate *self) {
  return self->z;
}

//  writes the data member qreal QAccelerometerReadingPrivate::z
extern "C" Q_DECL_EXPORT
void ritual_set_28QAccelerometerReadingPrivate1z(
    QAccelerometerReadingPrivate *self,
    qreal value) {
  self->z = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAccelerometerReadingPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccelerometerReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QAccelerometerReadingPrivate>());
}
