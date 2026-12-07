//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qmagnetometer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qmagnetometer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMagnetometerReadingPrivate::QMagnetometerReadingPrivate()
extern "C" Q_DECL_EXPORT
QMagnetometerReadingPrivate *ritual_ZN27QMagnetometerReadingPrivateC1Ev() {
  return new QMagnetometerReadingPrivate();
}

//  QMagnetometerReadingPrivate::~QMagnetometerReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QMagnetometerReadingPrivateD1Ev(
    QMagnetometerReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMagnetometerReadingPrivate::QMagnetometerReadingPrivate(const
//      QMagnetometerReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QMagnetometerReadingPrivate *ritual_ZN27QMagnetometerReadingPrivateC1ERKS_(
    const QMagnetometerReadingPrivate *other) {
  return new QMagnetometerReadingPrivate(*other);
}

//  reads the data member qreal QMagnetometerReadingPrivate::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QMagnetometerReadingPrivate1x(
    QMagnetometerReadingPrivate *self) {
  return self->x;
}

//  writes the data member qreal QMagnetometerReadingPrivate::x
extern "C" Q_DECL_EXPORT
void ritual_set_27QMagnetometerReadingPrivate1x(
    QMagnetometerReadingPrivate *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal QMagnetometerReadingPrivate::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QMagnetometerReadingPrivate1y(
    QMagnetometerReadingPrivate *self) {
  return self->y;
}

//  writes the data member qreal QMagnetometerReadingPrivate::y
extern "C" Q_DECL_EXPORT
void ritual_set_27QMagnetometerReadingPrivate1y(
    QMagnetometerReadingPrivate *self,
    qreal value) {
  self->y = value;
}

//  reads the data member qreal QMagnetometerReadingPrivate::z
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QMagnetometerReadingPrivate1z(
    QMagnetometerReadingPrivate *self) {
  return self->z;
}

//  writes the data member qreal QMagnetometerReadingPrivate::z
extern "C" Q_DECL_EXPORT
void ritual_set_27QMagnetometerReadingPrivate1z(
    QMagnetometerReadingPrivate *self,
    qreal value) {
  self->z = value;
}

//  reads the data member qreal QMagnetometerReadingPrivate::calibrationLevel
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QMagnetometerReadingPrivate16calibrationLevel(
    QMagnetometerReadingPrivate *self) {
  return self->calibrationLevel;
}

//  writes the data member qreal
//      QMagnetometerReadingPrivate::calibrationLevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QMagnetometerReadingPrivate16calibrationLevel(
    QMagnetometerReadingPrivate *self,
    qreal value) {
  self->calibrationLevel = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMagnetometerReadingPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMagnetometerReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QMagnetometerReadingPrivate>());
}
