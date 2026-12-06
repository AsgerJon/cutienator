//  Written by dev_tooling.RitualGenerator from the records of QtBluetooth/6.
//  12.0/QtBluetooth/private/qlowenergycontroller_bluezdbus_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtBluetooth/qtbluetoothglobal.h>
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/6.12.0/QtBluetooth/private/qlowenergycontroller_bluezdbus_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/qbluetoothaddress.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/qlowenergycontrollerbase_p.h>
#include <QtCore/QLoggingCategory>
#include <QtBluetooth/QBluetoothLocalDevice>
#include <QtBluetooth/QLowEnergyCharacteristicData>
#include <QtBluetooth/QLowEnergyDescriptorData>
#include <QtBluetooth/QLowEnergyServiceData>
#include <QtBluetooth/private/qlowenergycontroller_bluezdbus_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtconnectivity/src/bluetooth/qlowenergycontrollerbase.cpp, line 22, as _ZN27QLowEnergyControllerPrivateC2Ev
inline QLowEnergyControllerPrivate::QLowEnergyControllerPrivate()
    : QObject()
{
}

//  from ../qtconnectivity/src/bluetooth/qlowenergycontrollerbase.cpp, line 53, as _ZN27QLowEnergyControllerPrivate8setErrorEN20QLowEnergyController5ErrorE
inline void QLowEnergyControllerPrivate::setError(
        QLowEnergyController::Error newError)
{
    Q_Q(QLowEnergyController);
    error = newError;

    switch (newError) {
    case QLowEnergyController::UnknownRemoteDeviceError:
        errorString = QLowEnergyController::tr("Remote device cannot be found");
        break;
    case QLowEnergyController::InvalidBluetoothAdapterError:
        errorString = QLowEnergyController::tr("Cannot find local adapter");
        break;
    case QLowEnergyController::NetworkError:
        errorString = QLowEnergyController::tr("Error occurred during connection I/O");
        break;
    case QLowEnergyController::ConnectionError:
        errorString = QLowEnergyController::tr("Error occurred trying to connect to remote device.");
        break;
    case QLowEnergyController::AdvertisingError:
        errorString = QLowEnergyController::tr("Error occurred trying to start advertising");
        break;
    case QLowEnergyController::RemoteHostClosedError:
        errorString = QLowEnergyController::tr("Remote device closed the connection");
        break;
    case QLowEnergyController::AuthorizationError:
        errorString = QLowEnergyController::tr("Failed to authorize on the remote device");
        break;
    case QLowEnergyController::MissingPermissionsError:
        errorString = QLowEnergyController::tr("Missing permissions error");
        break;
    case QLowEnergyController::RssiReadError:
        errorString = QLowEnergyController::tr("Error reading RSSI value");
        break;
    case QLowEnergyController::NoError:
        return;
    default:
    case QLowEnergyController::UnknownError:
        errorString = QLowEnergyController::tr("Unknown Error");
        break;
    }

    emit q->errorOccurred(newError);
}

//  from ../qtconnectivity/src/bluetooth/qlowenergycontroller_bluezdbus.cpp, line 1511, as _ZNK36QLowEnergyControllerPrivateBluezDBus3mtuEv
inline int QLowEnergyControllerPrivateBluezDBus::mtu() const
{
    // currently only supported on peripheral role
    return remoteMtu;
}

//  from ../qtconnectivity/src/bluetooth/qlowenergycontroller_bluezdbus.cpp, line 1454, as _ZN36QLowEnergyControllerPrivateBluezDBus35handlePeripheralRemoteDeviceChangedERK17QBluetoothAddressRK7QStringt
inline void QLowEnergyControllerPrivateBluezDBus::handlePeripheralRemoteDeviceChanged(
        const QBluetoothAddress& address,
        const QString& name,
        quint16 mtu)
{
    remoteDevice = address;
    remoteName = name;
    remoteMtu = mtu;
}
//  -----------------------------------------------------------------------

//  int QLowEnergyControllerPrivateBluezDBus::mtu() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK36QLowEnergyControllerPrivateBluezDBus3mtuEv(
    const QLowEnergyControllerPrivateBluezDBus *self) {
  return self->mtu();
}

