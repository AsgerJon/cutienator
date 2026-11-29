//  Written by dev_tooling.RitualGenerator from the records of QtBluetooth/6.
//  12.0/QtBluetooth/private/qbluetoothservicediscoveryagent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/qbluetoothservicediscoveryagent.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothservicediscoveryagent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/qbluetoothdeviceinfo.h>
#include <QtBluetooth/qbluetoothserviceinfo.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/qbluetoothhostinfo.h>
#include <QtBluetooth/qbluetoothlocaldevice.h>
#include <QtBluetooth/qbluetoothservicediscoveryagent.h>
#include <QtBluetooth/private/qbluetoothservicediscoveryagent_p.h>
#include <QtBluetooth/qbluetoothdevicediscoveryagent.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtconnectivity/src/bluetooth/qbluetoothservicediscoveryagent.cpp, line 458, as _ZN38QBluetoothServiceDiscoveryAgentPrivate19stopDeviceDiscoveryEv
inline void QBluetoothServiceDiscoveryAgentPrivate::stopDeviceDiscovery()
{
    // disconnect to avoid recursion during stop() - QTBUG-60131
    // we don't care about a potential signals from device discovery agent anymore
    deviceDiscoveryAgent->disconnect();

    deviceDiscoveryAgent->stop();
    delete deviceDiscoveryAgent;
    deviceDiscoveryAgent = nullptr;

    setDiscoveryState(Inactive);

    Q_Q(QBluetoothServiceDiscoveryAgent);
    emit q->canceled();
}

//  from ../qtconnectivity/src/bluetooth/qbluetoothservicediscoveryagent.cpp, line 496, as _ZN38QBluetoothServiceDiscoveryAgentPrivate19_q_deviceDiscoveredERK20QBluetoothDeviceInfo
inline void QBluetoothServiceDiscoveryAgentPrivate::_q_deviceDiscovered(const QBluetoothDeviceInfo &info)
{
    // look for duplicates, and cached entries
    const auto addressEquals = [](const auto &a) {
        return [a](const auto &info) { return info.address() == a; };
    };
    erase_if(discoveredDevices, addressEquals(info.address()));
    discoveredDevices.prepend(info);
}

//  from ../qtconnectivity/src/bluetooth/qbluetoothservicediscoveryagent.cpp, line 506, as _ZN38QBluetoothServiceDiscoveryAgentPrivate23_q_deviceDiscoveryErrorEN30QBluetoothDeviceDiscoveryAgent5ErrorE
inline void QBluetoothServiceDiscoveryAgentPrivate::_q_deviceDiscoveryError(QBluetoothDeviceDiscoveryAgent::Error newError)
{
    error = static_cast<QBluetoothServiceDiscoveryAgent::Error>(newError);
    errorString = deviceDiscoveryAgent->errorString();

    // disconnect to avoid recursion during stop() - QTBUG-60131
    // we don't care about a potential signals from device discovery agent anymore
    deviceDiscoveryAgent->disconnect();

    deviceDiscoveryAgent->stop();
    delete deviceDiscoveryAgent;
    deviceDiscoveryAgent = nullptr;

    setDiscoveryState(Inactive);
    Q_Q(QBluetoothServiceDiscoveryAgent);
    emit q->errorOccurred(error);
    emit q->finished();
}

//  from ../qtconnectivity/src/bluetooth/qbluetoothservicediscoveryagent.cpp, line 561, as _ZNK38QBluetoothServiceDiscoveryAgentPrivate19isDuplicatedServiceERK21QBluetoothServiceInfo
inline bool QBluetoothServiceDiscoveryAgentPrivate::isDuplicatedService(
        const QBluetoothServiceInfo &serviceInfo) const
{
    //check the service is not already part of our known list
    for (const QBluetoothServiceInfo &info : discoveredServices) {
        if (info.device() == serviceInfo.device()
                && info.serviceClassUuids() == serviceInfo.serviceClassUuids()
                && info.serviceUuid() == serviceInfo.serviceUuid()
                && info.serverChannel() == serviceInfo.serverChannel()) {
            return true;
        }
    }
    return false;
}
//  -----------------------------------------------------------------------

