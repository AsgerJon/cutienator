//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qlidsensor_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qlidsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLidReadingPrivate::QLidReadingPrivate()
extern "C" Q_DECL_EXPORT
QLidReadingPrivate *ritual_ZN18QLidReadingPrivateC1Ev() {
  return new QLidReadingPrivate();
}

//  QLidReadingPrivate::~QLidReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QLidReadingPrivateD1Ev(QLidReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLidReadingPrivate::QLidReadingPrivate(const QLidReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QLidReadingPrivate *ritual_ZN18QLidReadingPrivateC1ERKS_(
    const QLidReadingPrivate *other) {
  return new QLidReadingPrivate(*other);
}

//  reads the data member bool QLidReadingPrivate::backLidClosed
extern "C" Q_DECL_EXPORT
bool ritual_get_18QLidReadingPrivate13backLidClosed(
    QLidReadingPrivate *self) {
  return self->backLidClosed;
}

//  writes the data member bool QLidReadingPrivate::backLidClosed
extern "C" Q_DECL_EXPORT
void ritual_set_18QLidReadingPrivate13backLidClosed(
    QLidReadingPrivate *self,
    bool value) {
  self->backLidClosed = value;
}

//  reads the data member bool QLidReadingPrivate::frontLidClosed
extern "C" Q_DECL_EXPORT
bool ritual_get_18QLidReadingPrivate14frontLidClosed(
    QLidReadingPrivate *self) {
  return self->frontLidClosed;
}

//  writes the data member bool QLidReadingPrivate::frontLidClosed
extern "C" Q_DECL_EXPORT
void ritual_set_18QLidReadingPrivate14frontLidClosed(
    QLidReadingPrivate *self,
    bool value) {
  self->frontLidClosed = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLidReadingPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLidReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QLidReadingPrivate>());
}
