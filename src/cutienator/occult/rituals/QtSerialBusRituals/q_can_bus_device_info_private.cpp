//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qcanbusdeviceinfo_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/private/qcanbusdeviceinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCanBusDeviceInfoPrivate::QCanBusDeviceInfoPrivate()
extern "C" Q_DECL_EXPORT
QCanBusDeviceInfoPrivate *ritual_ZN24QCanBusDeviceInfoPrivateC1Ev() {
  return new QCanBusDeviceInfoPrivate();
}

//  QCanBusDeviceInfoPrivate::~QCanBusDeviceInfoPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QCanBusDeviceInfoPrivateD1Ev(
    QCanBusDeviceInfoPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QCanBusDeviceInfoPrivate::QCanBusDeviceInfoPrivate(const
//      QCanBusDeviceInfoPrivate &other)
extern "C" Q_DECL_EXPORT
QCanBusDeviceInfoPrivate *ritual_ZN24QCanBusDeviceInfoPrivateC1ERKS_(
    const QCanBusDeviceInfoPrivate *other) {
  return new QCanBusDeviceInfoPrivate(*other);
}

//  reads the data member QString QCanBusDeviceInfoPrivate::plugin
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QCanBusDeviceInfoPrivate6plugin(
    QCanBusDeviceInfoPrivate *self) {
  return new QString(self->plugin);
}

//  writes the data member QString QCanBusDeviceInfoPrivate::plugin
extern "C" Q_DECL_EXPORT
void ritual_set_24QCanBusDeviceInfoPrivate6plugin(
    QCanBusDeviceInfoPrivate *self,
    const QString *value) {
  self->plugin = *value;
}

//  reads the data member QString QCanBusDeviceInfoPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QCanBusDeviceInfoPrivate4name(
    QCanBusDeviceInfoPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QCanBusDeviceInfoPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_24QCanBusDeviceInfoPrivate4name(
    QCanBusDeviceInfoPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QCanBusDeviceInfoPrivate::description
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QCanBusDeviceInfoPrivate11description(
    QCanBusDeviceInfoPrivate *self) {
  return new QString(self->description);
}

//  writes the data member QString QCanBusDeviceInfoPrivate::description
extern "C" Q_DECL_EXPORT
void ritual_set_24QCanBusDeviceInfoPrivate11description(
    QCanBusDeviceInfoPrivate *self,
    const QString *value) {
  self->description = *value;
}

//  reads the data member QString QCanBusDeviceInfoPrivate::serialNumber
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QCanBusDeviceInfoPrivate12serialNumber(
    QCanBusDeviceInfoPrivate *self) {
  return new QString(self->serialNumber);
}

//  writes the data member QString QCanBusDeviceInfoPrivate::serialNumber
extern "C" Q_DECL_EXPORT
void ritual_set_24QCanBusDeviceInfoPrivate12serialNumber(
    QCanBusDeviceInfoPrivate *self,
    const QString *value) {
  self->serialNumber = *value;
}

//  reads the data member QString QCanBusDeviceInfoPrivate::alias
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QCanBusDeviceInfoPrivate5alias(
    QCanBusDeviceInfoPrivate *self) {
  return new QString(self->alias);
}

//  writes the data member QString QCanBusDeviceInfoPrivate::alias
extern "C" Q_DECL_EXPORT
void ritual_set_24QCanBusDeviceInfoPrivate5alias(
    QCanBusDeviceInfoPrivate *self,
    const QString *value) {
  self->alias = *value;
}

//  reads the data member int QCanBusDeviceInfoPrivate::channel
extern "C" Q_DECL_EXPORT
int ritual_get_24QCanBusDeviceInfoPrivate7channel(
    QCanBusDeviceInfoPrivate *self) {
  return self->channel;
}

//  writes the data member int QCanBusDeviceInfoPrivate::channel
extern "C" Q_DECL_EXPORT
void ritual_set_24QCanBusDeviceInfoPrivate7channel(
    QCanBusDeviceInfoPrivate *self,
    int value) {
  self->channel = value;
}

//  reads the data member bool QCanBusDeviceInfoPrivate::hasFlexibleDataRate
extern "C" Q_DECL_EXPORT
bool ritual_get_24QCanBusDeviceInfoPrivate19hasFlexibleDataRate(
    QCanBusDeviceInfoPrivate *self) {
  return self->hasFlexibleDataRate;
}

//  writes the data member bool QCanBusDeviceInfoPrivate::hasFlexibleDataRate
extern "C" Q_DECL_EXPORT
void ritual_set_24QCanBusDeviceInfoPrivate19hasFlexibleDataRate(
    QCanBusDeviceInfoPrivate *self,
    bool value) {
  self->hasFlexibleDataRate = value;
}

//  reads the data member bool QCanBusDeviceInfoPrivate::isVirtual
extern "C" Q_DECL_EXPORT
bool ritual_get_24QCanBusDeviceInfoPrivate9isVirtual(
    QCanBusDeviceInfoPrivate *self) {
  return self->isVirtual;
}

//  writes the data member bool QCanBusDeviceInfoPrivate::isVirtual
extern "C" Q_DECL_EXPORT
void ritual_set_24QCanBusDeviceInfoPrivate9isVirtual(
    QCanBusDeviceInfoPrivate *self,
    bool value) {
  self->isVirtual = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanBusDeviceInfoPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanBusDeviceInfoPrivate() {
  return new QMetaType(QMetaType::fromType<QCanBusDeviceInfoPrivate>());
}