//  QBluetoothServiceDiscoveryAgent
//      *QBluetoothServiceDiscoveryAgentPrivate::q_func()
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgent *ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate6q_funcEv(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->q_func();
}

//  const QBluetoothServiceDiscoveryAgent
//      *QBluetoothServiceDiscoveryAgentPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QBluetoothServiceDiscoveryAgent *ritual_ZNK38QBluetoothServiceDiscoveryAgentPrivate6q_funcEv(
    const QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->q_func();
}

//  void QBluetoothServiceDiscoveryAgentPrivate::stopDeviceDiscovery()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate19stopDeviceDiscoveryEv(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  self->stopDeviceDiscovery();
}

//  void
//      QBluetoothServiceDiscoveryAgentPrivate::setDiscoveryState(DiscoverySt
//      ate s)
extern "C" Q_DECL_EXPORT
void ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate17setDiscoveryStateENS_14DiscoveryStateE(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    QBluetoothServiceDiscoveryAgentPrivate::DiscoveryState s) {
  self->setDiscoveryState(s);
}

//  DiscoveryState QBluetoothServiceDiscoveryAgentPrivate::discoveryState()
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgentPrivate::DiscoveryState ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate14discoveryStateEv(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->discoveryState();
}

//  void QBluetoothServiceDiscoveryAgentPrivate::setDiscoveryMode(QBluetoothS
//      erviceDiscoveryAgent::DiscoveryMode m)
extern "C" Q_DECL_EXPORT
void ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate16setDiscoveryModeEN31QBluetoothServiceDiscoveryAgent13DiscoveryModeE(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    QBluetoothServiceDiscoveryAgent::DiscoveryMode m) {
  self->setDiscoveryMode(m);
}

//  QBluetoothServiceDiscoveryAgent::DiscoveryMode
//      QBluetoothServiceDiscoveryAgentPrivate::DiscoveryMode()
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgent::DiscoveryMode ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate13DiscoveryModeEv(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->DiscoveryMode();
}

//  void QBluetoothServiceDiscoveryAgentPrivate::_q_deviceDiscovered(const
//      QBluetoothDeviceInfo &info)
extern "C" Q_DECL_EXPORT
void ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate19_q_deviceDiscoveredERK20QBluetoothDeviceInfo(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    const QBluetoothDeviceInfo *info) {
  self->_q_deviceDiscovered(*info);
}

//  void QBluetoothServiceDiscoveryAgentPrivate::_q_deviceDiscoveryError(QBlu
//      etoothDeviceDiscoveryAgent::Error a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate23_q_deviceDiscoveryErrorEN30QBluetoothDeviceDiscoveryAgent5ErrorE(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    QBluetoothDeviceDiscoveryAgent::Error a0) {
  self->_q_deviceDiscoveryError(a0);
}

//  bool QBluetoothServiceDiscoveryAgentPrivate::isDuplicatedService(const
//      QBluetoothServiceInfo &serviceInfo) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK38QBluetoothServiceDiscoveryAgentPrivate19isDuplicatedServiceERK21QBluetoothServiceInfo(
    const QBluetoothServiceDiscoveryAgentPrivate *self,
    const QBluetoothServiceInfo *serviceInfo) {
  return self->isDuplicatedService(*serviceInfo);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtBluetooth/qbluetoothaddress.h>
#include <QtBluetooth/qbluetoothuuid.h>
#include <QtCore/qlist.h>

//  QBluetoothServiceDiscoveryAgentPrivate::QBluetoothServiceDiscoveryAgentPr
//      ivate(const QBluetoothServiceDiscoveryAgentPrivate &other)
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgentPrivate *ritual_ZN38QBluetoothServiceDiscoveryAgentPrivateC1ERKS_(
    const QBluetoothServiceDiscoveryAgentPrivate *other) {
  return new QBluetoothServiceDiscoveryAgentPrivate(*other);
}

//  reads the data member QBluetoothServiceDiscoveryAgent::Error
//      QBluetoothServiceDiscoveryAgentPrivate::error
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgent::Error ritual_get_38QBluetoothServiceDiscoveryAgentPrivate5error(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->error;
}

//  writes the data member QBluetoothServiceDiscoveryAgent::Error
//      QBluetoothServiceDiscoveryAgentPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate5error(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    QBluetoothServiceDiscoveryAgent::Error value) {
  self->error = value;
}

