//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtBluetooth/qtbluetoothglobal.h>
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#if QT_CONFIG(bluez)
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/bluez_data_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  AclData::~AclData()
extern "C" Q_DECL_EXPORT
void ritual_ZN7AclDataD1Ev(AclData *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  AclData::AclData()
extern "C" Q_DECL_EXPORT
AclData *ritual_ZN7AclDataC1Ev() {
  return new AclData();
}

//  AclData::AclData(const AclData &other)
extern "C" Q_DECL_EXPORT
AclData *ritual_ZN7AclDataC1ERKS_(const AclData *other) {
  return new AclData(*other);
}

//  reads the data member quint16 AclData::handle
extern "C" Q_DECL_EXPORT
quint16 ritual_get_7AclData6handle(AclData *self) {
  return self->handle;
}

//  writes the data member quint16 AclData::handle
extern "C" Q_DECL_EXPORT
void ritual_set_7AclData6handle(AclData *self, quint16 value) {
  self->handle = value;
}

//  reads the data member quint16 AclData::pbFlag
extern "C" Q_DECL_EXPORT
quint16 ritual_get_7AclData6pbFlag(AclData *self) {
  return self->pbFlag;
}

//  writes the data member quint16 AclData::pbFlag
extern "C" Q_DECL_EXPORT
void ritual_set_7AclData6pbFlag(AclData *self, quint16 value) {
  self->pbFlag = value;
}

//  reads the data member quint16 AclData::bcFlag
extern "C" Q_DECL_EXPORT
quint16 ritual_get_7AclData6bcFlag(AclData *self) {
  return self->bcFlag;
}

//  writes the data member quint16 AclData::bcFlag
extern "C" Q_DECL_EXPORT
void ritual_set_7AclData6bcFlag(AclData *self, quint16 value) {
  self->bcFlag = value;
}

//  reads the data member quint16 AclData::dataLen
extern "C" Q_DECL_EXPORT
quint16 ritual_get_7AclData7dataLen(AclData *self) {
  return self->dataLen;
}

//  writes the data member quint16 AclData::dataLen
extern "C" Q_DECL_EXPORT
void ritual_set_7AclData7dataLen(AclData *self, quint16 value) {
  self->dataLen = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(bluez)

//  the QMetaType of AclData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_AclData() {
  return new QMetaType(QMetaType::fromType<AclData>());
}

#endif  // QT_CONFIG(bluez)
