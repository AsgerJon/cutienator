//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qhumiditysensor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qhumiditysensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHumidityReadingPrivate::QHumidityReadingPrivate()
extern "C" Q_DECL_EXPORT
QHumidityReadingPrivate *ritual_ZN23QHumidityReadingPrivateC1Ev() {
  return new QHumidityReadingPrivate();
}

//  QHumidityReadingPrivate::~QHumidityReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QHumidityReadingPrivateD1Ev(QHumidityReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHumidityReadingPrivate::QHumidityReadingPrivate(const
//      QHumidityReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QHumidityReadingPrivate *ritual_ZN23QHumidityReadingPrivateC1ERKS_(
    const QHumidityReadingPrivate *other) {
  return new QHumidityReadingPrivate(*other);
}

//  reads the data member qreal QHumidityReadingPrivate::relativeHumidity
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QHumidityReadingPrivate16relativeHumidity(
    QHumidityReadingPrivate *self) {
  return self->relativeHumidity;
}

//  writes the data member qreal QHumidityReadingPrivate::relativeHumidity
extern "C" Q_DECL_EXPORT
void ritual_set_23QHumidityReadingPrivate16relativeHumidity(
    QHumidityReadingPrivate *self,
    qreal value) {
  self->relativeHumidity = value;
}

//  reads the data member qreal QHumidityReadingPrivate::absoluteHumidity
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QHumidityReadingPrivate16absoluteHumidity(
    QHumidityReadingPrivate *self) {
  return self->absoluteHumidity;
}

//  writes the data member qreal QHumidityReadingPrivate::absoluteHumidity
extern "C" Q_DECL_EXPORT
void ritual_set_23QHumidityReadingPrivate16absoluteHumidity(
    QHumidityReadingPrivate *self,
    qreal value) {
  self->absoluteHumidity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHumidityReadingPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHumidityReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QHumidityReadingPrivate>());
}
