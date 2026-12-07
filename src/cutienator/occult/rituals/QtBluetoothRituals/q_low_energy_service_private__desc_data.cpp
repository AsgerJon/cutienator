//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/qlowenergyserviceprivate_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/qlowenergyserviceprivate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLowEnergyServicePrivate::DescData::~DescData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QLowEnergyServicePrivate8DescDataD1Ev(
    QLowEnergyServicePrivate::DescData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtBluetooth/qbluetoothuuid.h>

//  QLowEnergyServicePrivate::DescData::DescData()
extern "C" Q_DECL_EXPORT
QLowEnergyServicePrivate::DescData *ritual_ZN24QLowEnergyServicePrivate8DescDataC1Ev() {
  return new QLowEnergyServicePrivate::DescData();
}

//  QLowEnergyServicePrivate::DescData::DescData(const
//      QLowEnergyServicePrivate::DescData &other)
extern "C" Q_DECL_EXPORT
QLowEnergyServicePrivate::DescData *ritual_ZN24QLowEnergyServicePrivate8DescDataC1ERKS0_(
    const QLowEnergyServicePrivate::DescData *other) {
  return new QLowEnergyServicePrivate::DescData(*other);
}

//  reads the data member QByteArray
//      QLowEnergyServicePrivate::DescData::value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QLowEnergyServicePrivate8DescData5value(
    QLowEnergyServicePrivate::DescData *self) {
  return &self->value;
}

//  writes the data member QByteArray
//      QLowEnergyServicePrivate::DescData::value
extern "C" Q_DECL_EXPORT
void ritual_set_24QLowEnergyServicePrivate8DescData5value(
    QLowEnergyServicePrivate::DescData *self,
    const QByteArray *value) {
  self->value = *value;
}

//  reads the data member QBluetoothUuid
//      QLowEnergyServicePrivate::DescData::uuid
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_get_24QLowEnergyServicePrivate8DescData4uuid(
    QLowEnergyServicePrivate::DescData *self) {
  return &self->uuid;
}

//  writes the data member QBluetoothUuid
//      QLowEnergyServicePrivate::DescData::uuid
extern "C" Q_DECL_EXPORT
void ritual_set_24QLowEnergyServicePrivate8DescData4uuid(
    QLowEnergyServicePrivate::DescData *self,
    const QBluetoothUuid *value) {
  self->uuid = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLowEnergyServicePrivate::DescData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLowEnergyServicePrivate_DescData() {
  return new QMetaType(QMetaType::fromType<QLowEnergyServicePrivate::DescData>());
}
