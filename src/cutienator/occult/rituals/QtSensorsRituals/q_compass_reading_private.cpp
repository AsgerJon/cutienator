//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qcompass_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qcompass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCompassReadingPrivate::QCompassReadingPrivate()
extern "C" Q_DECL_EXPORT
QCompassReadingPrivate *ritual_ZN22QCompassReadingPrivateC1Ev() {
  return new QCompassReadingPrivate();
}

//  QCompassReadingPrivate::~QCompassReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QCompassReadingPrivateD1Ev(QCompassReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCompassReadingPrivate::QCompassReadingPrivate(const
//      QCompassReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QCompassReadingPrivate *ritual_ZN22QCompassReadingPrivateC1ERKS_(
    const QCompassReadingPrivate *other) {
  return new QCompassReadingPrivate(*other);
}

//  reads the data member qreal QCompassReadingPrivate::azimuth
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QCompassReadingPrivate7azimuth(
    QCompassReadingPrivate *self) {
  return self->azimuth;
}

//  writes the data member qreal QCompassReadingPrivate::azimuth
extern "C" Q_DECL_EXPORT
void ritual_set_22QCompassReadingPrivate7azimuth(
    QCompassReadingPrivate *self,
    qreal value) {
  self->azimuth = value;
}

//  reads the data member qreal QCompassReadingPrivate::calibrationLevel
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QCompassReadingPrivate16calibrationLevel(
    QCompassReadingPrivate *self) {
  return self->calibrationLevel;
}

//  writes the data member qreal QCompassReadingPrivate::calibrationLevel
extern "C" Q_DECL_EXPORT
void ritual_set_22QCompassReadingPrivate16calibrationLevel(
    QCompassReadingPrivate *self,
    qreal value) {
  self->calibrationLevel = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCompassReadingPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCompassReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QCompassReadingPrivate>());
}
