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

//  QLowEnergyControllerPrivateBluezDBus::GattCharacteristic::GattCharacteris
//      tic()
extern "C" Q_DECL_EXPORT
QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *ritual_ZN36QLowEnergyControllerPrivateBluezDBus18GattCharacteristicC1Ev() {
  return new QLowEnergyControllerPrivateBluezDBus::GattCharacteristic();
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>::QList()
extern "C" Q_DECL_EXPORT
QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *ritual_list_make_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic() {
  return new QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>();
}

//  void QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>::app
//      end(const QLowEnergyControllerPrivateBluezDBus::GattCharacteristic
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic(
    QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *self,
    const QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *element) {
  self->append(*element);
}

//  qsizetype
//      QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>::size
//      () const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic(
    const QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *self) {
  return self->size();
}

//  const QLowEnergyControllerPrivateBluezDBus::GattCharacteristic &QList<QLo
//      wEnergyControllerPrivateBluezDBus::GattCharacteristic>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *ritual_list_at_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic(
    const QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *self,
    long long index) {
  return new QLowEnergyControllerPrivateBluezDBus::GattCharacteristic(self->at(index));
}

//  QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic(
    QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *self) {
  delete self;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  QLowEnergyControllerPrivateBluezDBus::GattCharacteristic::~GattCharacteri
//      stic()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QLowEnergyControllerPrivateBluezDBus18GattCharacteristicD1Ev(
    QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *self) {
  delete self;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