//  void QLowEnergyControllerPrivateBluezDBus::handlePeripheralRemoteDeviceCh
//      anged(const QBluetoothAddress &address, const QString &name, quint16
//      mtu)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QLowEnergyControllerPrivateBluezDBus35handlePeripheralRemoteDeviceChangedERK17QBluetoothAddressRK7QStringt(
    QLowEnergyControllerPrivateBluezDBus *self,
    const QBluetoothAddress *address,
    const QString *name,
    quint16 mtu) {
  self->handlePeripheralRemoteDeviceChanged(*address, *name, mtu);
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  reads the data member QtBluetoothPrivate::OrgBluezAdapter1Interface *
//      QLowEnergyControllerPrivateBluezDBus::adapter
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgBluezAdapter1Interface *ritual_get_36QLowEnergyControllerPrivateBluezDBus7adapter(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->adapter;
}

//  writes the data member QtBluetoothPrivate::OrgBluezAdapter1Interface *
//      QLowEnergyControllerPrivateBluezDBus::adapter
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus7adapter(
    QLowEnergyControllerPrivateBluezDBus *self,
    QtBluetoothPrivate::OrgBluezAdapter1Interface *value) {
  self->adapter = value;
}

//  reads the data member QtBluetoothPrivate::OrgBluezDevice1Interface *
//      QLowEnergyControllerPrivateBluezDBus::device
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgBluezDevice1Interface *ritual_get_36QLowEnergyControllerPrivateBluezDBus6device(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->device;
}

//  writes the data member QtBluetoothPrivate::OrgBluezDevice1Interface *
//      QLowEnergyControllerPrivateBluezDBus::device
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus6device(
    QLowEnergyControllerPrivateBluezDBus *self,
    QtBluetoothPrivate::OrgBluezDevice1Interface *value) {
  self->device = value;
}

//  reads the data member
//      QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
//      QLowEnergyControllerPrivateBluezDBus::managerBluez
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *ritual_get_36QLowEnergyControllerPrivateBluezDBus12managerBluez(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->managerBluez;
}

//  writes the data member
//      QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
//      QLowEnergyControllerPrivateBluezDBus::managerBluez
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus12managerBluez(
    QLowEnergyControllerPrivateBluezDBus *self,
    QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *value) {
  self->managerBluez = value;
}

//  reads the data member
//      QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface *
//      QLowEnergyControllerPrivateBluezDBus::deviceMonitor
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface *ritual_get_36QLowEnergyControllerPrivateBluezDBus13deviceMonitor(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->deviceMonitor;
}

//  writes the data member
//      QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface *
//      QLowEnergyControllerPrivateBluezDBus::deviceMonitor
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus13deviceMonitor(
    QLowEnergyControllerPrivateBluezDBus *self,
    QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface *value) {
  self->deviceMonitor = value;
}

//  reads the data member QString
//      QLowEnergyControllerPrivateBluezDBus::adapterPathWithPeripheralSuppor
//      t
extern "C" Q_DECL_EXPORT
QString *ritual_get_36QLowEnergyControllerPrivateBluezDBus32adapterPathWithPeripheralSupport(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return new QString(self->adapterPathWithPeripheralSupport);
}

//  writes the data member QString
//      QLowEnergyControllerPrivateBluezDBus::adapterPathWithPeripheralSuppor
//      t
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus32adapterPathWithPeripheralSupport(
    QLowEnergyControllerPrivateBluezDBus *self,
    const QString *value) {
  self->adapterPathWithPeripheralSupport = *value;
}

//  reads the data member int QLowEnergyControllerPrivateBluezDBus::remoteMtu
extern "C" Q_DECL_EXPORT
int ritual_get_36QLowEnergyControllerPrivateBluezDBus9remoteMtu(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->remoteMtu;
}

//  writes the data member int
//      QLowEnergyControllerPrivateBluezDBus::remoteMtu
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus9remoteMtu(
    QLowEnergyControllerPrivateBluezDBus *self,
    int value) {
  self->remoteMtu = value;
}

//  reads the data member QtBluezPeripheralApplication *
//      QLowEnergyControllerPrivateBluezDBus::peripheralApplication
extern "C" Q_DECL_EXPORT
QtBluezPeripheralApplication *ritual_get_36QLowEnergyControllerPrivateBluezDBus21peripheralApplication(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->peripheralApplication;
}

//  writes the data member QtBluezPeripheralApplication *
//      QLowEnergyControllerPrivateBluezDBus::peripheralApplication
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus21peripheralApplication(
    QLowEnergyControllerPrivateBluezDBus *self,
    QtBluezPeripheralApplication *value) {
  self->peripheralApplication = value;
}

//  reads the data member QtBluezPeripheralConnectionManager *
//      QLowEnergyControllerPrivateBluezDBus::peripheralConnectionManager
extern "C" Q_DECL_EXPORT
QtBluezPeripheralConnectionManager *ritual_get_36QLowEnergyControllerPrivateBluezDBus27peripheralConnectionManager(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->peripheralConnectionManager;
}

//  writes the data member QtBluezPeripheralConnectionManager *
//      QLowEnergyControllerPrivateBluezDBus::peripheralConnectionManager
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus27peripheralConnectionManager(
    QLowEnergyControllerPrivateBluezDBus *self,
    QtBluezPeripheralConnectionManager *value) {
  self->peripheralConnectionManager = value;
}

//  reads the data member QLeDBusAdvertiser *
//      QLowEnergyControllerPrivateBluezDBus::advertiser
extern "C" Q_DECL_EXPORT
QLeDBusAdvertiser *ritual_get_36QLowEnergyControllerPrivateBluezDBus10advertiser(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->advertiser;
}

//  writes the data member QLeDBusAdvertiser *
//      QLowEnergyControllerPrivateBluezDBus::advertiser
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus10advertiser(
    QLowEnergyControllerPrivateBluezDBus *self,
    QLeDBusAdvertiser *value) {
  self->advertiser = value;
}

//  reads the data member bool
//      QLowEnergyControllerPrivateBluezDBus::pendingConnect
extern "C" Q_DECL_EXPORT
bool ritual_get_36QLowEnergyControllerPrivateBluezDBus14pendingConnect(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->pendingConnect;
}

//  writes the data member bool
//      QLowEnergyControllerPrivateBluezDBus::pendingConnect
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus14pendingConnect(
    QLowEnergyControllerPrivateBluezDBus *self,
    bool value) {
  self->pendingConnect = value;
}

//  reads the data member bool
//      QLowEnergyControllerPrivateBluezDBus::disconnectSignalRequired
extern "C" Q_DECL_EXPORT
bool ritual_get_36QLowEnergyControllerPrivateBluezDBus24disconnectSignalRequired(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->disconnectSignalRequired;
}

//  writes the data member bool
//      QLowEnergyControllerPrivateBluezDBus::disconnectSignalRequired
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus24disconnectSignalRequired(
    QLowEnergyControllerPrivateBluezDBus *self,
    bool value) {
  self->disconnectSignalRequired = value;
}

//  reads the data member QLowEnergyHandle
//      QLowEnergyControllerPrivateBluezDBus::runningHandle
extern "C" Q_DECL_EXPORT
QLowEnergyHandle ritual_get_36QLowEnergyControllerPrivateBluezDBus13runningHandle(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->runningHandle;
}

//  writes the data member QLowEnergyHandle
//      QLowEnergyControllerPrivateBluezDBus::runningHandle
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus13runningHandle(
    QLowEnergyControllerPrivateBluezDBus *self,
    QLowEnergyHandle value) {
  self->runningHandle = value;
}

//  reads the data member bool
//      QLowEnergyControllerPrivateBluezDBus::jobPending
extern "C" Q_DECL_EXPORT
bool ritual_get_36QLowEnergyControllerPrivateBluezDBus10jobPending(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return self->jobPending;
}

//  writes the data member bool
//      QLowEnergyControllerPrivateBluezDBus::jobPending
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus10jobPending(
    QLowEnergyControllerPrivateBluezDBus *self,
    bool value) {
  self->jobPending = value;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  reads the data member QList<GattJob>
//      QLowEnergyControllerPrivateBluezDBus::jobs
extern "C" Q_DECL_EXPORT
QList<QLowEnergyControllerPrivateBluezDBus::GattJob> *ritual_get_36QLowEnergyControllerPrivateBluezDBus4jobs(
    QLowEnergyControllerPrivateBluezDBus *self) {
  return &self->jobs;
}

//  writes the data member QList<GattJob>
//      QLowEnergyControllerPrivateBluezDBus::jobs
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus4jobs(
    QLowEnergyControllerPrivateBluezDBus *self,
    const QList<QLowEnergyControllerPrivateBluezDBus::GattJob> *value) {
  self->jobs = *value;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtBluetooth/6.12.0/QtBluetooth/private/qlowenergyserviceprivate_p.h>

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (get)
extern "C" Q_DECL_EXPORT
QLowEnergyServicePrivate *ritual_get_QLowEnergyControllerPrivateBluezDBus__qsp_QLowEnergyServicePrivate(
    QSharedPointer<QLowEnergyServicePrivate> *self) {
  return self->get();
}

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QLowEnergyServicePrivate> *ritual_share_QLowEnergyControllerPrivateBluezDBus__qsp_QLowEnergyServicePrivate(
    QLowEnergyServicePrivate *self) {
  return new QSharedPointer<QLowEnergyServicePrivate>(self);
}

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QLowEnergyControllerPrivateBluezDBus__qsp_QLowEnergyServicePrivate(
    QSharedPointer<QLowEnergyServicePrivate> *self) {
  delete self;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
