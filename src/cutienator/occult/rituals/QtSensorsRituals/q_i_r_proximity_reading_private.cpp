//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qirproximitysensor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qirproximitysensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QIRProximityReadingPrivate::QIRProximityReadingPrivate()
extern "C" Q_DECL_EXPORT
QIRProximityReadingPrivate *ritual_ZN26QIRProximityReadingPrivateC1Ev() {
  return new QIRProximityReadingPrivate();
}

//  QIRProximityReadingPrivate::~QIRProximityReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QIRProximityReadingPrivateD1Ev(
    QIRProximityReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QIRProximityReadingPrivate::QIRProximityReadingPrivate(const
//      QIRProximityReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QIRProximityReadingPrivate *ritual_ZN26QIRProximityReadingPrivateC1ERKS_(
    const QIRProximityReadingPrivate *other) {
  return new QIRProximityReadingPrivate(*other);
}

//  reads the data member qreal QIRProximityReadingPrivate::reflectance
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QIRProximityReadingPrivate11reflectance(
    QIRProximityReadingPrivate *self) {
  return self->reflectance;
}

//  writes the data member qreal QIRProximityReadingPrivate::reflectance
extern "C" Q_DECL_EXPORT
void ritual_set_26QIRProximityReadingPrivate11reflectance(
    QIRProximityReadingPrivate *self,
    qreal value) {
  self->reflectance = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QIRProximityReadingPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIRProximityReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QIRProximityReadingPrivate>());
}
