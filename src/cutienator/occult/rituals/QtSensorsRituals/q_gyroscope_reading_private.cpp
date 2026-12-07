//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qgyroscope_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qgyroscope_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGyroscopeReadingPrivate::QGyroscopeReadingPrivate()
extern "C" Q_DECL_EXPORT
QGyroscopeReadingPrivate *ritual_ZN24QGyroscopeReadingPrivateC1Ev() {
  return new QGyroscopeReadingPrivate();
}

//  QGyroscopeReadingPrivate::~QGyroscopeReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGyroscopeReadingPrivateD1Ev(
    QGyroscopeReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGyroscopeReadingPrivate::QGyroscopeReadingPrivate(const
//      QGyroscopeReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QGyroscopeReadingPrivate *ritual_ZN24QGyroscopeReadingPrivateC1ERKS_(
    const QGyroscopeReadingPrivate *other) {
  return new QGyroscopeReadingPrivate(*other);
}

//  reads the data member qreal QGyroscopeReadingPrivate::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_24QGyroscopeReadingPrivate1x(
    QGyroscopeReadingPrivate *self) {
  return self->x;
}

//  writes the data member qreal QGyroscopeReadingPrivate::x
extern "C" Q_DECL_EXPORT
void ritual_set_24QGyroscopeReadingPrivate1x(
    QGyroscopeReadingPrivate *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal QGyroscopeReadingPrivate::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_24QGyroscopeReadingPrivate1y(
    QGyroscopeReadingPrivate *self) {
  return self->y;
}

//  writes the data member qreal QGyroscopeReadingPrivate::y
extern "C" Q_DECL_EXPORT
void ritual_set_24QGyroscopeReadingPrivate1y(
    QGyroscopeReadingPrivate *self,
    qreal value) {
  self->y = value;
}

//  reads the data member qreal QGyroscopeReadingPrivate::z
extern "C" Q_DECL_EXPORT
qreal ritual_get_24QGyroscopeReadingPrivate1z(
    QGyroscopeReadingPrivate *self) {
  return self->z;
}

//  writes the data member qreal QGyroscopeReadingPrivate::z
extern "C" Q_DECL_EXPORT
void ritual_set_24QGyroscopeReadingPrivate1z(
    QGyroscopeReadingPrivate *self,
    qreal value) {
  self->z = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGyroscopeReadingPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGyroscopeReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QGyroscopeReadingPrivate>());
}