//  reads the data member QString
//      QBluetoothServiceDiscoveryAgentPrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_38QBluetoothServiceDiscoveryAgentPrivate11errorString(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString
//      QBluetoothServiceDiscoveryAgentPrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate11errorString(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member QBluetoothAddress
//      QBluetoothServiceDiscoveryAgentPrivate::deviceAddress
extern "C" Q_DECL_EXPORT
QBluetoothAddress *ritual_get_38QBluetoothServiceDiscoveryAgentPrivate13deviceAddress(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return &self->deviceAddress;
}

//  writes the data member QBluetoothAddress
//      QBluetoothServiceDiscoveryAgentPrivate::deviceAddress
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate13deviceAddress(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    const QBluetoothAddress *value) {
  self->deviceAddress = *value;
}

//  reads the data member QList<QBluetoothServiceInfo>
//      QBluetoothServiceDiscoveryAgentPrivate::discoveredServices
extern "C" Q_DECL_EXPORT
QList<QBluetoothServiceInfo> *ritual_get_38QBluetoothServiceDiscoveryAgentPrivate18discoveredServices(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return &self->discoveredServices;
}

//  writes the data member QList<QBluetoothServiceInfo>
//      QBluetoothServiceDiscoveryAgentPrivate::discoveredServices
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate18discoveredServices(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    const QList<QBluetoothServiceInfo> *value) {
  self->discoveredServices = *value;
}

//  reads the data member QList<QBluetoothDeviceInfo>
//      QBluetoothServiceDiscoveryAgentPrivate::discoveredDevices
extern "C" Q_DECL_EXPORT
QList<QBluetoothDeviceInfo> *ritual_get_38QBluetoothServiceDiscoveryAgentPrivate17discoveredDevices(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return &self->discoveredDevices;
}

//  writes the data member QList<QBluetoothDeviceInfo>
//      QBluetoothServiceDiscoveryAgentPrivate::discoveredDevices
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate17discoveredDevices(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    const QList<QBluetoothDeviceInfo> *value) {
  self->discoveredDevices = *value;
}

//  reads the data member QBluetoothAddress
//      QBluetoothServiceDiscoveryAgentPrivate::m_deviceAdapterAddress
extern "C" Q_DECL_EXPORT
QBluetoothAddress *ritual_get_38QBluetoothServiceDiscoveryAgentPrivate22m_deviceAdapterAddress(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return &self->m_deviceAdapterAddress;
}

//  writes the data member QBluetoothAddress
//      QBluetoothServiceDiscoveryAgentPrivate::m_deviceAdapterAddress
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate22m_deviceAdapterAddress(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    const QBluetoothAddress *value) {
  self->m_deviceAdapterAddress = *value;
}

//  reads the data member DiscoveryState
//      QBluetoothServiceDiscoveryAgentPrivate::state
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgentPrivate::DiscoveryState ritual_get_38QBluetoothServiceDiscoveryAgentPrivate5state(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->state;
}

//  writes the data member DiscoveryState
//      QBluetoothServiceDiscoveryAgentPrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate5state(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    QBluetoothServiceDiscoveryAgentPrivate::DiscoveryState value) {
  self->state = value;
}

//  reads the data member QList<QBluetoothUuid>
//      QBluetoothServiceDiscoveryAgentPrivate::uuidFilter
extern "C" Q_DECL_EXPORT
QList<QBluetoothUuid> *ritual_get_38QBluetoothServiceDiscoveryAgentPrivate10uuidFilter(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return &self->uuidFilter;
}

