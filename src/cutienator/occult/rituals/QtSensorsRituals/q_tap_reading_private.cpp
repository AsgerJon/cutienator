//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qtapsensor_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qtapsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTapReadingPrivate::QTapReadingPrivate()
extern "C" Q_DECL_EXPORT
QTapReadingPrivate *ritual_ZN18QTapReadingPrivateC1Ev() {
  return new QTapReadingPrivate();
}

//  QTapReadingPrivate::~QTapReadingPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTapReadingPrivateD1Ev(QTapReadingPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTapReadingPrivate::QTapReadingPrivate(const QTapReadingPrivate &other)
extern "C" Q_DECL_EXPORT
QTapReadingPrivate *ritual_ZN18QTapReadingPrivateC1ERKS_(
    const QTapReadingPrivate *other) {
  return new QTapReadingPrivate(*other);
}

//  reads the data member int QTapReadingPrivate::tapDirection
extern "C" Q_DECL_EXPORT
int ritual_get_18QTapReadingPrivate12tapDirection(QTapReadingPrivate *self) {
  return self->tapDirection;
}

//  writes the data member int QTapReadingPrivate::tapDirection
extern "C" Q_DECL_EXPORT
void ritual_set_18QTapReadingPrivate12tapDirection(
    QTapReadingPrivate *self,
    int value) {
  self->tapDirection = value;
}

//  reads the data member bool QTapReadingPrivate::doubleTap
extern "C" Q_DECL_EXPORT
bool ritual_get_18QTapReadingPrivate9doubleTap(QTapReadingPrivate *self) {
  return self->doubleTap;
}

//  writes the data member bool QTapReadingPrivate::doubleTap
extern "C" Q_DECL_EXPORT
void ritual_set_18QTapReadingPrivate9doubleTap(
    QTapReadingPrivate *self,
    bool value) {
  self->doubleTap = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTapReadingPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTapReadingPrivate() {
  return new QMetaType(QMetaType::fromType<QTapReadingPrivate>());
}
