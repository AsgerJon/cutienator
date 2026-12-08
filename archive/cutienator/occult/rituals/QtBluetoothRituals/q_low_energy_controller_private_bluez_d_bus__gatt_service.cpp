//  Written by dev_tooling.RitualGenerator from the records of QtBluetooth/6.
//  12.0/QtBluetooth/private/qlowenergycontroller_bluezdbus_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtBluetooth/qtbluetoothglobal.h>
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/qlowenergycontroller_bluezdbus_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  QLowEnergyControllerPrivateBluezDBus::GattService::~GattService()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QLowEnergyControllerPrivateBluezDBus11GattServiceD1Ev(
    QLowEnergyControllerPrivateBluezDBus::GattService *self) {
  delete self;
}

//  reads the data member QList<GattCharacteristic>
//      QLowEnergyControllerPrivateBluezDBus::GattService::characteristics
extern "C" Q_DECL_EXPORT
QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *ritual_get_36QLowEnergyControllerPrivateBluezDBus11GattService15characteristics(
    QLowEnergyControllerPrivateBluezDBus::GattService *self) {
  return &self->characteristics;
}

//  writes the data member QList<GattCharacteristic>
//      QLowEnergyControllerPrivateBluezDBus::GattService::characteristics
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus11GattService15characteristics(
    QLowEnergyControllerPrivateBluezDBus::GattService *self,
    const QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *value) {
  self->characteristics = *value;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  reads the data member
//      QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface>
//      QLowEnergyControllerPrivateBluezDBus::GattService::batteryInterface
extern "C" Q_DECL_EXPORT
QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface> *ritual_get_36QLowEnergyControllerPrivateBluezDBus11GattService16batteryInterface(
    QLowEnergyControllerPrivateBluezDBus::GattService *self) {
  return new QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface>(self->batteryInterface);
}

//  writes the data member
//      QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface>
//      QLowEnergyControllerPrivateBluezDBus::GattService::batteryInterface
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus11GattService16batteryInterface(
    QLowEnergyControllerPrivateBluezDBus::GattService *self,
    const QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface> *value) {
  self->batteryInterface = value ? *value : QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface>();
}

//  a QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface> Python
//      holds (get)
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgBluezBattery1Interface *ritual_get_QLowEnergyControllerPrivateBluezDBus_GattService__qsp_QtBluetoothPrivate_OrgBluezBattery1Interface(
    QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface> *self) {
  return self->get();
}

//  a QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface> Python
//      holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface> *ritual_share_QLowEnergyControllerPrivateBluezDBus_GattService__qsp_QtBluetoothPrivate_OrgBluezBattery1Interface(
    QtBluetoothPrivate::OrgBluezBattery1Interface *self) {
  return new QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface>(self);
}

//  a QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface> Python
//      holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QLowEnergyControllerPrivateBluezDBus_GattService__qsp_QtBluetoothPrivate_OrgBluezBattery1Interface(
    QSharedPointer<QtBluetoothPrivate::OrgBluezBattery1Interface> *self) {
  delete self;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  the QMetaType of QLowEnergyControllerPrivateBluezDBus::GattService, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLowEnergyControllerPrivateBluezDBus_GattService() {
  return new QMetaType(QMetaType::fromType<QLowEnergyControllerPrivateBluezDBus::GattService>());
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
