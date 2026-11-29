//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/qlowenergyserviceprivate_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/6.12.0/QtBluetooth/private/qlowenergyserviceprivate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLowEnergyServicePrivate::CharData::~CharData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QLowEnergyServicePrivate8CharDataD1Ev(
    QLowEnergyServicePrivate::CharData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtBluetooth/qbluetoothuuid.h>
#include <QtCore/qbytearray.h>

//  QLowEnergyServicePrivate::CharData::CharData()
extern "C" Q_DECL_EXPORT
QLowEnergyServicePrivate::CharData *ritual_ZN24QLowEnergyServicePrivate8CharDataC1Ev() {
  return new QLowEnergyServicePrivate::CharData();
}

//  QLowEnergyServicePrivate::CharData::CharData(const
//      QLowEnergyServicePrivate::CharData &other)
extern "C" Q_DECL_EXPORT
QLowEnergyServicePrivate::CharData *ritual_ZN24QLowEnergyServicePrivate8CharDataC1ERKS0_(
    const QLowEnergyServicePrivate::CharData *other) {
  return new QLowEnergyServicePrivate::CharData(*other);
}

//  reads the data member QLowEnergyHandle
//      QLowEnergyServicePrivate::CharData::valueHandle
extern "C" Q_DECL_EXPORT
QLowEnergyHandle ritual_get_24QLowEnergyServicePrivate8CharData11valueHandle(
    QLowEnergyServicePrivate::CharData *self) {
  return self->valueHandle;
}

//  writes the data member QLowEnergyHandle
//      QLowEnergyServicePrivate::CharData::valueHandle
extern "C" Q_DECL_EXPORT
void ritual_set_24QLowEnergyServicePrivate8CharData11valueHandle(
    QLowEnergyServicePrivate::CharData *self,
    QLowEnergyHandle value) {
  self->valueHandle = value;
}

//  reads the data member QBluetoothUuid
//      QLowEnergyServicePrivate::CharData::uuid
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_get_24QLowEnergyServicePrivate8CharData4uuid(
    QLowEnergyServicePrivate::CharData *self) {
  return &self->uuid;
}

//  writes the data member QBluetoothUuid
//      QLowEnergyServicePrivate::CharData::uuid
extern "C" Q_DECL_EXPORT
void ritual_set_24QLowEnergyServicePrivate8CharData4uuid(
    QLowEnergyServicePrivate::CharData *self,
    const QBluetoothUuid *value) {
  self->uuid = *value;
}

//  reads the data member QLowEnergyCharacteristic::PropertyTypes
//      QLowEnergyServicePrivate::CharData::properties
extern "C" Q_DECL_EXPORT
int ritual_get_24QLowEnergyServicePrivate8CharData10properties(
    QLowEnergyServicePrivate::CharData *self) {
  return static_cast<int>(self->properties.toInt());
}

//  writes the data member QLowEnergyCharacteristic::PropertyTypes
//      QLowEnergyServicePrivate::CharData::properties
extern "C" Q_DECL_EXPORT
void ritual_set_24QLowEnergyServicePrivate8CharData10properties(
    QLowEnergyServicePrivate::CharData *self,
    int value) {
  self->properties = QFlags<QLowEnergyCharacteristic::PropertyType>::fromInt(value);
}

//  reads the data member QByteArray
//      QLowEnergyServicePrivate::CharData::value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QLowEnergyServicePrivate8CharData5value(
    QLowEnergyServicePrivate::CharData *self) {
  return &self->value;
}

//  writes the data member QByteArray
//      QLowEnergyServicePrivate::CharData::value
extern "C" Q_DECL_EXPORT
void ritual_set_24QLowEnergyServicePrivate8CharData5value(
    QLowEnergyServicePrivate::CharData *self,
    const QByteArray *value) {
  self->value = *value;
}
