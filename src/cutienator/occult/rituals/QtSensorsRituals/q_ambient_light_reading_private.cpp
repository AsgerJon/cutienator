//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qambientlightsensor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/6.12.0/QtSensors/private/qambientlightsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAmbientLightReadingPrivate::QAmbientLightReadingPrivate()
extern "C" Q_DECL_EXPORT
QAmbientLightReadingPrivate *ritual_ZN27QAmbientLightReadingPrivateC1Ev() {
  return new QAmbientLightReadingPrivate();
}

//  QAmbientLightReadingPrivate::~QAmbientLightReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAmbientLightReadingPrivateD1Ev(
    QAmbientLightReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAmbientLightReadingPrivate::QAmbientLightReadingPrivate(const
//      QAmbientLightReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QAmbientLightReadingPrivate *ritual_ZN27QAmbientLightReadingPrivateC1ERKS_(
    const QAmbientLightReadingPrivate *other) {
  return new QAmbientLightReadingPrivate(*other);
}

//  reads the data member int QAmbientLightReadingPrivate::lightLevel
extern "C" Q_DECL_EXPORT
int ritual_get_27QAmbientLightReadingPrivate10lightLevel(
    QAmbientLightReadingPrivate *self) {
  return self->lightLevel;
}

//  writes the data member int QAmbientLightReadingPrivate::lightLevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QAmbientLightReadingPrivate10lightLevel(
    QAmbientLightReadingPrivate *self,
    int value) {
  self->lightLevel = value;
}
