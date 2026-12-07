//  Written by dev_tooling.RitualGenerator from the records of QtBluetooth/6.
//  12.0/QtBluetooth/private/bluezperipheralconnectionmanager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtBluetooth/qtbluetoothglobal.h>
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#if QT_CONFIG(bluez)
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/bluezperipheralconnectionmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/qbluetoothaddress.h>
#include <QtCore/qstring.h>

//  QtBluezPeripheralConnectionManager::RemoteDeviceDetails::RemoteDeviceDeta
//      ils()
extern "C" Q_DECL_EXPORT
QtBluezPeripheralConnectionManager::RemoteDeviceDetails *ritual_ZN34QtBluezPeripheralConnectionManager19RemoteDeviceDetailsC1Ev() {
  return new QtBluezPeripheralConnectionManager::RemoteDeviceDetails();
}

//  reads the data member QBluetoothAddress
//      QtBluezPeripheralConnectionManager::RemoteDeviceDetails::address
extern "C" Q_DECL_EXPORT
QBluetoothAddress *ritual_get_34QtBluezPeripheralConnectionManager19RemoteDeviceDetails7address(
    QtBluezPeripheralConnectionManager::RemoteDeviceDetails *self) {
  return &self->address;
}

//  writes the data member QBluetoothAddress
//      QtBluezPeripheralConnectionManager::RemoteDeviceDetails::address
extern "C" Q_DECL_EXPORT
void ritual_set_34QtBluezPeripheralConnectionManager19RemoteDeviceDetails7address(
    QtBluezPeripheralConnectionManager::RemoteDeviceDetails *self,
    const QBluetoothAddress *value) {
  self->address = *value;
}

//  reads the data member QString
//      QtBluezPeripheralConnectionManager::RemoteDeviceDetails::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_34QtBluezPeripheralConnectionManager19RemoteDeviceDetails4name(
    QtBluezPeripheralConnectionManager::RemoteDeviceDetails *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QtBluezPeripheralConnectionManager::RemoteDeviceDetails::name
extern "C" Q_DECL_EXPORT
void ritual_set_34QtBluezPeripheralConnectionManager19RemoteDeviceDetails4name(
    QtBluezPeripheralConnectionManager::RemoteDeviceDetails *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member quint16
//      QtBluezPeripheralConnectionManager::RemoteDeviceDetails::mtu
extern "C" Q_DECL_EXPORT
quint16 ritual_get_34QtBluezPeripheralConnectionManager19RemoteDeviceDetails3mtu(
    QtBluezPeripheralConnectionManager::RemoteDeviceDetails *self) {
  return self->mtu;
}

//  writes the data member quint16
//      QtBluezPeripheralConnectionManager::RemoteDeviceDetails::mtu
extern "C" Q_DECL_EXPORT
void ritual_set_34QtBluezPeripheralConnectionManager19RemoteDeviceDetails3mtu(
    QtBluezPeripheralConnectionManager::RemoteDeviceDetails *self,
    quint16 value) {
  self->mtu = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(bluez)

//  QtBluezPeripheralConnectionManager::RemoteDeviceDetails::~RemoteDeviceDet
//      ails()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QtBluezPeripheralConnectionManager19RemoteDeviceDetailsD1Ev(
    QtBluezPeripheralConnectionManager::RemoteDeviceDetails *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(bluez)

//  the QMetaType of QtBluezPeripheralConnectionManager::RemoteDeviceDetails,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtBluezPeripheralConnectionManager_RemoteDeviceDetails() {
  return new QMetaType(QMetaType::fromType<QtBluezPeripheralConnectionManager::RemoteDeviceDetails>());
}

#endif  // QT_CONFIG(bluez)
