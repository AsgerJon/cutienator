//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qrotationsensor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qrotationsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRotationReadingPrivate::QRotationReadingPrivate()
extern "C" Q_DECL_EXPORT
QRotationReadingPrivate *ritual_ZN23QRotationReadingPrivateC1Ev() {
  return new QRotationReadingPrivate();
}

//  QRotationReadingPrivate::~QRotationReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRotationReadingPrivateD1Ev(QRotationReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRotationReadingPrivate::QRotationReadingPrivate(const
//      QRotationReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QRotationReadingPrivate *ritual_ZN23QRotationReadingPrivateC1ERKS_(
    const QRotationReadingPrivate *other) {
  return new QRotationReadingPrivate(*other);
}

//  reads the data member qreal QRotationReadingPrivate::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QRotationReadingPrivate1x(QRotationReadingPrivate *self) {
  return self->x;
}

//  writes the data member qreal QRotationReadingPrivate::x
extern "C" Q_DECL_EXPORT
void ritual_set_23QRotationReadingPrivate1x(
    QRotationReadingPrivate *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal QRotationReadingPrivate::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QRotationReadingPrivate1y(QRotationReadingPrivate *self) {
  return self->y;
}

//  writes the data member qreal QRotationReadingPrivate::y
extern "C" Q_DECL_EXPORT
void ritual_set_23QRotationReadingPrivate1y(
    QRotationReadingPrivate *self,
    qreal value) {
  self->y = value;
}

//  reads the data member qreal QRotationReadingPrivate::z
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QRotationReadingPrivate1z(QRotationReadingPrivate *self) {
  return self->z;
}

//  writes the data member qreal QRotationReadingPrivate::z
extern "C" Q_DECL_EXPORT
void ritual_set_23QRotationReadingPrivate1z(
    QRotationReadingPrivate *self,
    qreal value) {
  self->z = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRotationReadingPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRotationReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QRotationReadingPrivate>());
}
