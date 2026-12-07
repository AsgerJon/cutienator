//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothdeviceinfo_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/qbluetoothdeviceinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/qbluetoothdeviceinfo.h>
#include <QtBluetooth/private/qbluetoothdeviceinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtconnectivity/src/bluetooth/qbluetoothdeviceinfo.cpp, line 234, as _ZN27QBluetoothDeviceInfoPrivateC1Ev
inline QBluetoothDeviceInfoPrivate::QBluetoothDeviceInfoPrivate()
{
}
//  -----------------------------------------------------------------------

//  QBluetoothDeviceInfoPrivate::QBluetoothDeviceInfoPrivate()
extern "C" Q_DECL_EXPORT
QBluetoothDeviceInfoPrivate *ritual_ZN27QBluetoothDeviceInfoPrivateC1Ev() {
  return new QBluetoothDeviceInfoPrivate();
}

//  QBluetoothDeviceInfoPrivate::~QBluetoothDeviceInfoPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QBluetoothDeviceInfoPrivateD1Ev(
    QBluetoothDeviceInfoPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtBluetooth/qbluetoothaddress.h>
#include <QtCore/qstring.h>
#include <QtBluetooth/qbluetoothuuid.h>
#include <QtCore/qlist.h>

//  QBluetoothDeviceInfoPrivate::QBluetoothDeviceInfoPrivate(const
//      QBluetoothDeviceInfoPrivate &other)
extern "C" Q_DECL_EXPORT
QBluetoothDeviceInfoPrivate *ritual_ZN27QBluetoothDeviceInfoPrivateC1ERKS_(
    const QBluetoothDeviceInfoPrivate *other) {
  return new QBluetoothDeviceInfoPrivate(*other);
}

//  reads the data member bool QBluetoothDeviceInfoPrivate::valid
extern "C" Q_DECL_EXPORT
bool ritual_get_27QBluetoothDeviceInfoPrivate5valid(
    QBluetoothDeviceInfoPrivate *self) {
  return self->valid;
}

//  writes the data member bool QBluetoothDeviceInfoPrivate::valid
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate5valid(
    QBluetoothDeviceInfoPrivate *self,
    bool value) {
  self->valid = value;
}

//  reads the data member bool QBluetoothDeviceInfoPrivate::cached
extern "C" Q_DECL_EXPORT
bool ritual_get_27QBluetoothDeviceInfoPrivate6cached(
    QBluetoothDeviceInfoPrivate *self) {
  return self->cached;
}

//  writes the data member bool QBluetoothDeviceInfoPrivate::cached
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate6cached(
    QBluetoothDeviceInfoPrivate *self,
    bool value) {
  self->cached = value;
}

//  reads the data member qint16 QBluetoothDeviceInfoPrivate::rssi
extern "C" Q_DECL_EXPORT
qint16 ritual_get_27QBluetoothDeviceInfoPrivate4rssi(
    QBluetoothDeviceInfoPrivate *self) {
  return self->rssi;
}

//  writes the data member qint16 QBluetoothDeviceInfoPrivate::rssi
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate4rssi(
    QBluetoothDeviceInfoPrivate *self,
    qint16 value) {
  self->rssi = value;
}

//  reads the data member quint8
//      QBluetoothDeviceInfoPrivate::minorDeviceClass
extern "C" Q_DECL_EXPORT
quint8 ritual_get_27QBluetoothDeviceInfoPrivate16minorDeviceClass(
    QBluetoothDeviceInfoPrivate *self) {
  return self->minorDeviceClass;
}

//  writes the data member quint8
//      QBluetoothDeviceInfoPrivate::minorDeviceClass
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate16minorDeviceClass(
    QBluetoothDeviceInfoPrivate *self,
    quint8 value) {
  self->minorDeviceClass = value;
}

//  reads the data member QBluetoothAddress
//      QBluetoothDeviceInfoPrivate::address
extern "C" Q_DECL_EXPORT
QBluetoothAddress *ritual_get_27QBluetoothDeviceInfoPrivate7address(
    QBluetoothDeviceInfoPrivate *self) {
  return &self->address;
}

//  writes the data member QBluetoothAddress
//      QBluetoothDeviceInfoPrivate::address
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate7address(
    QBluetoothDeviceInfoPrivate *self,
    const QBluetoothAddress *value) {
  self->address = *value;
}

