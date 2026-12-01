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
#include <QtCore/qstring.h>

//  QLowEnergyControllerPrivateBluezDBus::GattService::GattService()
extern "C" Q_DECL_EXPORT
QLowEnergyControllerPrivateBluezDBus::GattService *ritual_ZN36QLowEnergyControllerPrivateBluezDBus11GattServiceC1Ev() {
  return new QLowEnergyControllerPrivateBluezDBus::GattService();
}

//  reads the data member QString
//      QLowEnergyControllerPrivateBluezDBus::GattService::servicePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_36QLowEnergyControllerPrivateBluezDBus11GattService11servicePath(
    QLowEnergyControllerPrivateBluezDBus::GattService *self) {
  return new QString(self->servicePath);
}

//  writes the data member QString
//      QLowEnergyControllerPrivateBluezDBus::GattService::servicePath
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus11GattService11servicePath(
    QLowEnergyControllerPrivateBluezDBus::GattService *self,
    const QString *value) {
  self->servicePath = *value;
}

//  reads the data member bool
//      QLowEnergyControllerPrivateBluezDBus::GattService::hasBatteryService
extern "C" Q_DECL_EXPORT
bool ritual_get_36QLowEnergyControllerPrivateBluezDBus11GattService17hasBatteryService(
    QLowEnergyControllerPrivateBluezDBus::GattService *self) {
  return self->hasBatteryService;
}

//  writes the data member bool
//      QLowEnergyControllerPrivateBluezDBus::GattService::hasBatteryService
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus11GattService17hasBatteryService(
    QLowEnergyControllerPrivateBluezDBus::GattService *self,
    bool value) {
  self->hasBatteryService = value;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