//  writes the data member QList<QBluetoothUuid>
//      QBluetoothServiceDiscoveryAgentPrivate::uuidFilter
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate10uuidFilter(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    const QList<QBluetoothUuid> *value) {
  self->uuidFilter = *value;
}

//  reads the data member QBluetoothDeviceDiscoveryAgent *
//      QBluetoothServiceDiscoveryAgentPrivate::deviceDiscoveryAgent
extern "C" Q_DECL_EXPORT
QBluetoothDeviceDiscoveryAgent *ritual_get_38QBluetoothServiceDiscoveryAgentPrivate20deviceDiscoveryAgent(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->deviceDiscoveryAgent;
}

//  writes the data member QBluetoothDeviceDiscoveryAgent *
//      QBluetoothServiceDiscoveryAgentPrivate::deviceDiscoveryAgent
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate20deviceDiscoveryAgent(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    QBluetoothDeviceDiscoveryAgent *value) {
  self->deviceDiscoveryAgent = value;
}

//  reads the data member QBluetoothServiceDiscoveryAgent::DiscoveryMode
//      QBluetoothServiceDiscoveryAgentPrivate::mode
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgent::DiscoveryMode ritual_get_38QBluetoothServiceDiscoveryAgentPrivate4mode(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->mode;
}

//  writes the data member QBluetoothServiceDiscoveryAgent::DiscoveryMode
//      QBluetoothServiceDiscoveryAgentPrivate::mode
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate4mode(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    QBluetoothServiceDiscoveryAgent::DiscoveryMode value) {
  self->mode = value;
}

//  reads the data member bool
//      QBluetoothServiceDiscoveryAgentPrivate::singleDevice
extern "C" Q_DECL_EXPORT
bool ritual_get_38QBluetoothServiceDiscoveryAgentPrivate12singleDevice(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->singleDevice;
}

//  writes the data member bool
//      QBluetoothServiceDiscoveryAgentPrivate::singleDevice
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate12singleDevice(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    bool value) {
  self->singleDevice = value;
}

#if QT_CONFIG(bluez)
//  reads the data member QString
//      QBluetoothServiceDiscoveryAgentPrivate::foundHostAdapterPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_38QBluetoothServiceDiscoveryAgentPrivate20foundHostAdapterPath(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return new QString(self->foundHostAdapterPath);
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  writes the data member QString
//      QBluetoothServiceDiscoveryAgentPrivate::foundHostAdapterPath
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate20foundHostAdapterPath(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    const QString *value) {
  self->foundHostAdapterPath = *value;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  reads the data member
//      QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
//      QBluetoothServiceDiscoveryAgentPrivate::manager
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *ritual_get_38QBluetoothServiceDiscoveryAgentPrivate7manager(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->manager;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  writes the data member
//      QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
//      QBluetoothServiceDiscoveryAgentPrivate::manager
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate7manager(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *value) {
  self->manager = value;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  reads the data member QProcess *
//      QBluetoothServiceDiscoveryAgentPrivate::sdpScannerProcess
extern "C" Q_DECL_EXPORT
QProcess *ritual_get_38QBluetoothServiceDiscoveryAgentPrivate17sdpScannerProcess(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->sdpScannerProcess;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  writes the data member QProcess *
//      QBluetoothServiceDiscoveryAgentPrivate::sdpScannerProcess
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate17sdpScannerProcess(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    QProcess *value) {
  self->sdpScannerProcess = value;
}
#endif  // QT_CONFIG(bluez)

//  reads the data member QBluetoothServiceDiscoveryAgent *
//      QBluetoothServiceDiscoveryAgentPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QBluetoothServiceDiscoveryAgent *ritual_get_38QBluetoothServiceDiscoveryAgentPrivate5q_ptr(
    QBluetoothServiceDiscoveryAgentPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QBluetoothServiceDiscoveryAgent *
//      QBluetoothServiceDiscoveryAgentPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_38QBluetoothServiceDiscoveryAgentPrivate5q_ptr(
    QBluetoothServiceDiscoveryAgentPrivate *self,
    QBluetoothServiceDiscoveryAgent *value) {
  self->q_ptr = value;
}
