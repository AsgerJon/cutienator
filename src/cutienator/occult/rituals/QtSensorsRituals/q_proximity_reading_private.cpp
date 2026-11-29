//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qproximitysensor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/6.12.0/QtSensors/private/qproximitysensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QProximityReadingPrivate::QProximityReadingPrivate()
extern "C" Q_DECL_EXPORT
QProximityReadingPrivate *ritual_ZN24QProximityReadingPrivateC1Ev() {
  return new QProximityReadingPrivate();
}

//  QProximityReadingPrivate::~QProximityReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QProximityReadingPrivateD1Ev(
    QProximityReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QProximityReadingPrivate::QProximityReadingPrivate(const
//      QProximityReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QProximityReadingPrivate *ritual_ZN24QProximityReadingPrivateC1ERKS_(
    const QProximityReadingPrivate *other) {
  return new QProximityReadingPrivate(*other);
}

//  reads the data member bool QProximityReadingPrivate::close
extern "C" Q_DECL_EXPORT
bool ritual_get_24QProximityReadingPrivate5close(
    QProximityReadingPrivate *self) {
  return self->close;
}

//  writes the data member bool QProximityReadingPrivate::close
extern "C" Q_DECL_EXPORT
void ritual_set_24QProximityReadingPrivate5close(
    QProximityReadingPrivate *self,
    bool value) {
  self->close = value;
}
