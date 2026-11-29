//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qcanbusdevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSerialBus/qcanbusdevice.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/6.12.0/QtSerialBus/private/qcanbusdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCanBusDevice *QCanBusDevicePrivate::q_func()
extern "C" Q_DECL_EXPORT
QCanBusDevice *ritual_ZN20QCanBusDevicePrivate6q_funcEv(
    QCanBusDevicePrivate *self) {
  return self->q_func();
}

//  const QCanBusDevice *QCanBusDevicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCanBusDevice *ritual_ZNK20QCanBusDevicePrivate6q_funcEv(
    const QCanBusDevicePrivate *self) {
  return self->q_func();
}

//  QCanBusDevicePrivate::QCanBusDevicePrivate()
extern "C" Q_DECL_EXPORT
QCanBusDevicePrivate *ritual_ZN20QCanBusDevicePrivateC1Ev() {
  return new QCanBusDevicePrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtSerialBus/qcanbusframe.h>
#include <QtCore/qlist.h>

//  reads the data member QCanBusDevice::CanBusError
//      QCanBusDevicePrivate::lastError
extern "C" Q_DECL_EXPORT
QCanBusDevice::CanBusError ritual_get_20QCanBusDevicePrivate9lastError(
    QCanBusDevicePrivate *self) {
  return self->lastError;
}

//  writes the data member QCanBusDevice::CanBusError
//      QCanBusDevicePrivate::lastError
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate9lastError(
    QCanBusDevicePrivate *self,
    QCanBusDevice::CanBusError value) {
  self->lastError = value;
}

//  reads the data member QCanBusDevice::CanBusDeviceState
//      QCanBusDevicePrivate::state
extern "C" Q_DECL_EXPORT
QCanBusDevice::CanBusDeviceState ritual_get_20QCanBusDevicePrivate5state(
    QCanBusDevicePrivate *self) {
  return self->state;
}

//  writes the data member QCanBusDevice::CanBusDeviceState
//      QCanBusDevicePrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate5state(
    QCanBusDevicePrivate *self,
    QCanBusDevice::CanBusDeviceState value) {
  self->state = value;
}

//  reads the data member QString QCanBusDevicePrivate::errorText
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QCanBusDevicePrivate9errorText(
    QCanBusDevicePrivate *self) {
  return new QString(self->errorText);
}

//  writes the data member QString QCanBusDevicePrivate::errorText
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate9errorText(
    QCanBusDevicePrivate *self,
    const QString *value) {
  self->errorText = *value;
}

//  reads the data member QList<QCanBusFrame>
//      QCanBusDevicePrivate::incomingFrames
extern "C" Q_DECL_EXPORT
QList<QCanBusFrame> *ritual_get_20QCanBusDevicePrivate14incomingFrames(
    QCanBusDevicePrivate *self) {
  return &self->incomingFrames;
}

//  writes the data member QList<QCanBusFrame>
//      QCanBusDevicePrivate::incomingFrames
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate14incomingFrames(
    QCanBusDevicePrivate *self,
    const QList<QCanBusFrame> *value) {
  self->incomingFrames = *value;
}

//  reads the data member QList<QCanBusFrame>
//      QCanBusDevicePrivate::outgoingFrames
extern "C" Q_DECL_EXPORT
QList<QCanBusFrame> *ritual_get_20QCanBusDevicePrivate14outgoingFrames(
    QCanBusDevicePrivate *self) {
  return &self->outgoingFrames;
}

//  writes the data member QList<QCanBusFrame>
//      QCanBusDevicePrivate::outgoingFrames
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate14outgoingFrames(
    QCanBusDevicePrivate *self,
    const QList<QCanBusFrame> *value) {
  self->outgoingFrames = *value;
}

//  reads the data member bool QCanBusDevicePrivate::waitForReceivedEntered
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCanBusDevicePrivate22waitForReceivedEntered(
    QCanBusDevicePrivate *self) {
  return self->waitForReceivedEntered;
}

//  writes the data member bool QCanBusDevicePrivate::waitForReceivedEntered
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate22waitForReceivedEntered(
    QCanBusDevicePrivate *self,
    bool value) {
  self->waitForReceivedEntered = value;
}

//  reads the data member bool QCanBusDevicePrivate::waitForWrittenEntered
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCanBusDevicePrivate21waitForWrittenEntered(
    QCanBusDevicePrivate *self) {
  return self->waitForWrittenEntered;
}

//  writes the data member bool QCanBusDevicePrivate::waitForWrittenEntered
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate21waitForWrittenEntered(
    QCanBusDevicePrivate *self,
    bool value) {
  self->waitForWrittenEntered = value;
}