//  reads the data member QString QBluetoothDeviceInfoPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QBluetoothDeviceInfoPrivate4name(
    QBluetoothDeviceInfoPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QBluetoothDeviceInfoPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate4name(
    QBluetoothDeviceInfoPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QBluetoothDeviceInfo::MajorDeviceClass
//      QBluetoothDeviceInfoPrivate::majorDeviceClass
extern "C" Q_DECL_EXPORT
QBluetoothDeviceInfo::MajorDeviceClass ritual_get_27QBluetoothDeviceInfoPrivate16majorDeviceClass(
    QBluetoothDeviceInfoPrivate *self) {
  return self->majorDeviceClass;
}

//  writes the data member QBluetoothDeviceInfo::MajorDeviceClass
//      QBluetoothDeviceInfoPrivate::majorDeviceClass
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate16majorDeviceClass(
    QBluetoothDeviceInfoPrivate *self,
    QBluetoothDeviceInfo::MajorDeviceClass value) {
  self->majorDeviceClass = value;
}

//  reads the data member QBluetoothDeviceInfo::ServiceClasses
//      QBluetoothDeviceInfoPrivate::serviceClasses
extern "C" Q_DECL_EXPORT
int ritual_get_27QBluetoothDeviceInfoPrivate14serviceClasses(
    QBluetoothDeviceInfoPrivate *self) {
  return static_cast<int>(self->serviceClasses.toInt());
}

//  writes the data member QBluetoothDeviceInfo::ServiceClasses
//      QBluetoothDeviceInfoPrivate::serviceClasses
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate14serviceClasses(
    QBluetoothDeviceInfoPrivate *self,
    int value) {
  self->serviceClasses = QFlags<QBluetoothDeviceInfo::ServiceClass>::fromInt(value);
}

//  reads the data member QList<QBluetoothUuid>
//      QBluetoothDeviceInfoPrivate::serviceUuids
extern "C" Q_DECL_EXPORT
QList<QBluetoothUuid> *ritual_get_27QBluetoothDeviceInfoPrivate12serviceUuids(
    QBluetoothDeviceInfoPrivate *self) {
  return &self->serviceUuids;
}

//  writes the data member QList<QBluetoothUuid>
//      QBluetoothDeviceInfoPrivate::serviceUuids
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate12serviceUuids(
    QBluetoothDeviceInfoPrivate *self,
    const QList<QBluetoothUuid> *value) {
  self->serviceUuids = *value;
}

//  reads the data member QBluetoothDeviceInfo::CoreConfigurations
//      QBluetoothDeviceInfoPrivate::deviceCoreConfiguration
extern "C" Q_DECL_EXPORT
int ritual_get_27QBluetoothDeviceInfoPrivate23deviceCoreConfiguration(
    QBluetoothDeviceInfoPrivate *self) {
  return static_cast<int>(self->deviceCoreConfiguration.toInt());
}

//  writes the data member QBluetoothDeviceInfo::CoreConfigurations
//      QBluetoothDeviceInfoPrivate::deviceCoreConfiguration
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate23deviceCoreConfiguration(
    QBluetoothDeviceInfoPrivate *self,
    int value) {
  self->deviceCoreConfiguration = QFlags<QBluetoothDeviceInfo::CoreConfiguration>::fromInt(value);
}

//  reads the data member QBluetoothUuid
//      QBluetoothDeviceInfoPrivate::deviceUuid
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_get_27QBluetoothDeviceInfoPrivate10deviceUuid(
    QBluetoothDeviceInfoPrivate *self) {
  return &self->deviceUuid;
}

//  writes the data member QBluetoothUuid
//      QBluetoothDeviceInfoPrivate::deviceUuid
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate10deviceUuid(
    QBluetoothDeviceInfoPrivate *self,
    const QBluetoothUuid *value) {
  self->deviceUuid = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QMultiHash<quint16, QByteArray>
//      QBluetoothDeviceInfoPrivate::manufacturerData
extern "C" Q_DECL_EXPORT
QMultiHash<unsigned short, QByteArray> *ritual_get_27QBluetoothDeviceInfoPrivate16manufacturerData(
    QBluetoothDeviceInfoPrivate *self) {
  return &self->manufacturerData;
}

//  writes the data member QMultiHash<quint16, QByteArray>
//      QBluetoothDeviceInfoPrivate::manufacturerData
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate16manufacturerData(
    QBluetoothDeviceInfoPrivate *self,
    const QMultiHash<unsigned short, QByteArray> *value) {
  self->manufacturerData = *value;
}

//  reads the data member QMultiHash<QBluetoothUuid, QByteArray>
//      QBluetoothDeviceInfoPrivate::serviceData
extern "C" Q_DECL_EXPORT
QMultiHash<QBluetoothUuid, QByteArray> *ritual_get_27QBluetoothDeviceInfoPrivate11serviceData(
    QBluetoothDeviceInfoPrivate *self) {
  return &self->serviceData;
}

//  writes the data member QMultiHash<QBluetoothUuid, QByteArray>
//      QBluetoothDeviceInfoPrivate::serviceData
extern "C" Q_DECL_EXPORT
void ritual_set_27QBluetoothDeviceInfoPrivate11serviceData(
    QBluetoothDeviceInfoPrivate *self,
    const QMultiHash<QBluetoothUuid, QByteArray> *value) {
  self->serviceData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBluetoothDeviceInfoPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBluetoothDeviceInfoPrivate() {
  return new QMetaType(QMetaType::fromType<QBluetoothDeviceInfoPrivate>());
}
